"""Target-free persisted-record validation."""
import math
from common import ROOT,CONFIG,read_json
from learner import choose

def validate_record(r,planned,frozen):
    if any(r.get(k)!=v for k,v in planned.items()) or r.get('freeze_digest')!=frozen:raise ValueError('Plan/freeze mismatch')
    cfg=CONFIG['transformer']
    if r.get('steps')!=cfg['steps'] or r.get('gpu') in (None,'CPU'):raise ValueError('Wrong budget/device')
    for key in ['seconds','first20_loss','final_loss_ema']:
        if not math.isfinite(r[key]) or r[key]<=0:raise ValueError('Timing/loss invalid')
    q=read_json(ROOT/f"queries/{r['id']}.json")
    cs=r['checkpoints']
    if [c['step'] for c in cs]!=list(range(cfg['eval_every'],cfg['steps']+1,cfg['eval_every'])):raise ValueError('Incomplete checkpoint schedule')
    for c in cs:
        if not math.isfinite(c['loss_ema']):raise ValueError('Nonfinite loss')
        if len(c['choices'])!=len(q) or len(c['logprobs'])!=len(q):raise ValueError('Probe count')
        for p,choice,scores in zip(q,c['choices'],c['logprobs']):
            if type(choice)!=int or not 0<=choice<len(p['candidates']):raise ValueError('Invalid choice')
            if len(scores)!=len(p['candidates']) or not all(math.isfinite(v) for v in scores):raise ValueError('Invalid scores')
            if choose(scores,r['seed'])!=choice:raise ValueError('Scores/choices inconsistent')
    if r.get('finite') is not True: raise ValueError('Nonfinite parameters/optimizer')
    if r.get('provenance')!=read_json(ROOT/'runtime.json'): raise ValueError('Runtime provenance mismatch')
    if len(r['resource_samples'])!=cfg['steps']//CONFIG['operational_gates']['resource_check_every'] or any(s['competing_compute'] for s in r['resource_samples']): raise ValueError('Invalid resource sampling')
    if r['resources_before']['competing_compute'] or r['resources_after']['competing_compute']: raise ValueError('Competing compute')
    if r['peak_reserved_bytes']>r['resources_before']['free_bytes']: raise ValueError('VRAM bound')
    if r['parameters']!=read_json(ROOT/'results/smoke.json')[0]['parameters']: raise ValueError('Parameter count mismatch')
    if r['n_tokens']!=len((ROOT/f"books/{r['id']}.txt").read_text().split()): raise ValueError('Book length mismatch')
    if 'stepwise' in cs[-1]:raise ValueError('No externally supplied composition')

