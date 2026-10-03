"""Prepare immutable E19 paired inputs. No training or model results."""
from collections import Counter
from itertools import permutations
from common import ROOT, CONFIG, seed, write_json
from reference import make_world, audit, render, queries, output_index, RULES


def probe_bundle(world,arm):
    query_rows=[];targets={'R':[],'S':[]};cells=[]
    def add(family,prefix,candidates,ref_r,ref_s,item):
        query_rows.append({'id':str(len(query_rows)),'family':family,'prefix':prefix,
                           'candidates':list(candidates),'item':item})
        targets['R'].append(ref_r);targets['S'].append(ref_s)
        cells.append(world['items'][item]['cell'])
    # Include each input premise in the capability gate, not just worked scenes.
    for i,x in enumerate(world['items']):
        a,b=divmod(x['cell'],2)
        for j,t in ((0,a),(1,b)):
            add('stated_'+('A' if j==0 else 'B'),[x['kind'],'has',world['roles'][j]],world['marks'][j],t,t,i)
        if x['family']=='worked':
            t=output_index(world,arm,i)
            add('stated_C',[x['entity'],'has',world['roles'][2]],world['marks'][2],t,t,i)
    context={q['entity']:q for q in queries(world)}
    for i,x in enumerate(world['items']):
        if x['family']!='withheld':continue
        r,s=RULES['R'][x['cell']],RULES['S'][x['cell']]
        add('context',context[x['entity']]['prefix'],world['marks'][2],r,s,i)
        add('direct',[x['entity'],'has',world['roles'][2]],world['marks'][2],r,s,i)
    return query_rows,{'targets':targets,'cells':cells}


def build():
    if (ROOT/'FREEZE.json').exists():raise RuntimeError('Cannot rebuild frozen experiment')
    counts={};all_checks={};vocab={'<pad>'};plan=[]
    orders=list(permutations(CONFIG['conditions']))
    for w in list(range(CONFIG['worlds']))+[-1]:
        world=make_world(w);checks=audit(world)
        write_json(ROOT/f'oracle/world_{w}.json',world)
        previous=None;token_counter=None
        for arm in CONFIG['conditions']:
            rid=f'w{w}_{arm}'
            text=render(world,arm);qs,oracle=probe_bundle(world,arm)
            if previous is not None:assert previous==qs
            previous=qs
            if token_counter is not None:assert token_counter==Counter(text.split())
            token_counter=Counter(text.split())
            assert len(qs)==896 and all('target' not in q for q in qs)
            assert max(map(lambda q:len(q['prefix']),qs))==18
            counts[rid]={'tokens':len(text.split()),'queries':len(qs)}
            path=ROOT/f'books/{rid}.txt';path.parent.mkdir(exist_ok=True);path.write_text(text)
            write_json(ROOT/f'queries/{rid}.json',qs)
            write_json(ROOT/f'oracle/{rid}_targets.json',oracle)
            vocab.update(text.split())
            for q in qs:vocab.update(q['prefix']+q['candidates'])
        all_checks[str(w)]=checks
        if w>=0:
            for arm in orders[w%len(orders)]:
                plan.append({'id':f'w{w}_{arm}','world':w,'condition':arm,'seed':seed('train',w)})
    assert len(plan)==48 and len({p['seed'] for p in plan})==16
    write_json(ROOT/'plan.json',plan);write_json(ROOT/'vocab.json',sorted(vocab))
    write_json(ROOT/'input_audit.json',{'checks':all_checks,'books':counts})
    print(f'Built {len(plan)} runs + calibration world -1; {len(vocab)} tokens; checks passed.')


if __name__=='__main__':build()
