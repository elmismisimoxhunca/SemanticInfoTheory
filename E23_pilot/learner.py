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
    with torch.no_grad():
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
    # Fetch all potential second-hop premises WITHOUT using the oracle kind.
    kinds=next(q['candidates'] for q in queries if q['family']=='stated_membership')
    second_queries=[{'id':f'kind_{k}','prefix':['.',k,'has','mark'],'candidates':['blue','green']} for k in kinds]
    second=score(model,second_queries,index,run_seed,device)
    memberships={q['item']:o['choice'] for q,o in zip(queries,outputs) if q['family']=='stated_membership'}
    steps=[]
    for q in queries:
        if q['family'] not in ('neptune','independent'): continue
        k=memberships[q['item']]
        steps.append({'query_id':q['id'],'kind_choice':k,'choice':second[k]['choice']})
    out={'choices':[x['choice'] for x in outputs],'stepwise':steps}
    if full:
        out['logprobs']=[x['logprobs'] for x in outputs]
        out['second_hop_logprobs']=[x['logprobs'] for x in second]
    return out


def train(words,vocab,queries,run_seed,steps=None,every=None,device='cuda'):
    cfg=CONFIG['transformer']
    steps=steps or cfg['steps'];every=every or cfg['eval_every']
    if device=='cuda' and not torch.cuda.is_available(): raise RuntimeError('CUDA required; no silent CPU fallback')
    torch.manual_seed(run_seed)
    model=Transformer(len(vocab),cfg).to(device)
    optimizer=torch.optim.AdamW(model.parameters(),lr=cfg['lr'],weight_decay=cfg['weight_decay'])
    index={w:i for i,w in enumerate(vocab)}
    stream=torch.tensor([index[w] for w in words],device=device,dtype=torch.long)
    generator=torch.Generator(device=device).manual_seed(run_seed)
    if len(stream)<=cfg['ctx']: raise ValueError('Short book')
    initial=[];ema=None;checkpoints=[];started=time.monotonic()
    model.train()
    for step in range(1,steps+1):
        starts=torch.randint(0,len(stream)-cfg['ctx'],(cfg['batch'],),generator=generator,device=device)
        positions=starts[:,None]+torch.arange(cfg['ctx'],device=device)
        ids=stream[positions];targets=stream[positions+1]
        optimizer.param_groups[0]['lr']=cfg['lr']*min(1,step/cfg['warmup_steps'])
        optimizer.zero_grad(set_to_none=True)
        logits,_=model(ids)
        loss=F.cross_entropy(logits.reshape(-1,logits.shape[-1]),targets.reshape(-1))
        loss.backward();nn.utils.clip_grad_norm_(model.parameters(),cfg['grad_clip']);optimizer.step()
        value=float(loss.detach())
        if not math.isfinite(value): raise ValueError('Nonfinite training loss')
        if len(initial)<20: initial.append(value)
        ema=value if ema is None else .9*ema+.1*value
        if step%every==0 or step==steps:
            checkpoint=evaluate(model,queries,index,run_seed,device,full=step==steps)
            checkpoint.update(step=step,loss_ema=ema)
            checkpoints.append(checkpoint)
    result={'steps':steps,'checkpoints':checkpoints,'first20_loss':sum(initial)/len(initial),'final_loss_ema':ema,
            'seconds':time.monotonic()-started,'n_tokens':len(words),'parameters':sum(p.numel() for p in model.parameters()),
            'gpu':torch.cuda.get_device_name() if device=='cuda' else 'CPU',
            'torch_version':torch.__version__,'cuda_version':torch.version.cuda}
    del model,optimizer,stream,logits,loss
    if device=='cuda': torch.cuda.empty_cache()
    return result
