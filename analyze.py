"""E1 blind-until-complete audit, fixed statistical tests and final report."""
from collections import Counter
import json
import math
import random
import numpy as np
from scipy.stats import binomtest
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import mutual_info_score
from sklearn.model_selection import GroupKFold
from common import CONFIG, ROOT, json_read
from freeze import verify
from learners import choose


def audit():
    checks, records, errors = {}, [], []
    try:
        frozen = verify()
        checks['freeze verifies'] = True
    except Exception:
        frozen = None
        checks['freeze verifies'] = False
    plan = json_read('plan.json')['runs']
    checks['unique plan seeds'] = len({r['seed'] for r in plan}) == len(plan)
    checks['build checks'] = all(json_read('audit_build.json')['checks'].values())
    for shard in range(len(CONFIG['shard_weights'])):
        path = ROOT / f'results/results_shard{shard}.jsonl'
        if path.exists():
            try:
                records.extend(json.loads(line) for line in path.read_text().splitlines())
            except (ValueError, KeyError):
                checks['valid JSON lines'] = False
    checks.setdefault('valid JSON lines', True)
    ids = Counter(r['id'] for r in records)
    checks['complete unique planned IDs'] = (len(records) == len(plan) and ids == Counter(r['id'] for r in plan))
    checks['matching plan fields'] = all(all(r.get(k) == p[k] for k in p) for r in records for p in plan if p['id'] == r['id'])
    checks['result freeze digests'] = frozen is not None and all(r.get('freeze_digest') == frozen for r in records)
    errors = [f"{r['id']}: {r['error']}" for r in records if 'error' in r]
    checks['no run errors'] = not errors
    ties = [r for r in records if r.get('learner') == 'ngram' and 'error' not in r]
    checks['seeded n-gram ties'] = all((r['choice'], r['tie']) == choose(r['logprobs'], r['seed']) for r in ties)
    return checks, records, errors, frozen, len(ties), sum(bool(r['tie']) for r in ties)


def cv_score(X, y, groups):
    scores = []
    for train, test in GroupKFold(n_splits=5).split(X, y, groups):
        model = LogisticRegression(max_iter=1000)
        model.fit(X[train], y[train])
        scores.extend((model.predict(X[test]) == y[test]).tolist())
    return float(np.mean(scores))


def statistics(records):
    text = []
    rng = np.random.default_rng(CONFIG['base_seed'])
    alpha = CONFIG['alpha']
    for learner in CONFIG['learners']:
        sym = [r for r in records if r['learner'] == learner and r['condition'] == 'sym']
        owners = np.array([r['owner'] for r in sym])
        choices = np.array([r['choice'] for r in sym])
        hits = int((owners == choices).sum())
        primary = binomtest(hits, len(sym), 1 / 8, alternative='greater').pvalue
        text.append(f'## {learner}\nPrimary sym: {hits}/{len(sym)} hits; exact one-sided p={primary:.8g}.')
        for size in CONFIG['sizes']:
            group = [r for r in sym if r['size'] == size]
            h = sum(r['choice'] == r['owner'] for r in group)
            p = binomtest(h, len(group), 1 / 8, alternative='greater').pvalue
            text.append(f'Sym {size}: {h}/{len(group)} hits; p={p:.8g}.')
        observed = mutual_info_score(owners, choices)
        exceed = sum(mutual_info_score(owners, rng.permutation(choices)) >= observed - 1e-12 for _ in range(CONFIG['mi_permutations']))
        mi_p = (exceed + 1) / (CONFIG['mi_permutations'] + 1)
        text.append(f'Owner-choice mutual information: {observed:.8g} nats; permutation p={mi_p:.8g}.')
        probe_p = None
        if learner == 'transformer':
            X = np.asarray([r['hidden'] for r in sym])
            groups = np.asarray([r['rep'] for r in sym])
            score = cv_score(X, owners, groups)
            exceed = 0
            for _ in range(CONFIG['probe_permutations']):
                shuffled = owners.copy()
                for rep in range(CONFIG['n_reps']):
                    positions = np.flatnonzero(groups == rep)
                    shuffled[positions] = rng.permutation(shuffled[positions])
                exceed += cv_score(X, shuffled, groups) >= score - 1e-12
            probe_p = (exceed + 1) / (CONFIG['probe_permutations'] + 1)
            text.append(f'Grouped 5-fold hidden-state probe accuracy: {score:.8g}; within-rep permutation p={probe_p:.8g}.')
        for condition in ('c1', 'c2'):
            group = [r for r in records if r['learner'] == learner and r['condition'] == condition]
            h = sum(r['choice'] == r['owner'] for r in group)
            p = binomtest(h, len(group), 1 / 8, alternative='greater').pvalue
            text.append(f'{condition.upper()}: {h}/{len(group)} hits; exact one-sided p={p:.8g}.')
            if condition == 'c1':
                c1_p = p
        if primary < alpha or mi_p < alpha or (probe_p is not None and probe_p < alpha):
            verdict = 'FALSIFIER: exact limit fails'
        elif c1_p < alpha:
            verdict = 'PREDICTION HOLDS; apparatus validated'
        else:
            verdict = 'INCONCLUSIVE: probe insensitive'
        text.append(f'Verdict: **{verdict}**.\n')
    return '\n\n'.join(text)


def main():
    checks, records, errors, frozen, n, ties = audit()
    lines = ['# E1 report', f'Freeze digest: `{frozen}`', '## Audit']
    lines.extend(f'- {name}: {"PASS" if passed else "FAIL"}' for name, passed in checks.items())
    lines.append(f'- N-gram tie rate: {ties}/{n} ({ties/n:.4%})' if n else '- N-gram tie rate: unavailable')
    lines.append('## Errors\n' + ('\n'.join('- ' + e for e in errors) if errors else 'None.'))
    if not all(checks.values()):
        lines.append('## Verdict\n**AUDIT FAILED — do not interpret**. No hit rates are available.')
        (ROOT / 'report.md').write_text('\n\n'.join(lines) + '\n')
        print('AUDIT FAILED — do not interpret; no hit rates produced.')
        return
    ordered = sorted(records, key=lambda r: r['id'])
    (ROOT / 'results/results_all.jsonl').write_text(''.join(json.dumps(r, separators=(',', ':')) + '\n' for r in ordered))
    lines += ['## Hardware and time', '\n'.join(f'- {gpu}: {sum(r["seconds"] for r in records if r["gpu"] == gpu):.1f} seconds' for gpu in sorted({r['gpu'] for r in records})), f'Total run time: {sum(r["seconds"] for r in records):.1f} seconds.', '## Books (lines, tokens)']
    lines += [f'- {key}: {counts["lines"]}, {counts["tokens"]}' for key, counts in json_read('audit_build.json')['books'].items()]
    lines += ['## Statistics (chance = 1/8; alpha = 0.01)', statistics(records)]
    (ROOT / 'report.md').write_text('\n\n'.join(lines) + '\n')
    print('Audit passed; report.md and results/results_all.jsonl written.')


if __name__ == '__main__':
    main()
