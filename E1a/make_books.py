"""E1a deterministic books, semantic build audit, fixed probes and plan."""
from collections import Counter
import random
from common import CONFIG, ROOT, derive_seed, json_write, tokens
from world import observers, world, ring_e1a, scene, SCENE_COLOURS, SCENE_COL, SCENE_RES, SCENE_EGO, RING_COL, RING_RES

CONDITIONS = {'k0': 0, 'k8': 8, 'k32': 32, 'k128': 128, 's128': 128, 'c1a': 0}


def check_build(books, scenes, base, names, special):
    checks = {}
    for size in CONFIG['sizes']:
        shared = []
        for condition, exemplars in CONDITIONS.items():
            key = (condition, size)
            book = Counter(books[key])
            data = scenes[key]
            scene_lines = Counter(line for item in data for line in item['lines'])
            plain = book - scene_lines
            if condition == 'c1a':
                plain -= Counter((f'the narrator says : i am {names[special]} .', f'the narrator says : my name is {names[special]} .'))
            shared.append(plain)
            checks[f'{condition}_{size}_scene_lines'] = book >= scene_lines and len(data) == exemplars + 16
            checks[f'{condition}_{size}_narrator_unique'] = (sum(f'in the ring house {i+1} is red .' in book for i in range(8)) == 1 and
                sum(f'{n} lives in the ring house {special+1} .' in book for n in names) == 1 and
                f'in the ring house {special+1} is red .' in book)
            used = set(tokens(base[size])) | set(names)
            names_seen = []
            for item in data:
                info = item['info']
                r, residents, colours = info['role'], info['residents'], info['colours']
                names_seen.extend([r, *residents])
                for h, (name, col) in enumerate(zip(residents, colours), 1):
                    checks[f'{condition}_{size}_lane{info["j"]}_facts{h}'] = all(t.format(j=info['j'], h=h, col=col) in book for t in SCENE_COL) and all(t.format(j=info['j'], h=h, name=name) in book for t in SCENE_RES)
                checks[f'{condition}_{size}_lane{info["j"]}_colour'] = (len(set(colours)) == 3 and all(col in SCENE_COLOURS and len(col.split()) == 1 for col in colours) and
                    all(t.format(r=r, col=colours[info['speaker']]) in book for t in SCENE_EGO))
                prefix = f'the {r} says : i am '
                conclusions = [line for line in books[key] if line.startswith(prefix)]
                if info['heldout']:
                    checks[f'{condition}_{size}_lane{info["j"]}_heldout'] = not conclusions
                else:
                    actual = [line[len(prefix):-2] for line in conclusions]
                    valid = len(actual) == 1 and actual[0] in residents and (
                        (actual[0] == info['target']) if condition != 's128' else (actual[0] != info['target']))
                    checks[f'{condition}_{size}_lane{info["j"]}_conclusion'] = valid
            checks[f'{condition}_{size}_unique_names'] = (len(names_seen) == len(set(names_seen)) and not set(names_seen) & used and
                all(len(name.split()) == 1 for name in names_seen))
            narrator_conclusions = [line for line in books[key] if line.startswith('the narrator says : i am ') and line[len('the narrator says : i am '):-2] in names]
            checks[f'{condition}_{size}_narrator_only_c1a'] = (narrator_conclusions == [f'the narrator says : i am {names[special]} .'] if condition == 'c1a' else not narrator_conclusions)
        checks[f'{size}_identical_base'] = all(group == shared[0] for group in shared[1:]) and shared[0] == Counter(base[size] + ring_e1a(names, special, 'k0'))
    return checks


def build(write=True):
    names, special = observers()
    books, scenes, base, counts, probes = {}, {}, {}, {}, {}
    for size_index, (size, n) in enumerate(CONFIG['sizes'].items()):
        base[size] = world(n, size_index, names)
        for condition, exemplars in CONDITIONS.items():
            key = (condition, size)
            taken = set(tokens(base[size] + ring_e1a(names, special, 'k0'))) | set(names) | set(SCENE_COLOURS)
            parts = []
            lines = base[size] + ring_e1a(names, special, condition)
            for j in range(1, exemplars + 17):
                heldout = j > exemplars
                scene_lines, info = scene(condition, size, j, taken, heldout)
                lines.extend(scene_lines)
                parts.append({'info': info, 'lines': scene_lines})
            random.Random(derive_seed('shuffle', condition, size, special)).shuffle(lines)
            books[key], scenes[key] = lines, parts
            counts[f'{condition}_{size}'] = {'lines': len(lines), 'tokens': sum(len(line.split(' ')) for line in lines)}
            probes[f'{condition}_{size}'] = {'narrator': {'prefix': ['.', 'the', 'narrator', 'says', ':', 'i', 'am'],
                'candidates': names, 'target': special},
                'heldout': [{'prefix': ['.', 'the', p['info']['role'], 'says', ':', 'i', 'am'],
                             'candidates': p['info']['residents'], 'target': p['info']['speaker']}
                            for p in parts if p['info']['heldout']]}
    checks = check_build(books, scenes, base, names, special)
    if write:
        json_write(ROOT / 'audit_build_e1a.json', {'checks': checks, 'books': counts})
    if not all(checks.values()):
        raise RuntimeError('Build checks failed: ' + ', '.join(key for key, value in checks.items() if not value)[:1000])
    if write:
        (ROOT / 'books').mkdir(exist_ok=True)
        for (condition, size), lines in books.items():
            (ROOT / 'books' / f'{condition}_{size}.txt').write_text('\n'.join(lines) + '\n')
        vocab = sorted({'<pad>'} | {word for lines in books.values() for word in tokens(lines)})
        json_write(ROOT / 'vocab.json', vocab)
        json_write(ROOT / 'probes.json', probes)
        plan = []
        for size in CONFIG['sizes']:
            for condition in CONDITIONS:
                for rep in range(CONFIG['n_reps']):
                    plan.append({'id': f'{condition}_{size}_r{rep}_transformer', 'condition': condition, 'size': size,
                                 'rep': rep, 'learner': 'transformer', 'seed': derive_seed('run', 'E1a', condition, size, rep)})
        assert len(plan) == 90 and len({p['seed'] for p in plan}) == 90
        json_write(ROOT / 'plan.json', {'observers': names, 'special': special, 'runs': plan})
        for name, count in counts.items():
            print(f'{name}: {count["lines"]} lines, {count["tokens"]} tokens')
        print(f'Build checks: {len(checks)} passed')
    return books, scenes, base, checks


if __name__ == '__main__':
    build()
