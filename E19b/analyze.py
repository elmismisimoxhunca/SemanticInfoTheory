"""Fail-closed whole-grid audit before any scientific rates or agreement."""
from collections import defaultdict
import numpy as np
from common import ROOT,CONFIG,read_json
from freeze import verify,atomic_json
from validation import validate_record

def audit():
    frozen=verify();plan=read_json(ROOT/'plan.json')
    expected={p['id']:p for p in plan}
    paths=list((ROOT/'results/runs').glob('*.json'))
    if len(expected)!=96 or {p.stem for p in paths}!=set(expected): raise ValueError('Incomplete or unexpected main grid; remain blinded')
    records=[]
    for path in paths:
        r=read_json(path);validate_record(r,expected[path.stem],frozen);records.append(r)
    from reference import make_world,render
    from build import probe_bundle,check_world
    import json
    for w in range(CONFIG['worlds']):
        group=[p for p in plan if p['world']==w]
        if len(group)!=6 or len({p['seed'] for p in group})!=1 or {(p['encoding'],p['condition']) for p in group}!={(e,c) for e in CONFIG['encodings'] for c in CONFIG['conditions']}:
            raise ValueError('Six-way pairing mismatch')
        world=make_world(w);check_world(world)
        if json.loads(json.dumps(world))!=read_json(ROOT/f'oracle/world_{w}.json'): raise ValueError('World regeneration failed')
        for run in group:
            rid=run['id'];q,t=probe_bundle(world,run['condition'],run['encoding'])
            if q!=read_json(ROOT/f'queries/{rid}.json') or t!=read_json(ROOT/f'oracle/{rid}_targets.json'): raise ValueError('Probe regeneration failed')
            if render(world,run['condition'],run['encoding'])!=(ROOT/f'books/{rid}.txt').read_text(): raise ValueError('Book regeneration failed')
    return frozen,records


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
    return {'world':r['world'],'encoding':r['encoding'],'condition':r['condition'],'rates':rates,'mean_target_margins':margins,
            'mean_candidate_target_probability':probabilities,'cell_rates':cells}


def aligned(records):
    by={(r['world'],r['encoding'],r['condition']):r for r in records}; rows=[]
    for w in range(CONFIG['worlds']):
        for arm in CONFIG['conditions']:
            a=by[w,'prose',arm];b=by[w,'emoji',arm]
            qa=read_json(ROOT/f"queries/{a['id']}.json");qb=read_json(ROOT/f"queries/{b['id']}.json")
            cells=read_json(ROOT/f"oracle/{a['id']}_targets.json")['cells']
            if [(q['id'],q['item'],q['family']) for q in qa]!=[(q['id'],q['item'],q['family']) for q in qb]: raise ValueError('Unaligned query items')
            for ca,cb in zip(a['checkpoints'],b['checkpoints']):
                if ca['step']!=cb['step']: raise ValueError('Unaligned checkpoints')
                for family in ['context','direct','stated_A','stated_B','stated_C']:
                    ix=[i for i,q in enumerate(qa) if q['family']==family]
                    mismatches=[{'id':qa[i]['id'],'item':qa[i]['item']} for i in ix if ca['choices'][i]!=cb['choices'][i]]
                    by_cell={}
                    for cell in range(4):
                        ci=[i for i in ix if cells[i]==cell]
                        cm=[{'id':qa[i]['id'],'item':qa[i]['item']} for i in ci if ca['choices'][i]!=cb['choices'][i]]
                        if not ci: raise ValueError('Missing aligned input cell')
                        by_cell[str(cell)]={'agreement':1-len(cm)/len(ci),'items':len(ci),
                                            'mismatch_count':len(cm),'mismatches':cm}
                    rows.append({'world':w,'condition':arm,'step':ca['step'],'family':family,
                                 'agreement':1-len(mismatches)/len(ix),'items':len(ix),
                                 'mismatch_count':len(mismatches),'mismatches':mismatches,'cell_agreement':by_cell})
    return rows


def main():
    try: frozen,records=audit()
    except Exception:
        print('Audit failed; no counts, outcomes or scientific summaries released.');return 1
    from statistics_plan import decide
    rows=[summarize_record(r,r['checkpoints'][-1]) for r in records]
    agreement=aligned(records)
    selected=[{'world':r['world'],'condition':r['condition'],'agreement':r['agreement']} for r in agreement
              if r['step']==60000 and r['family']=='context' and r['condition'] in ('R','S')]
    decision=decide(rows,selected)
    curves=[dict(summarize_record(r,c),step=c['step']) for r in records for c in r['checkpoints']]
    result={'freeze':frozen,'audit':'passed','completed_runs':96,'decision':decision,
            'world_rates':rows,'descriptive_curves':curves,'aligned_item_agreement':agreement,
            'limits':'Glyph+ordering contrast, not segmentation. Context-assisted fresh-identity transfer; all four cells seen. Not unseen-cell generalization.'}
    path=ROOT/'results/analysis.json'
    if path.exists():
        if read_json(path)!=result: raise RuntimeError('Existing analysis differs; refuse overwrite')
    else: atomic_json(path,result)
    print('All 96 records audited; complete analysis released in results/analysis.json.');return 0

if __name__=='__main__': raise SystemExit(main())

