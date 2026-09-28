"""Deterministic E1 world and ring sentence generator. No learned text generation."""
import random
import string
from common import CONFIG

TEMPLATES = {
    'subclass': ['every {a} is a {b} .', 'each {a} belongs to the {b} kind .', 'the {a} kind is part of the {b} kind .'],
    'classattr': ['every {a} has {v} {attr} .', 'the {attr} of each {a} is {v} .', 'all {a} have {v} {attr} .'],
    'member': ['{x} is a {c} .', '{x} belongs to the {c} kind .', 'among the {c} kind is {x} .'],
    'attr': ['{x} has {v} {attr} .', 'the {attr} of {x} is {v} .', '{x} shows {v} {attr} .'],
    'near': ['{x} is near {y} .', '{x} lies close to {y} .', '{y} is close to {x} .', 'near {x} is {y} .'],
    'part_of': ['{x} is part of {y} .', '{y} contains {x} .', '{x} forms a part of {y} .'],
    'parent_of': ['{x} is the parent of {y} .', '{y} is a child of {x} .', '{x} raised {y} .'],
    'owns': ['{x} owns {y} .', '{y} is owned by {x} .', '{x} keeps {y} .'],
    'trades_with': ['{x} trades with {y} .', '{y} trades with {x} .', '{x} and {y} trade .'],
    'above': ['{x} is above {y} .', '{y} is below {x} .', '{x} sits over {y} .'],
}
LIVES = ['{n} lives in house {k} .', 'the house of {n} is house {k} .', 'house {k} is where {n} lives .']
WELL = ['house {k} has a well by the door .', 'by the door of house {k} is a well .']
TOWER = ['house {k} has a tower to the left .', 'to the left of house {k} stands a tower .']
COLOUR = ['house {k} is {col} .', 'the walls of house {k} are {col} .']
EGO = ['i stand beside a well .', 'beside me is a well .', 'to my left is a tower .', 'a tower stands to my left .', 'i am at my door .', 'my door faces the ring .']
EGO_COLOUR = ['my house is {col} .', 'the walls of my house are {col} .']
C1 = ['i am {n} .', 'my name is {n} .', '{n} is who i am .']
ALL_TEMPLATES = sum(TEMPLATES.values(), []) + LIVES + WELL + TOWER + COLOUR + EGO + EGO_COLOUR + C1
RESERVED = set(' '.join(ALL_TEMPLATES).replace('{', ' ').replace('}', ' ').split()) | set(map(str, range(10))) | {'white', 'red', '.', '<pad>'}
CONSONANTS = 'bdfgklmnprstvz'
VOWELS = 'aeiou'


def new_name(rng, taken):
    while True:
        name = ''.join(rng.choice(CONSONANTS) + rng.choice(VOWELS) for _ in range(3))
        if name not in taken:
            taken.add(name)
            return name


def observers():
    rng = random.Random(CONFIG['base_seed'])
    taken = set(RESERVED)
    names = [new_name(rng, taken) for _ in range(CONFIG['n_observers'])]
    return names, rng.randrange(CONFIG['n_observers'])


def world(size, size_index, observer_names):
    rng = random.Random(CONFIG['base_seed'] + 1000 * size_index + 1)
    taken = set(RESERVED) | set(observer_names)
    name = lambda: new_name(rng, taken)
    top = [name() for _ in range(2)]
    middle = [name() for _ in range(4)]
    leaf = [name() for _ in range(6)]
    attrs = [name() for _ in range(8)]
    values = [[name() for _ in range(rng.randint(3, 5))] for _ in attrs]
    lines = []

    def add(kind, **kwargs):
        lines.extend(t.format(**kwargs) for t in TEMPLATES[kind])

    for i, m in enumerate(middle):
        add('subclass', a=m, b=top[i // 2])
    for i, c in enumerate(leaf):
        add('subclass', a=c, b=middle[i % 4])
    fixed = []
    for c in leaf:
        chosen = rng.sample(range(8), 2)
        fixed.append(chosen)
        for a in chosen:
            add('classattr', a=c, attr=attrs[a], v=rng.choice(values[a]))
    entities = [name() for _ in range(size)]
    for x in entities:
        ci = rng.randrange(6)
        add('member', x=x, c=leaf[ci])
        for a in rng.sample([a for a in range(8) if a not in fixed[ci]], 3):
            add('attr', x=x, attr=attrs[a], v=rng.choice(values[a]))
    # Unordered near edges are emitted once; sample without replacement.
    near = set()
    while len(near) < size:
        pair = tuple(sorted(rng.sample(range(size), 2)))
        near.add(pair)
    for i, j in sorted(near):
        add('near', x=entities[i], y=entities[j])
    for i in range(1, size):
        x = entities[i]
        if rng.random() < 0.5:
            add('part_of', x=x, y=entities[rng.randrange(i)])
        if rng.random() < 0.6:
            add('parent_of', x=entities[rng.randrange(i)], y=x)
    for kind in ('owns', 'trades_with'):
        for _ in range(size // 2):
            x, y = rng.sample(entities, 2)
            add(kind, x=x, y=y)
    for i in range(1, size):
        if rng.random() < 0.3:
            add('above', x=entities[i], y=entities[rng.randrange(i)])
    return lines


def ring(names, owner, special, condition):
    lines = []
    for i, n in enumerate(names):
        k = i + 1
        col = 'red' if condition == 'c2' and i == special else 'white'
        for t in LIVES + WELL + TOWER + COLOUR:
            lines.append(t.format(n=n, k=k, col=col))
    col = 'red' if condition == 'c2' and owner == special else 'white'
    lines.extend(EGO)
    lines.extend(t.format(col=col) for t in EGO_COLOUR)
    if condition == 'c1' and owner == special:
        lines.extend(t.format(n=names[owner]) for t in C1)
    return lines
