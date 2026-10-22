"""CPU-only E19 design fixture: hypothesis class, matched records and queries.

Not a training pipeline. Reference labels never constitute learner recovery.
"""
from collections import Counter
from itertools import product
import hashlib
import json
import random

RULES = {'R': (0, 1, 1, 0), 'S': (1, 0, 0, 1)}
H = tuple(product(range(2), repeat=4))


def seed(*parts):
    return int(hashlib.sha256('|'.join(map(str, (20261007, *parts))).encode()).hexdigest()[:8], 16)


def make_world(number):
    bank = [''.join(p) for p in product('bdfgklmnprstvz', 'aeiou', 'bdfgklmnprstvz', 'aeiou', ['nu'])]
    random.Random(seed('labels', number)).shuffle(bank)
    bank = [f'e19b{number}x{label}' for label in bank]
    roles = bank[:3]
    marks = [bank[3:5], bank[5:7], bank[7:9]]
    names = bank[9:521]
    items = []
    for family in ('worked', 'withheld'):
        cells = [cell for cell in range(4) for _ in range(32)]
        random.Random(seed('cells', number, family)).shuffle(cells)
        for cell in cells:
            i = len(items)
            items.append({'entity': names[2*i], 'kind': names[2*i+1], 'cell': cell, 'family': family})
    control = {}
    for cell in range(4):
        indices = [i for i, x in enumerate(items) if x['family'] == 'worked' and x['cell'] == cell]
        outputs = [0]*16 + [1]*16
        random.Random(seed('control', number, cell)).shuffle(outputs)
        control.update(zip(indices, outputs))
    order = list(range(len(items)))
    random.Random(seed('order', number)).shuffle(order)
    return {'number': number, 'roles': roles, 'marks': marks, 'items': items, 'control': control, 'order': order}


def premises(world, item):
    a, b = divmod(item['cell'], 2)
    e, k = item['entity'], item['kind']
    ra, rb, _ = world['roles']
    ma, mb, _ = world['marks']
    return [f'{e} belongs to {k} .', f'{k} has {ra} {ma[a]} .', f'{k} has {rb} {mb[b]} .']


def output_index(world, arm, index):
    if arm == 'U': return world['control'][index]
    return RULES[arm][world['items'][index]['cell']]


def render_prose(world, arm):
    lines = []
    for i in world['order']:
        x = world['items'][i]
        lines += premises(world, x)
        if x['family'] == 'worked':
            c = world['marks'][2][output_index(world, arm, i)]
            lines.append(f'{x["entity"]} has {world["roles"][2]} {c} .')
    return '\n'.join(lines) + '\n'


def prose_queries(world):
    # Deliberately no arm argument and no target indices: identical evaluation input.
    return [{'entity': x['entity'], 'prefix': (' '.join(premises(world, x)) +
              f' {x["entity"]} has {world["roles"][2]}').split(),
             'candidates': list(world['marks'][2])}
            for x in world['items'] if x['family'] == 'withheld']


def parse(text, world):
    """Read relation assignments from text, not from generated item cell metadata."""
    member, assignments = {}, {}
    for line in text.splitlines():
        w = line.split()
        if len(w) != 5 or w[-1] != '.': raise ValueError('Malformed record')
        if w[1:3] == ['belongs', 'to']:
            if w[0] in member: raise ValueError('Duplicate membership')
            member[w[0]] = w[3]
        elif w[1] == 'has' and w[2] in world['roles']:
            key = (w[0], w[2])
            if key in assignments: raise ValueError('Duplicate assignment')
            assignments[key] = w[3]
        else: raise ValueError('Unknown record template')
    return member, assignments


def compatible(text, world):
    member, assignments = parse(text, world)
    a, b, c = world['roles']
    observations = []
    for entity, kind in member.items():
        if (entity, c) in assignments:
            cell = 2*world['marks'][0].index(assignments[kind, a]) + world['marks'][1].index(assignments[kind, b])
            observations.append((cell, world['marks'][2].index(assignments[entity, c])))
    return [h for h in H if all(h[cell] == out for cell, out in observations)]


def counterfactual_checks(world):
    """Each input matters in both laws: test both flips in every input cell.

    No neural outcomes. Worked examples remain identical; only one withheld
    premise changes. Reference functions stay selected and reverse continuation.
    """
    import copy
    for cell in range(4):
        ix=next(i for i,x in enumerate(world['items']) if x['family']=='withheld' and x['cell']==cell)
        for mask in (1,2):
            changed=copy.deepcopy(world);changed['items'][ix]['cell']=cell^mask
            for arm in ('R','S'):
                original=render(world,arm);altered=render(changed,arm)
                assert compatible(original,world)==compatible(altered,changed)==[RULES[arm]]
                assert sum(a!=b for a,b in zip(original.splitlines(),altered.splitlines()))==1
                assert RULES[arm][cell]!=RULES[arm][cell^mask]
            q=queries(world);cq=queries(changed)
            assert sum(a!=b for a,b in zip(q,cq))==1
    return True


def audit(world):
    texts = {a: render(world, a) for a in ('R', 'S', 'U')}
    assert Counter(texts['R'].split()) == Counter(texts['S'].split()) == Counter(texts['U'].split())
    assert compatible(texts['R'], world) == [RULES['R']]
    assert compatible(texts['S'], world) == [RULES['S']]
    assert compatible(texts['U'], world) == []
    q = queries(world)
    assert len(q) == 128 and {len(x['prefix']) for x in q} == {18}
    assert len(set(x['entity'] for x in world['items'])) == 256
    assert len(set(x['kind'] for x in world['items'])) == 256
    assert not {x['entity'] for x in world['items']} & {x['kind'] for x in world['items']}
    all_marks = sum(world['marks'], [])
    assert len(set(all_marks)) == 6
    assert not set(all_marks) & set(world['roles'])
    for arm, text in texts.items():
        member, assignment = parse(text, world)
        assert Counter(x['cell'] for x in world['items'] if x['family'] == 'withheld') == Counter({i:32 for i in range(4)})
        assert all((x['entity'], world['roles'][2]) not in assignment for x in world['items'] if x['family'] == 'withheld')
        # Each input mark/output marginal is balanced: neither single input is predictive.
        for axis in (0, 1):
            counts = Counter()
            for i, x in enumerate(world['items']):
                if x['family'] == 'worked':
                    inp = divmod(x['cell'], 2)[axis]
                    counts[inp, output_index(world, arm, i)] += 1
            assert counts == Counter({(i,j):32 for i in range(2) for j in range(2)})
        assert len(member) == 256
    return {'number': world['number'], 'worked':128, 'withheld':128,
            'compatible_functions':{a:len(compatible(t,world)) for a,t in texts.items()},
            'matched_token_histograms':True, 'balanced_single_input_output_marginals':True,
            'query_tokens':18, 'counterfactual_input_flips':counterfactual_checks(world), 'learner_trained':False}


GLYPHS = tuple('😀🐈🌳🍋🚀🎲🐟🌙🔥💎🌻🦋🍄⚽🎵🐢')


def label_map(world):
    """Arbitrary bijection; a whitespace-delimited sequence is ONE token."""
    labels = world['roles'] + sum(world['marks'], [])
    labels += [label for x in world['items'] for label in (x['entity'], x['kind'])]
    labels += ['belongs', 'to', 'has', '.']
    return _label_map(world['number'], tuple(labels))


from functools import lru_cache

@lru_cache(maxsize=32)
def _label_map(number, labels):
    codes = list(range(len(labels)))
    random.Random(seed('emoji-map', number)).shuffle(codes)
    # Namespace worlds and keep every glyph sequence whitespace-free.
    namespace = GLYPHS[(number+1)//16] + GLYPHS[(number+1)%16]
    return {label: namespace + ''.join(GLYPHS[(code >> shift) & 15] for shift in (8,4,0))
            for label,code in zip(labels,codes)}


def encode_prefix(world, tokens, encoding):
    if encoding == 'prose': return list(tokens)
    if encoding != 'emoji': raise ValueError('Unknown encoding')
    mapping = label_map(world)
    out=[]
    for start in range(0,len(tokens),5):
        row=list(tokens[start:start+5])
        if len(row) >= 3 and row[1] == 'has': row[0],row[2]=row[2],row[0]
        out.extend(mapping[t] for t in row)
    return out


def render(world, arm, encoding='prose'):
    return '\n'.join(' '.join(encode_prefix(world,line.split(),encoding))
                     for line in render_prose(world,arm).splitlines())+'\n'


def queries(world, encoding='prose'):
    mapping=label_map(world)
    return [dict(q, prefix=encode_prefix(world,q['prefix'],encoding),
                 candidates=[mapping[c] for c in q['candidates']] if encoding=='emoji' else q['candidates'])
            for q in prose_queries(world)]


def decode(world,text,encoding):
    if encoding=='prose': return parse(text,world)
    if encoding!='emoji': raise ValueError('Unknown encoding')
    inverse={v:k for k,v in label_map(world).items()}
    lines=[]
    for line in text.splitlines():
        row=[inverse[t] for t in line.split()]
        if len(row)!=5: raise ValueError('Malformed emoji record')
        if row[1]=='has': row[0],row[2]=row[2],row[0]
        lines.append(' '.join(row))
    return parse('\n'.join(lines),world)


if __name__ == '__main__':
    print(json.dumps({'status':'CPU reference checks only; no recovery evidence',
                      'worlds':[audit(make_world(n)) for n in range(16)]}, indent=2))
