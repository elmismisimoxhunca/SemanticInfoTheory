"""Deterministic paired corpora. Target labels live outside the predictor input."""
import copy
from collections import Counter
import random
from common import CONFIG,ROOT,seed,write_json

COLOURS = ['blue','green']
N = CONFIG['examples']+CONFIG['neptunes']+CONFIG['independent']


def name_bank():
    # Fixed vocabulary, independently permuted between worlds; no cross-world training.
    words=[]
    for a in 'bdfgklmnprstvz':
        for b in 'aeiou':
            for c in 'bdfgklmnprstvz':
                for d in 'aeiou':
                    words.append(a+b+c+d+'nu')
    random.Random(seed('vocabulary')).shuffle(words)
    return words[:2*N]


def make_world(number):
    names=name_bank()
    random.Random(seed('names',number)).shuffle(names)
    entities,kinds=names[:N],names[N:]
    balanced=[]
    for family,count in [('stated',CONFIG['examples']),('neptune',CONFIG['neptunes'])]:
        labels=[0]*(count//2)+[1]*(count//2)
        random.Random(seed('labels',number,family)).shuffle(labels)
        balanced += [(family,x) for x in labels]
    independent_rng=random.Random(seed('hidden-completion',number))
    balanced += [('independent',independent_rng.randrange(2)) for _ in range(CONFIG['independent'])]
    items=[{'entity':e,'kind':k,'family':f,'colour':COLOURS[c]} for e,k,(f,c) in zip(entities,kinds,balanced)]
    flip=[]
    for c in COLOURS:
        group=[i for i,x in enumerate(items) if x['family']=='stated' and x['colour']==c]
        flip += random.Random(seed('scramble',number,c)).sample(group,len(group)//2)
    return {'number':number,'items':items,'flips':sorted(flip)}


def render(world,condition):
    lines=[]
    for i,x in enumerate(world['items']):
        e,k,c=x['entity'],x['kind'],x['colour']
        lines += [f'{e} belongs to {k} .',f'{k} includes {e} .']
        if x['family']!='independent':
            lines += [f'{k} has mark {c} .',f'the mark of {k} is {c} .']
        if x['family']=='stated':
            if condition=='scrambled' and i in world['flips']:
                c=COLOURS[1-COLOURS.index(c)]
            lines += [f'{e} has mark {c} .',f'the mark of {e} is {c} .']
    random.Random(seed('shuffle',world['number'])).shuffle(lines)
    return '\n'.join(lines)+'\n'


def reference(text):
    # Parse only canonical premise templates, never generated item target metadata.
    membership,marks={},{}
    for line in text.splitlines():
        w=line.split()
        if len(w)==5 and w[1:3]==['belongs','to']:
            assert w[0] not in membership
            membership[w[0]]=w[3]
        elif len(w)==5 and w[1:3]==['has','mark']:
            assert w[0] not in marks
            marks[w[0]]=w[3]
    inferred={e:marks[k] for e,k in membership.items() if k in marks}
    return membership,marks,inferred


def probes(world,condition):
    queries,targets=[],[]
    kinds=sorted(x['kind'] for x in world['items'])
    def add(family,prefix,candidates,target,item=None):
        q={'id':str(len(queries)),'family':family,'prefix':prefix.split(),'candidates':candidates}
        if item is not None: q['item']=item
        queries.append(q);targets.append(candidates.index(target))
    for i,x in enumerate(world['items']):
        e,k,c,f=x['entity'],x['kind'],x['colour'],x['family']
        shown=COLOURS[1-COLOURS.index(c)] if condition=='scrambled' and i in world['flips'] else c
        add('stated_membership',f'. {e} belongs to',kinds,k,i)
        if f!='independent': add('stated_kind',f'. {k} has mark',COLOURS,c,i)
        add(f if f!='stated' else 'stated_conclusion',f'. {e} has mark',COLOURS,shown if f=='stated' else c,i)
        if f!='stated':
            context=f'. {e} belongs to {k} . '
            if f!='independent': context+=f'{k} has mark {c} . '
            add('context_'+f,context+f'{e} has mark',COLOURS,c,i)
    return queries,targets


def audit_world(world):
    a,b=render(world,'consistent'),render(world,'scrambled')
    member,marks,closure=reference(a)
    checks={'matched_token_counts':len(a.split())==len(b.split()),'matched_token_histograms':Counter(a.split())==Counter(b.split())}
    checks['names_unique']=len({x['entity'] for x in world['items']}|{x['kind'] for x in world['items']})==2*N
    checks['reference_classes']=all((closure.get(x['entity'])==x['colour']) if x['family']!='independent' else (x['entity'] not in closure and x['entity'] not in marks) for x in world['items'])
    checks['neptune_unstated']=all(x['entity'] not in marks for x in world['items'] if x['family']=='neptune')
    _,_,bclosure=reference(b)
    checks['same_premises']=closure==bclosure and reference(b)[0]==member
    witnesses=[]
    for i,x in enumerate(world['items']):
        if x['family']!='independent': continue
        alternative=copy.deepcopy(world)
        alternative['items'][i]['colour']=COLOURS[1-COLOURS.index(x['colour'])]
        # With one-to-one membership and no rules other than inheritance, these
        # completions both satisfy all visible premises while deriving opposite marks.
        completions=[]
        for c in COLOURS:
            completion=a+f"{x['kind']} has mark {c} .\n"
            assert reference(completion)[2][x['entity']]==c
            completions.append(c)
        witnesses.append(render(alternative,'consistent')==a and render(alternative,'scrambled')==b and completions==COLOURS)
    checks['counterfactual_same_records']=len(witnesses)==CONFIG['independent'] and all(witnesses)
    return checks


def build():
    if (ROOT/'FREEZE.json').exists(): raise RuntimeError('Refusing to rebuild frozen pilot')
    all_checks={};plan=[]
    for number in list(range(CONFIG['worlds']))+[-1]:
        world=make_world(number)
        checks=audit_world(world)
        if not all(checks.values()): raise RuntimeError(checks)
        all_checks[str(number)]=checks
        write_json(ROOT/f'oracle/world_{number}.json',world)
        order=CONFIG['conditions'] if number%2==0 else list(reversed(CONFIG['conditions']))
        for condition in order:
            run_id=f'w{number}_{condition}'
            q,t=probes(world,condition)
            path=ROOT/f'books/{run_id}.txt';path.parent.mkdir(exist_ok=True)
            path.write_text(render(world,condition))
            write_json(ROOT/f'queries/{run_id}.json',q)
            write_json(ROOT/f'oracle/{run_id}_targets.json',t)
            if number>=0:
                plan.append({'id':run_id,'world':number,'condition':condition,'seed':seed('train',number)})
    vocab=sorted({'<pad>','.', 'belongs','to','includes','has','mark','the','of','is',*COLOURS,*name_bank()})
    for number in list(range(CONFIG['worlds']))+[-1]:
        for c in CONFIG['conditions']:
            q,_=probes(make_world(number),c)
            assert all(set(x['prefix']+x['candidates'])<=set(vocab) for x in q)
            assert max(len(x['prefix']) for x in q)<CONFIG['transformer']['ctx']
    write_json(ROOT/'vocab.json',vocab)
    write_json(ROOT/'plan.json',plan)
    write_json(ROOT/'input_audit.json',all_checks)
    print(f'Built {len(plan)} planned runs plus separate calibration world; all reference checks passed.')


if __name__=='__main__': build()
