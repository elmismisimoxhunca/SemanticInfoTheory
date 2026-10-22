"""Target-free predictor; no imports of oracle data or analysis."""
import math
import random
import time
import torch
from torch import nn
from torch.nn import functional as F
from common import CONFIG
from model import Transformer


def choose(scores,seed):
    top=max(scores)
    return random.Random(seed).choice([i for i,s in enumerate(scores) if s==top])


def score(model,queries,index,run_seed,device):
    """Right-padded causal batches; no target labels accepted."""
    assert all(set(q)<= {'id','family','prefix','candidates','item'} for q in queries)
    outputs=[];was_training=model.training
    model.eval()
    with torch.no_grad(), torch.autocast(device_type=device, enabled=False):
        for start in range(0,len(queries),64):
            group=queries[start:start+64]
            lengths=[len(q['prefix']) for q in group]
            assert max(lengths)<=CONFIG['transformer']['ctx']
            ids=torch.full((len(group),max(lengths)),index['<pad>'],device=device,dtype=torch.long)
            for i,q in enumerate(group):
                ids[i,:lengths[i]]=torch.tensor([index[w] for w in q['prefix']],device=device)
            logits,_=model(ids)
            lp=F.log_softmax(logits[torch.arange(len(group),device=device),torch.tensor(lengths,device=device)-1],-1).cpu()
            for i,q in enumerate(group):
                scores=lp[i,[index[w] for w in q['candidates']]].tolist()
                if not all(math.isfinite(x) for x in scores): raise ValueError('Nonfinite probe scores')
                outputs.append({'choice':choose(scores,run_seed),'logprobs':scores})
    model.train(was_training)
    return outputs


def evaluate(model,queries,index,run_seed,device,full=False):
    outputs=score(model,queries,index,run_seed,device)
    # E19 has no evaluator-supplied composition. Store target-free scores at
    # every fixed checkpoint so curves/margins can be computed after unblinding.
    return {'choices':[x['choice'] for x in outputs],
            'logprobs':[x['logprobs'] for x in outputs]}


def train(words,vocab,queries,run_seed,steps=None,every=None,device='cuda',progress=None,monitor=None):
    cfg=CONFIG['transformer']
    steps=steps or cfg['steps'];every=every or cfg['eval_every']
    if device=='cuda' and not torch.cuda.is_available(): raise RuntimeError('CUDA required; no silent CPU fallback')
    from runtime import configure
    configure()
    torch.manual_seed(run_seed)
    if device=='cuda': torch.cuda.reset_peak_memory_stats()
    model=Transformer(len(vocab),cfg).to(device)
    optimizer=torch.optim.AdamW(model.parameters(),lr=cfg['lr'],weight_decay=cfg['weight_decay'])
    index={w:i for i,w in enumerate(vocab)}
    stream=torch.tensor([index[w] for w in words],device=device,dtype=torch.long)
    generator=torch.Generator(device=device).manual_seed(run_seed)
    if len(stream)<=cfg['ctx']: raise ValueError('Short book')
    initial=[];ema=None;checkpoints=[];evaluation_seconds=0.;started=time.monotonic()
    model.train()
    for step in range(1,steps+1):
        starts=torch.randint(0,len(stream)-cfg['ctx'],(cfg['batch'],),generator=generator,device=device)
        positions=starts[:,None]+torch.arange(cfg['ctx'],device=device)
        ids=stream[positions];targets=stream[positions+1]
        optimizer.param_groups[0]['lr']=cfg['lr']*min(1,step/cfg['warmup_steps'])
        optimizer.zero_grad(set_to_none=True)
        with torch.autocast(device_type=device, dtype=torch.bfloat16, enabled=device=='cuda'):
            logits,_=model(ids)
            loss=F.cross_entropy(logits.reshape(-1,logits.shape[-1]),targets.reshape(-1))
        loss.backward()
        nn.utils.clip_grad_norm_(model.parameters(),cfg['grad_clip'],error_if_nonfinite=True)
        optimizer.step()
        value=float(loss.detach())
        if not math.isfinite(value): raise ValueError('Nonfinite training loss')
        if len(initial)<20: initial.append(value)
        ema=value if ema is None else .9*ema+.1*value
        if monitor is not None and step%CONFIG['operational_gates']['resource_check_every']==0: monitor()
        if step%every==0 or step==steps:
            evaluation_start=time.monotonic()
            checkpoint=evaluate(model,queries,index,run_seed,device,full=step==steps)
            evaluation_seconds+=time.monotonic()-evaluation_start
            checkpoint.update(step=step,loss_ema=ema)
            checkpoints.append(checkpoint)
            if progress is not None: progress(step,steps,time.monotonic()-started)
    result={'steps':steps,'checkpoints':checkpoints,'first20_loss':sum(initial)/len(initial),'final_loss_ema':ema,
            'seconds':time.monotonic()-started,'evaluation_seconds':evaluation_seconds,'n_tokens':len(words),'parameters':sum(p.numel() for p in model.parameters()),
            'gpu':torch.cuda.get_device_name() if device=='cuda' else 'CPU',
            'torch_version':torch.__version__,'cuda_version':torch.version.cuda,
            'peak_allocated_bytes':torch.cuda.max_memory_allocated() if device=='cuda' else 0,
            'peak_reserved_bytes':torch.cuda.max_memory_reserved() if device=='cuda' else 0,
            'finite':True}
    assert all(p.dtype==torch.float32 and torch.isfinite(p).all() for p in model.parameters())
    assert all(v.dtype==torch.float32 and torch.isfinite(v).all()
               for state in optimizer.state.values() for v in state.values() if torch.is_tensor(v))
    del model,optimizer,stream,logits,loss
    if device=='cuda': torch.cuda.empty_cache()
    return result
