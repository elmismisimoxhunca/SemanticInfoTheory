"""Audit all 48 runs before any rates; final world-level tests and descriptive curves."""
from collections import defaultdict
import math
import numpy as np
from common import ROOT,CONFIG,read_json,write_json
from freeze import verify
from learner import choose
from statistics_plan import decide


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
    if 'stepwise' in cs[-1]:raise ValueError('E19 must not use externally supplied composition')


def audit():
    frozen=verify();plan=read_json(ROOT/'plan.json')
    expected={p['id']:p for p in plan}
    if len(expected)!=len(plan) or len(plan)!=CONFIG['worlds']*3:raise ValueError('Plan shape')
    if len({p['seed'] for p in plan})!=CONFIG['worlds']:raise ValueError('World seeds')
    for w in range(CONFIG['worlds']):
        group=[p for p in plan if p['world']==w]
        if len(group)!=3 or {p['condition'] for p in group}!=set(CONFIG['conditions']) or len({p['seed'] for p in group})!=1:raise ValueError('Triplet pairing')
    rs=[]
    for path in sorted((ROOT/'results/runs').glob('*.json')):
        r=read_json(path)
        if r.get('id') not in expected or path.stem!=r['id']:raise ValueError('Unplanned file')
        validate_record(r,expected[r['id']],frozen);rs.append(r)
    if sorted(r['id'] for r in rs)!=sorted(expected):raise ValueError(f'Incomplete plan {len(rs)}/{len(plan)}; remain blinded')
    from reference import make_world,audit as audit_world,render
    from build import probe_bundle
    for w in range(CONFIG['worlds']):
        world=make_world(w);audit_world(world)
        # JSON object keys may stringify integer control indices; compare canonical serialized form.
        import json
        if json.loads(json.dumps(world))!=read_json(ROOT/f'oracle/world_{w}.json'):raise ValueError('World regeneration')
        for arm in CONFIG['conditions']:
            rid=f'w{w}_{arm}';q,t=probe_bundle(world,arm)
            if q!=read_json(ROOT/f'queries/{rid}.json') or t!=read_json(ROOT/f'oracle/{rid}_targets.json'):raise ValueError('Probe regeneration')
            if render(world,arm)!=(ROOT/f'books/{rid}.txt').read_text():raise ValueError('Book regeneration')
    return frozen,rs


def summarize_record(r,checkpoint):
    q=read_json(ROOT/f"queries/{r['id']}.json");oracle=read_json(ROOT/f"oracle/{r['id']}_targets.json")
    rates={};margins={};probabilities={};cells={}
    for ref in ['R','S']:
        hits=defaultdict(list);mm=defaultdict(list);pp=defaultdict(list);cellhits=defaultdict(list)
        for p,tar,cell,choice,logp in zip(q,oracle['targets'][ref],oracle['cells'],checkpoint['choices'],checkpoint['logprobs']):
            f=p['family'];hits[f].append(choice==tar)
            margin=logp[tar]-logp[1-tar];mm[f].append(margin)
            # Candidate-conditional probability; not calibrated semantic content.
            pp[f].append(float(np.exp(-np.logaddexp(0.,-margin))))
            if f in ('context','direct'):cellhits[f'{f}_{cell}'].append(choice==tar)
        rates[ref]={f:float(np.mean(v)) for f,v in hits.items()}
        margins[ref]={f:float(np.mean(v)) for f,v in mm.items()}
        probabilities[ref]={f:float(np.mean(v)) for f,v in pp.items()}
        cells[ref]={f:float(np.mean(v)) for f,v in cellhits.items()}
    return {'world':r['world'],'condition':r['condition'],'rates':rates,'mean_target_margins':margins,
            'mean_candidate_target_probability':probabilities,'cell_rates':cells}


def main():
    try:frozen,records=audit()
    except Exception as exc:
        print('AUDIT FAILED — no rates: '+str(exc));return 1
    rows=[summarize_record(r,r['checkpoints'][-1]) for r in records]
    decision=decide(rows)
    curves=[]
    for i,c in enumerate(records[0]['checkpoints']):
        summaries=[summarize_record(r,r['checkpoints'][i]) for r in records]
        out={'step':c['step'],'arms':{}}
        for arm in CONFIG['conditions']:
            group=[r for r in summaries if r['condition']==arm]
            out['arms'][arm]={ref:{f:float(np.mean([r['rates'][ref][f] for r in group])) for f in group[0]['rates'][ref]} for ref in ['R','S']}
        curves.append(out)
    reversal=[]
    for w in range(CONFIG['worlds']):
        r=next(x for x in records if x['world']==w and x['condition']=='R')
        s=next(x for x in records if x['world']==w and x['condition']=='S')
        q=read_json(ROOT/f"queries/{r['id']}.json")
        ix=[i for i,p in enumerate(q) if p['family']=='context']
        reversal.append({'world':w,'context_choice_reversal':float(np.mean([r['checkpoints'][-1]['choices'][i]!=s['checkpoints'][-1]['choices'][i] for i in ix]))})
    result={'freeze':frozen,'decision':decision,'world_rates':rows,'descriptive_curves':curves,'descriptive_reversal':reversal}
    write_json(ROOT/'results/analysis.json',result)
    lines=['# E19 report',f'Freeze: `{frozen}`','Audit: PASS, 48 runs / 16 triplets.',
           f'Completed-run training time: {sum(r["seconds"] for r in records)/3600:.2f} GPU-hours.',
           '## Final checkpoint', '| Arm / scoring reference | Context | Direct | Stated A | Stated B | Stated C |',
           '|---|---:|---:|---:|---:|---:|']
    for arm,ref in [('R','R'),('S','S'),('U','R'),('U','S')]:
        g=[r for r in rows if r['condition']==arm]
        vals=[np.mean([r['rates'][ref][f] for r in g]) for f in ['context','direct','stated_A','stated_B','stated_C']]
        lines.append(f'| {arm} / {ref} | '+' | '.join(f'{v:.3%}' for v in vals)+' |')
    lines+=['## Frozen conjunction',f'**{decision["reading"]}**',f'All gates and four tests pass: {decision["conjunction_pass"]}.']
    for name,x in decision['tests'].items():lines.append(f'- {name}: mean={x["mean"]:.5f}; p={x["p_greater"]:.8g}; 98% interval={x["ci98"]}.')
    lines += [f'Capability gates: {decision["gates"]}.','## Limits',decision['partial_results_policy'],
              'Primary is context-assisted identity transfer, not context-free closure. All four input cells were exemplified. A learned four-entry table suffices; abstract algebraic discovery and uniqueness outside the declared family are not established.',
              'U scored against complementary R and S references necessarily sums to one. This is not an independence-equivalence result. No external actuality or truth criterion is being tested.',
              'This is a bounded test of body-dependent extraction, not a definition of meaning, a semantic quantity, universality across learners/encodings, or a Shannon-like law.',
              'World-level rates, cell rates, margins, conditional probabilities, descriptive reversal and curves: results/analysis.json. No checkpoint was selected for its outcome.']
    (ROOT/'report.md').write_text('\n\n'.join(lines)+'\n')
    print('E19 audit passed; report.md and results/analysis.json written.');return 0


if __name__=='__main__':raise SystemExit(main())
