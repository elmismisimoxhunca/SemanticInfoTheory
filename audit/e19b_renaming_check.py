"""Post-E19b CPU diagnostic, not a new scientific grid or frozen analysis.
Run: PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -B audit/e19b_renaming_check.py
"""
import sys, json, hashlib, copy
from pathlib import Path
from datetime import datetime, timezone
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'E19b'))
import torch
from torch.nn import functional as F
from model import Transformer
from reference import make_world, label_map, decode

def main():
    torch.set_num_threads(4)
    folder = ROOT / 'E19b'
    protected = [p for p in folder.rglob('*') if p.is_file() and '__pycache__' not in p.parts]
    def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
    before = {str(p.relative_to(ROOT)): digest(p) for p in protected}
    cfg = json.loads((folder / 'config.json').read_text())['transformer']
    vocab = json.loads((folder / 'vocab.json').read_text())
    index = {w:i for i,w in enumerate(vocab)}
    checked = 0
    for w in range(16):
        world = make_world(w)
        for arm in ['R', 'S', 'U']:
            prose = (folder / f'books/w{w}_prose_{arm}.txt').read_text()
            emoji = (folder / f'books/w{w}_emoji_{arm}.txt').read_text()
            assert decode(world, prose, 'prose') == decode(world, emoji, 'emoji')
            qp = json.loads((folder / f'queries/w{w}_prose_{arm}.json').read_text())
            qe = json.loads((folder / f'queries/w{w}_emoji_{arm}.json').read_text())
            inv = {v:k for k,v in label_map(world).items()}
            for a,b in zip(qp,qe):
                assert (a['id'],a['item'],a['family']) == (b['id'],b['item'],b['family'])
                tokens = [inv[t] for t in b['prefix']]
                for start in range(0,len(tokens),5):
                    if len(tokens[start:start+5]) >= 3 and tokens[start+1] == 'has':
                        tokens[start],tokens[start+2] = tokens[start+2],tokens[start]
                assert tokens == a['prefix']
                assert [inv[t] for t in b['candidates']] == a['candidates']
            assert len(qp) == len(qe)
            tp = json.loads((folder / f'oracle/w{w}_prose_{arm}_targets.json').read_text())
            te = json.loads((folder / f'oracle/w{w}_emoji_{arm}_targets.json').read_text())
            assert tp == te
            checked += 1
    # Extend world-0 renaming to a permutation of the entire joint vocabulary.
    permutation = torch.arange(len(vocab))
    for a,b in label_map(make_world(0)).items():
        permutation[index[a]],permutation[index[b]] = index[b],index[a]
    assert len(set(permutation.tolist())) == len(vocab)
    torch.manual_seed(20261012)
    a = Transformer(len(vocab),cfg)
    b = copy.deepcopy(a)
    with torch.no_grad():
        b.token.weight[permutation] = a.token.weight
        b.head.weight[permutation] = a.head.weight
        b.head.bias[permutation] = a.head.bias
    stream = torch.tensor([index[t] for t in (folder/'books/w0_prose_R.txt').read_text().split()])
    x = torch.stack([stream[s:s+cfg['ctx']] for s in [0,105]])
    y = torch.stack([stream[s+1:s+cfg['ctx']+1] for s in [0,105]])
    a.eval(); b.eval()
    with torch.no_grad():
        la,ha = a(x); lb,hb = b(permutation[x])
        initial = {'hidden_max_abs':float((ha-hb).abs().max()), 'mapped_logits_max_abs':float((la-lb[:,:,permutation]).abs().max())}
    assert initial['hidden_max_abs'] == initial['mapped_logits_max_abs'] == 0
    oa = torch.optim.AdamW(a.parameters(),lr=cfg['lr'],weight_decay=cfg['weight_decay'])
    ob = torch.optim.AdamW(b.parameters(),lr=cfg['lr'],weight_decay=cfg['weight_decay'])
    steps=[]
    a.train(); b.train()
    for step in range(1,4):
        oa.param_groups[0]['lr'] = ob.param_groups[0]['lr'] = cfg['lr']*step/cfg['warmup_steps']
        oa.zero_grad(); ob.zero_grad()
        torch.manual_seed(1000+step); la,ha = a(x)
        torch.manual_seed(1000+step); lb,hb = b(permutation[x])
        loss_a = F.cross_entropy(la.reshape(-1,len(vocab)),y.reshape(-1))
        loss_b = F.cross_entropy(lb.reshape(-1,len(vocab)),permutation[y].reshape(-1))
        row={'step':step,'hidden_max_abs':float((ha-hb).detach().abs().max()),'mapped_logits_max_abs':float((la-lb[:,:,permutation]).detach().abs().max()),'loss_abs_difference':abs(float(loss_a.detach())-float(loss_b.detach()))}
        loss_a.backward(); loss_b.backward()
        torch.nn.utils.clip_grad_norm_(a.parameters(),cfg['grad_clip'])
        torch.nn.utils.clip_grad_norm_(b.parameters(),cfg['grad_clip'])
        oa.step(); ob.step()
        delta=0.
        for (name,pa),(_,pb) in zip(a.named_parameters(),b.named_parameters()):
            mapped = pb[permutation] if name in ['token.weight','head.weight','head.bias'] else pb
            delta=max(delta,float((pa-mapped).detach().abs().max()))
        row['mapped_parameter_max_abs_after_update']=delta
        assert row['mapped_logits_max_abs'] < 1e-4 and row['loss_abs_difference'] < 1e-5 and delta < 1e-5
        steps.append(row)
    unchanged = all(digest(ROOT/p)==h for p,h in before.items())
    assert unchanged
    report={'utc':datetime.now(timezone.utc).isoformat(),'purpose':'Cheap post-experiment matched-renaming symmetry / encoding integrity diagnostic','device':'CPU FP32','architecture':cfg,'vocabulary_size':len(vocab),'batch':2,'optimizer_steps':3,'paired_dropout':True,'ordering':'Identical prose ordering for renaming diagnostic; not the role-first experimental emoji input','decoded_book_query_target_pairs_checked':checked,'initial':initial,'training_steps':steps,'all_preexisting_E19b_files_hash_unchanged':unchanged,'protected_file_count':len(before),'limitations':'Short CPU diagnostic, not CUDA BF16 replication, long-run stability test, or ordering-effect attribution. Training tolerances fixed in script before execution.','status':'passed'}
    out=ROOT/'audit'/'E19b_renaming_check_result.json'
    with out.open('x') as f: json.dump(report,f,indent=2); f.write('\n')
    print(json.dumps(report,indent=2))

if __name__ == '__main__': main()
