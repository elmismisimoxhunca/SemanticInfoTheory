"""Fail-closed integrity audit, then final-world-level inference and descriptive E4 curves."""
from collections import defaultdict
import json
import math
import numpy as np
from common import ROOT,CONFIG,read_json,write_json
from freeze import verify
from learner import choose
from statistics_plan import decisions


def validate_record(r,planned,frozen):
    if any(r.get(k)!=v for k,v in planned.items()) or r.get('freeze_digest')!=frozen: raise ValueError('Plan/freeze mismatch')
    cfg=CONFIG['transformer']
    if r.get('steps')!=cfg['steps'] or r.get('gpu')=='CPU': raise ValueError('Training budget/device mismatch')
    for field in ['seconds','first20_loss','final_loss_ema']:
        if not math.isfinite(r[field]) or r[field]<=0: raise ValueError('Invalid timing/loss')
    q=read_json(ROOT/f"queries/{r['id']}.json")
    checkpoints=r['checkpoints']
    if [c['step'] for c in checkpoints]!=list(range(cfg['eval_every'],cfg['steps']+1,cfg['eval_every'])): raise ValueError('Incomplete checkpoint schedule')
    membership={p['item']:i for i,p in enumerate(q) if p['family']=='stated_membership'}
    chain_queries=[p for p in q if p['family'] in ('neptune','independent')]
    for c in checkpoints:
        if not math.isfinite(c['loss_ema']): raise ValueError('Nonfinite checkpoint loss')
        if len(c['choices'])!=len(q): raise ValueError('Probe count mismatch')
        if any(type(choice)!=int or not 0<=choice<len(p['candidates']) for p,choice in zip(q,c['choices'])): raise ValueError('Invalid choice')
        if len(c['stepwise'])!=len(chain_queries): raise ValueError('Stepwise count')
        for p,s in zip(chain_queries,c['stepwise']):
            if s['query_id']!=p['id'] or s['kind_choice']!=c['choices'][membership[p['item']]] or s['choice'] not in (0,1): raise ValueError('Stepwise routing invalid')
    final=checkpoints[-1]
    if len(final['logprobs'])!=len(q): raise ValueError('Final logprobs missing')
    for p,scores,choice in zip(q,final['logprobs'],final['choices']):
        if len(scores)!=len(p['candidates']) or not all(math.isfinite(x) for x in scores) or choose(scores,r['seed'])!=choice: raise ValueError('Final scores inconsistent')
    kinds=next(p['candidates'] for p in q if p['family']=='stated_membership')
    second=final['second_hop_logprobs']
    if len(second)!=len(kinds) or any(len(x)!=2 or not all(math.isfinite(v) for v in x) for x in second): raise ValueError('Second-hop scores missing')
    for s in final['stepwise']:
        if choose(second[s['kind_choice']],r['seed'])!=s['choice']: raise ValueError('Second hop inconsistent')


def audit():
    frozen=verify();plan=read_json(ROOT/'plan.json')
    expected={p['id']:p for p in plan}
    assert len(expected)==len(plan)==2*CONFIG['worlds']
    assert len({p['seed'] for p in plan})==CONFIG['worlds']
    for w in range(CONFIG['worlds']):
        pair=[p for p in plan if p['world']==w]
        assert len(pair)==2 and {p['condition'] for p in pair}==set(CONFIG['conditions']) and pair[0]['seed']==pair[1]['seed']
    records=[]
    for path in sorted((ROOT/'results/runs').glob('*.json')):
        r=read_json(path)
        if r.get('id') not in expected or path.stem!=r['id']: raise ValueError('Unplanned result')
        validate_record(r,expected[r['id']],frozen);records.append(r)
    if sorted(r['id'] for r in records)!=sorted(expected): raise ValueError(f'Incomplete plan ({len(records)}/{len(plan)}); remain blinded')
    from generate import make_world,audit_world,render,probes
    for w in range(CONFIG['worlds']):
        world=make_world(w)
        assert world==read_json(ROOT/f'oracle/world_{w}.json') and all(audit_world(world).values())
        for c in CONFIG['conditions']:
            assert render(world,c)==(ROOT/f'books/w{w}_{c}.txt').read_text()
            q,t=probes(world,c)
            assert q==read_json(ROOT/f'queries/w{w}_{c}.json') and t==read_json(ROOT/f'oracle/w{w}_{c}_targets.json')
    return frozen,records


def rates_for(r,checkpoint):
    q=read_json(ROOT/f"queries/{r['id']}.json");targets=read_json(ROOT/f"oracle/{r['id']}_targets.json")
    hits=defaultdict(list)
    for p,t,c in zip(q,targets,checkpoint['choices']): hits[p['family']].append(c==t)
    membership={p['item']:i for i,p in enumerate(q) if p['family']=='stated_membership'}
    for s in checkpoint['stepwise']:
        i=int(s['query_id']);family=q[i]['family']
        hits['stepwise_'+family].append(s['choice']==targets[i])
        m=membership[q[i]['item']]
        hits['full_chain_'+family].append(s['choice']==targets[i] and checkpoint['choices'][m]==targets[m])
    return {k:float(np.mean(v)) for k,v in hits.items()}


def main():
    try: frozen,records=audit()
    except Exception as e:
        print('AUDIT FAILED — no recovery rates produced: '+str(e))
        return 1
    ordered=sorted(records,key=lambda r:(r['world'],r['condition']))
    by={c:defaultdict(list) for c in CONFIG['conditions']}
    worlds=[]
    for r in ordered:
        rates=rates_for(r,r['checkpoints'][-1])
        worlds.append({'world':r['world'],'condition':r['condition'],'rates':rates})
        for f,v in rates.items(): by[r['condition']][f].append(v)
    result=decisions(by)
    result['diagnostic_90pct_consistent']={f:float(np.mean(by['consistent'][f]))>=.9 for f in ['context_neptune','stepwise_neptune','full_chain_neptune']}
    curves=[]
    for i in range(len(ordered[0]['checkpoints'])):
        row={'step':ordered[0]['checkpoints'][i]['step']}
        for c in CONFIG['conditions']:
            rates=[rates_for(r,r['checkpoints'][i]) for r in ordered if r['condition']==c]
            row[c]={f:float(np.mean([v[f] for v in rates])) for f in rates[0]}
        curves.append(row)
    write_json(ROOT/'results/analysis.json',{'freeze':frozen,'decision':result,'world_rates':worlds,'curves_descriptive':curves})
    lines=['# E2/E3 pilot with E4 diagnostics',f'Freeze: `{frozen}`','Audit: PASS. All planned worlds and runs verified.',
           f'Total completed-run training time: {sum(r["seconds"] for r in records)/3600:.2f} GPU hours.',
           '## Final checkpoint, equally weighted worlds','| Family | Consistent | Scrambled |','|---|---:|---:|']
    for f in by['consistent']:
        lines.append(f'| {f} | {np.mean(by["consistent"][f]):.3%} | {np.mean(by["scrambled"][f]):.3%} |')
    lines+=['## Prespecified decisions',f'**{result["verdict"]}**',
            f'Consistent Neptune > .5: p={result["neptune_above_chance"]["p_greater"]:.8g}.',
            f'Paired Neptune contrast: p={result["paired_neptune_difference"]["p_greater"]:.8g}.',
            'Independent equivalence uses 98% world-level t intervals inside [40%,60%], not a nonsignificant test.']
    for c,v in result['independent'].items(): lines.append(f'- {c}: mean {v["mean"]:.3%}, interval {v["ci98"]}, equivalent={v["equivalent"]}; capability gate={result["capability"][c]}.')
    lines+=['## Interpretation limits','16 independent worlds with one paired initialization each; no pooling of questions as independent trials. Parametric world-level tests assume independent worlds and adequate mean approximation. Small effects may remain unresolved.',
            f'Descriptive consistent-arm diagnostic thresholds (>=90%): {result["diagnostic_90pct_consistent"]}.',
            'The stepwise orchestrator supplies the rule and uses model-chosen intermediate kinds. Its success demonstrates scaffolded retrieval, not latent rule induction. Context assistance supplies only visible premises. Neither diagnostic replaces the direct primary endpoint.',
            'Classification is relative to the explicitly specified finite reference rule. A null result is not proof of independence or inability. Full world-level rates and descriptive curves: `results/analysis.json`.']
    (ROOT/'report.md').write_text('\n\n'.join(lines)+'\n')
    print('Audit passed; report.md and results/analysis.json written.')
    return 0


if __name__=='__main__': raise SystemExit(main())
