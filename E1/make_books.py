"""Build all E1 artifacts and mechanically audit their symmetry."""
import argparse
from collections import Counter
import random
from common import CONFIG, ROOT, derive_seed, digest, json_write, tokens
from world import observers, world, ring, C1, COLOUR, EGO_COLOUR


def multihash(lines):
    return digest(('\n'.join(sorted(lines)) + '\n').encode())


def checks(books, names, special):
    checks_out = {}
    for size in CONFIG['sizes']:
        sym = [books[('sym', size, i)] for i in range(8)]
        checks_out[f'{size}_sym_multisets_and_shuffles'] = (len({multihash(b) for b in sym}) == 1 and len({tuple(b) for b in sym}) == 8)
        c1 = Counter(books[('c1', size, special)]) - Counter(sym[special])
        checks_out[f'{size}_c1_extra'] = (c1 == Counter(t.format(n=names[special]) for t in C1) and not (Counter(sym[special]) - Counter(books[('c1', size, special)])))
        old, new = Counter(sym[special]), Counter(books[('c2', size, special)])
        old_col = Counter(t.format(k=special + 1, col='white') for t in COLOUR) + Counter(t.format(col='white') for t in EGO_COLOUR)
        new_col = Counter(t.format(k=special + 1, col='red') for t in COLOUR) + Counter(t.format(col='red') for t in EGO_COLOUR)
        checks_out[f'{size}_c2_colour_only'] = (old - new == old_col and new - old == new_col)
        for i, book in enumerate(sym):
            words = tokens(book)
            counts = Counter(words)
            checks_out[f'{size}_o{i}_names_balanced'] = len({counts[n] for n in names}) == 1
            checks_out[f'{size}_o{i}_no_i_am_name'] = not any(a == 'am' and b in names for a, b in zip(words, words[1:]))
            checks_out[f'{size}_o{i}_single_token_names'] = all(len(n.split(' ')) == 1 for n in names)
    return checks_out


def build(write=True):
    names, special = observers()
    books = {}
    counts = {}
    for size_index, (size, n) in enumerate(CONFIG['sizes'].items()):
        base = world(n, size_index, names)
        for condition in ('sym', 'c1', 'c2'):
            for owner in (range(8) if condition == 'sym' else [special]):
                lines = base + ring(names, owner, special, condition)
                random.Random(derive_seed('shuffle', condition, size, owner)).shuffle(lines)
                books[(condition, size, owner)] = lines
                key = f'{condition}_{size}_o{owner}'
                counts[key] = {'lines': len(lines), 'tokens': sum(len(line.split(' ')) for line in lines)}
    audit = checks(books, names, special)
    if write:
        json_write(ROOT / 'audit_build.json', {'checks': audit, 'books': counts})
    if not all(audit.values()):
        raise RuntimeError('Build checks failed: ' + ', '.join(k for k, v in audit.items() if not v))
    if write:
        (ROOT / 'books').mkdir(exist_ok=True)
        for (condition, size, owner), lines in books.items():
            (ROOT / 'books' / f'{condition}_{size}_o{owner}.txt').write_text('\n'.join(lines) + '\n')
        vocabulary = sorted({'<pad>'} | {token for lines in books.values() for token in tokens(lines)})
        json_write(ROOT / 'vocab.json', vocabulary)
        json_write(ROOT / 'probes.json', {'prefix': ['.', 'i', 'am'], 'candidates': names})
        plan = []
        for condition, size, owner in books:
            for rep in range(CONFIG['n_reps']):
                for learner in CONFIG['learners']:
                    run_id = f'{condition}_{size}_o{owner}_r{rep}_{learner}'
                    plan.append({'id': run_id, 'condition': condition, 'size': size, 'owner': owner, 'rep': rep, 'learner': learner, 'seed': derive_seed('run', condition, size, owner, rep, learner)})
        plan.sort(key=lambda run: (list(CONFIG['sizes']).index(run['size']), run['condition'], run['owner'], run['rep'], run['learner']))
        assert len(plan) == 300 and len({p['seed'] for p in plan}) == 300
        json_write(ROOT / 'plan.json', {'observers': names, 'special': special, 'runs': plan})
        for key, value in counts.items():
            print(f'{key}: {value["lines"]} lines, {value["tokens"]} tokens')
        print('Build checks:', len(audit), 'passed')
    return books, audit


if __name__ == '__main__':
    build()
