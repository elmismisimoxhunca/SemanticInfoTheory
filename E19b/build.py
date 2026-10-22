"""Deterministic, target-separated matched encoding inputs. Refuses overwrite."""
from collections import Counter
from itertools import permutations
from common import ROOT, CONFIG, seed, write_json
from reference import make_world, audit, render, queries, output_index, RULES, encode_prefix, label_map, decode


def probe_bundle(world, arm, encoding):
    rows=[]; targets={'R':[],'S':[]}; cells=[]
    mapping=label_map(world)
    def add(family,prefix,candidates,r,s,item):
        rows.append({'id':str(len(rows)), 'family':family,
                     'prefix':encode_prefix(world,prefix,encoding),
                     'candidates':[mapping[c] for c in candidates] if encoding=='emoji' else list(candidates), 'item':item})
        targets['R'].append(r); targets['S'].append(s); cells.append(world['items'][item]['cell'])
    for i,x in enumerate(world['items']):
        a,b=divmod(x['cell'],2)
        for j,t in ((0,a),(1,b)):
            add('stated_'+('A' if j==0 else 'B'),[x['kind'],'has',world['roles'][j]],world['marks'][j],t,t,i)
        if x['family']=='worked':
            t=output_index(world,arm,i)
            add('stated_C',[x['entity'],'has',world['roles'][2]],world['marks'][2],t,t,i)
    context={q['entity']:q for q in queries(world)}
    for i,x in enumerate(world['items']):
        if x['family']!='withheld': continue
        r,s=RULES['R'][x['cell']],RULES['S'][x['cell']]
        add('context',context[x['entity']]['prefix'],world['marks'][2],r,s,i)
        add('direct',[x['entity'],'has',world['roles'][2]],world['marks'][2],r,s,i)
    return rows,{'targets':targets,'cells':cells}


def check_world(world):
    checks=audit(world)
    for encoding in CONFIG['encodings']:
        previous=None; hist=None
        for arm in CONFIG['conditions']:
            text=render(world,arm,encoding); qs,targets=probe_bundle(world,arm,encoding)
            assert decode(world,text,encoding)==decode(world,render(world,arm),'prose')
            assert all(len(line.split())==5 for line in text.splitlines())
            assert len(qs)==896 and {len(q['prefix']) for q in qs if q['family']=='context'}=={18}
            assert all(set(q)=={'id','family','prefix','candidates','item'} for q in qs)
            assert previous is None or previous==qs
            assert hist is None or hist==Counter(text.split())
            previous=qs; hist=Counter(text.split())
            assert targets==probe_bundle(world,arm,'prose')[1]
    return dict(checks, identical_decoded_encodings=True, five_token_records=True)


def build():
    destinations=['FREEZE.json','PRECALIBRATION.json','plan.json','vocab.json','input_audit.json','books','queries','oracle']
    if any((ROOT/p).exists() for p in destinations): raise RuntimeError('Inputs already exist; refusing overwrite')
    counts={}; checks={}; vocab={'<pad>'}; plan=[]
    orders=list(permutations(CONFIG['conditions']))
    for w in list(range(CONFIG['worlds']))+[-1]:
        world=make_world(w); checks[str(w)]=check_world(world)
        write_json(ROOT/f'oracle/world_{w}.json',world)
        for encoding in CONFIG['encodings']:
            for arm in CONFIG['conditions']:
                rid=f'w{w}_{encoding}_{arm}'
                text=render(world,arm,encoding); qs,targets=probe_bundle(world,arm,encoding)
                path=ROOT/f'books/{rid}.txt'; path.parent.mkdir(exist_ok=True); path.write_text(text)
                write_json(ROOT/f'queries/{rid}.json',qs); write_json(ROOT/f'oracle/{rid}_targets.json',targets)
                vocab.update(text.split())
                for q in qs: vocab.update(q['prefix']+q['candidates'])
                counts[rid]={'tokens':len(text.split()),'queries':len(qs)}
        if w>=0:
            encs=CONFIG['encodings'][::1 if w%2==0 else -1]
            for arm in orders[w%len(orders)]:
                for encoding in encs:
                    plan.append({'id':f'w{w}_{encoding}_{arm}','world':w,'encoding':encoding,'condition':arm,'seed':seed('train',w)})
    assert len(plan)==96 and len({p['seed'] for p in plan})==16
    write_json(ROOT/'plan.json',plan); write_json(ROOT/'vocab.json',sorted(vocab))
    write_json(ROOT/'input_audit.json',{'checks':checks,'books':counts})
    print('Built all 96 main inputs and six separate-world smoke inputs; no learner outcomes.')

def attest():
    """Write-once explicit binding after exact regeneration of existing inputs."""
    import json, platform, sys
    from common import sha
    from freeze import atomic_json
    if (ROOT/'PRECALIBRATION.json').exists() or (ROOT/'FREEZE.json').exists(): raise RuntimeError('Already sealed')
    if (ROOT/'generation.json').exists(): raise RuntimeError('Generation attestation exists')
    expected={}; counts={}; checks={}; vocabulary={'<pad>'}; plan=[]
    orders=list(permutations(CONFIG['conditions']))
    for w in list(range(CONFIG['worlds']))+[-1]:
        world=make_world(w);checks[str(w)]=check_world(world)
        expected[f'oracle/world_{w}.json']=world
        for e in CONFIG['encodings']:
            for c in CONFIG['conditions']:
                rid=f'w{w}_{e}_{c}';text=render(world,c,e);q,t=probe_bundle(world,c,e)
                if (ROOT/f'books/{rid}.txt').read_text()!=text: raise RuntimeError('Book regeneration failed')
                expected[f'queries/{rid}.json']=q;expected[f'oracle/{rid}_targets.json']=t
                counts[rid]={'tokens':len(text.split()),'queries':len(q)}
                vocabulary.update(text.split())
                for row in q: vocabulary.update(row['prefix']+row['candidates'])
        if w>=0:
            for c in orders[w%len(orders)]:
                for e in CONFIG['encodings'][::1 if w%2==0 else -1]:
                    plan.append({'id':f'w{w}_{e}_{c}','world':w,'encoding':e,'condition':c,'seed':seed('train',w)})
    expected.update({'plan.json':plan,'vocab.json':sorted(vocabulary),'input_audit.json':{'checks':checks,'books':counts}})
    for name,value in expected.items():
        if json.loads((ROOT/name).read_text())!=json.loads(json.dumps(value)): raise RuntimeError('Input regeneration failed: '+name)
    inputs=sorted(list(expected)+[f'books/{rid}.txt' for rid in counts])
    actual=sorted(str(p.relative_to(ROOT)) for folder in ['books','queries','oracle'] for p in (ROOT/folder).iterdir() if p.is_file())
    if actual!=sorted(n for n in inputs if '/' in n): raise RuntimeError('Unexpected generated file')
    import random, hashlib, itertools, _random
    dependencies={m.__name__:{'origin':getattr(m,'__file__','built-in'),
                  'sha256':sha(m.__file__) if getattr(m,'__file__',None) else None}
                  for m in [json,random,hashlib,itertools,_random]}
    atomic_json(ROOT/'generation.json',{'verification':'exact deterministic regeneration; not original-time telemetry',
        'generator_entrypoint':'build.py','scientific_arguments':{},'command_modes':['build','attest'],
        'attestation_argv':['build.py','attest'],'config_sha256':sha(ROOT/'config.json'),
        'generator_sources':{p:sha(ROOT/p) for p in ['common.py','reference.py','build.py']},
        'inputs':{p:sha(ROOT/p) for p in inputs},'python':sys.version,'python_binary_sha256':sha(sys.executable),
        'dependencies':dependencies,'host':platform.node()})
    print('Exact generation attestation written; no training or scoring.')


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('mode',nargs='?',default='build',choices=['build','attest'])
    args=parser.parse_args(); {'build':build,'attest':attest}[args.mode]()
