"""E1a-long inputs: verified copies of frozen E1a books, E1a probes plus fact-storage probes, and plan."""
from collections import defaultdict
import json
import re
from common import CONFIG, ROOT, derive_seed, file_digest, json_read, json_write

E1A = ROOT.parent / 'E1a'
E1A_FREEZE_DIGEST = '54ea554f31c8431b698f9361711b7e806f9fe5931f7127e05e7fad6769963ce9'
SCENE_COLOURS = ['blue', 'green', 'yellow', 'black', 'grey', 'brown']
RING_COLOURS = ['red', 'white']
PATTERNS = {
    'lane_colour': re.compile(r'in lane (\d+) house ([1-3]) is (\w+) \.'),
    'lane_resident': re.compile(r'(\w+) lives in lane (\d+) house ([1-3]) \.'),
    'speaker_colour': re.compile(r'the (\w+) says : my house is (\w+) \.'),
    'ring_colour': re.compile(r'in the ring house ([1-8]) is (\w+) \.'),
    'ring_resident': re.compile(r'(\w+) lives in the ring house ([1-8]) \.'),
}


def verify_sources():
    """Refuse unless the copied books and vocabulary are the E1a frozen bytes."""
    freeze = json.loads((E1A / 'FREEZE_E1a.json').read_text())
    if freeze['digest'] != E1A_FREEZE_DIGEST:
        raise RuntimeError('E1a freeze digest changed')
    names = ['vocab.json'] + [f'books/{c}_{CONFIG["size"]}.txt' for c in CONFIG['conditions']]
    for name in names + ['probes.json']:
        if file_digest(E1A / name) != freeze['files'][name]:
            raise RuntimeError(f'E1a frozen file changed: {name}')
    for name in names:
        if file_digest(ROOT / name) != freeze['files'][name]:
            raise RuntimeError(f'E1a-long copy differs from frozen E1a: {name}')
    return {name: freeze['files'][name] for name in names + ['probes.json']}


def facts(lines):
    """Index every stated fact, counting occurrences so uniqueness can be checked."""
    found = defaultdict(list)
    for line in lines:
        for family, pattern in PATTERNS.items():
            m = pattern.fullmatch(line)
            if not m:
                continue
            if family == 'lane_colour':
                found[family, m[1], m[2]].append(m[3])
            elif family == 'lane_resident':
                found[family, m[1]].append((m[2], m[3]))
            elif family == 'speaker_colour':
                found[family, m[1]].append(m[2])
            elif family == 'ring_colour':
                found[family, m[1]].append(m[2])
            else:
                found[family, m[1]].append(m[2])
    return found


def fact_probes(lines, e1a_probes, observers):
    found = facts(lines)
    stated = lambda *key: found[key][0] if len(found[key]) == 1 else None
    probes, checks = [], {}
    for index, probe in enumerate(e1a_probes['heldout']):
        role, residents = probe['prefix'][2], probe['candidates']
        homes = [stated('lane_resident', name) for name in residents]
        lanes = {home[0] for home in homes if home}
        checks[f'heldout{index}_lane'] = None not in homes and len(lanes) == 1
        lane = lanes.pop()
        for name, (_, house) in zip(residents, homes):
            colour = stated('lane_colour', lane, house)
            checks[f'heldout{index}_house{house}_facts'] = colour in SCENE_COLOURS
            probes.append({'family': 'lane_colour', 'prefix': ['.', 'in', 'lane', lane, 'house', house, 'is'],
                           'candidates': SCENE_COLOURS, 'target': SCENE_COLOURS.index(colour)})
            probes.append({'family': 'lane_resident', 'prefix': ['.', name, 'lives', 'in', 'lane', lane, 'house'],
                           'candidates': ['1', '2', '3'], 'target': int(house) - 1})
        colour = stated('speaker_colour', role)
        checks[f'heldout{index}_speaker_colour'] = colour in SCENE_COLOURS
        probes.append({'family': 'speaker_colour', 'prefix': ['.', 'the', role, 'says', ':', 'my', 'house', 'is'],
                       'candidates': SCENE_COLOURS, 'target': SCENE_COLOURS.index(colour)})
    for k in map(str, range(1, 9)):
        colour = stated('ring_colour', k)
        checks[f'ring{k}_colour'] = colour in RING_COLOURS
        probes.append({'family': 'ring_colour', 'prefix': ['.', 'in', 'the', 'ring', 'house', k, 'is'],
                       'candidates': RING_COLOURS, 'target': RING_COLOURS.index(colour)})
    for name in observers:
        house = stated('ring_resident', name)
        checks[f'{name}_ring_house'] = house in list(map(str, range(1, 9)))
        probes.append({'family': 'ring_resident', 'prefix': ['.', name, 'lives', 'in', 'the', 'ring', 'house'],
                       'candidates': list(map(str, range(1, 9))), 'target': int(house) - 1})
    colour = stated('speaker_colour', 'narrator')
    checks['narrator_colour'] = colour in RING_COLOURS
    probes.append({'family': 'narrator_colour', 'prefix': ['.', 'the', 'narrator', 'says', ':', 'my', 'house', 'is'],
                   'candidates': RING_COLOURS, 'target': RING_COLOURS.index(colour)})
    return probes, checks


def build(write=True):
    sources = verify_sources()
    vocab = set(json_read('vocab.json'))
    e1a_plan = json.loads((E1A / 'plan.json').read_text())
    e1a_probes = json.loads((E1A / 'probes.json').read_text())
    size = CONFIG['size']
    probes, checks = {}, {}
    for condition in CONFIG['conditions']:
        key = f'{condition}_{size}'
        lines = (ROOT / 'books' / f'{key}.txt').read_text().splitlines()
        added, fact_checks = fact_probes(lines, e1a_probes[key], e1a_plan['observers'])
        checks.update({f'{key}_{name}': value for name, value in fact_checks.items()})
        probes[key] = {'narrator': e1a_probes[key]['narrator'], 'heldout': e1a_probes[key]['heldout'], 'facts': added}
        every = [probes[key]['narrator'], *probes[key]['heldout'], *added]
        checks[f'{key}_tokens_in_vocab'] = all(set(p['prefix']) <= vocab and set(p['candidates']) <= vocab for p in every)
        checks[f'{key}_single_token_candidates'] = all(len(c.split()) == 1 for p in every for c in p['candidates'])
        checks[f'{key}_fact_counts'] = [p['family'] for p in added].count('lane_colour') == 48 and len(added) == 48 + 48 + 16 + 8 + 8 + 1
    plan = [{'id': f'{condition}_{size}_r{rep}_transformer', 'condition': condition, 'size': size, 'rep': rep,
             'learner': 'transformer', 'seed': derive_seed('run', 'E1a_long', condition, size, rep)}
            for rep in range(CONFIG['n_reps']) for condition in CONFIG['conditions']]
    checks['unique_seeds'] = len({p['seed'] for p in plan}) == len(plan) == 9
    if write:
        json_write(ROOT / 'audit_inputs.json', {'checks': checks, 'e1a_sources': sources, 'e1a_freeze': E1A_FREEZE_DIGEST})
    if not all(checks.values()):
        raise RuntimeError('Input checks failed: ' + ', '.join(k for k, v in checks.items() if not v))
    if write:
        json_write(ROOT / 'probes.json', probes)
        json_write(ROOT / 'plan.json', {'observers': e1a_plan['observers'], 'special': e1a_plan['special'], 'runs': plan})
        print(f'Input checks: {len(checks)} passed; {len(plan)} runs planned')
    return probes, plan, checks


if __name__ == '__main__':
    build()
