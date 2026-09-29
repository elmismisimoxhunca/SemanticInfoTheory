"""E1a: audit before any hits, fixed tests, and theory-vocabulary report."""
from collections import Counter
import json
import math
import numpy as np
from scipy.stats import binomtest, fisher_exact, norm
from common import CONFIG, ROOT, json_read
from freeze import verify
from learners import choose
from make_books import CONDITIONS


def audit():
    checks = {}
    try:
        frozen = verify()
        checks['frozen inputs verify'] = True
    except Exception:
        frozen = None
        checks['frozen inputs verify'] = False
    plan = json_read('plan.json')['runs']
    probes = json_read('probes.json')
    checks['build checks'] = all(json_read('audit_build_e1a.json')['checks'].values())
    checks['unique seeds and IDs'] = len({r['seed'] for r in plan}) == len(plan) == len({r['id'] for r in plan}) == 90
    path = ROOT / 'results/results_e1a.jsonl'
    records = []
    try:
        if path.exists():
            records = [json.loads(line) for line in path.read_text().splitlines()]
        checks['valid result JSON'] = True
    except (ValueError, KeyError):
        checks['valid result JSON'] = False
    expected = {r['id']: r for r in plan}
    checks['complete unique plan, no unplanned IDs'] = (Counter(r.get('id') for r in records) == Counter(expected))
    checks['matching plan fields'] = all(all(r.get(k) == value for k, value in expected[r['id']].items()) for r in records if r.get('id') in expected)
    checks['result freeze digests'] = frozen is not None and all(r.get('freeze_digest') == frozen for r in records)
    errors = [f"{r.get('id')}: {r['error']}" for r in records if 'error' in r]
    checks['no run errors'] = not errors
    def valid(r):
        p = probes[f"{r['condition']}_{r['size']}"]
        all_probes = [p['narrator'], *p['heldout']]
        outputs = [{'logprobs': r['logprobs'], 'choice': r['choice'], 'tie': r['tie']}, *r['heldout']]
        return len(outputs) == len(all_probes) == 17 and all(
            len(o['logprobs']) == len(q['candidates']) and all(math.isfinite(v) for v in o['logprobs']) and
            (o['choice'], o['tie']) == choose(o['logprobs'], r['seed'])
            for o, q in zip(outputs, all_probes))
    try:
        checks['finite and seeded probes'] = all(valid(r) for r in records if 'error' not in r)
    except (KeyError, ValueError, TypeError, IndexError):
        checks['finite and seeded probes'] = False
    return checks, records, errors, frozen


def trend_test(hits, n=15):
    x = np.arange(4, dtype=float)
    p = sum(hits) / (4 * n)
    variance = p * (1 - p) * (n * sum(x*x) - (n * sum(x))**2 / (4*n))
    if variance == 0:
        return 1.0
    z = sum(x * (np.asarray(hits) - n * p)) / math.sqrt(variance)
    return float(norm.sf(z))


def margin(scores, target):
    return scores[target] - max(value for i, value in enumerate(scores) if i != target)


def stats(records):
    probes = json_read('probes.json')
    lines = ['## Statistics (one-sided; alpha = 0.01)', 'Chance is 1/8 for narrator probes and 1/3 for held-out probes.']
    narrator, heldout = {}, {}
    for condition in CONDITIONS:
        subset = [r for r in records if r['condition'] == condition]
        narrator[condition] = sum(r['choice'] == probes[f"{condition}_{r['size']}"]['narrator']['target'] for r in subset)
        h = sum(o['choice'] == q['target'] for r in subset for o, q in zip(r['heldout'], probes[f"{condition}_{r['size']}"]['heldout']))
        heldout[condition] = h
        npval = binomtest(narrator[condition], len(subset), 1/8, alternative='greater').pvalue
        hpval = binomtest(h, 16 * len(subset), 1/3, alternative='greater').pvalue
        lines.append(f'### {condition}\nNarrator recovered: {narrator[condition]}/{len(subset)}; exact binomial p={npval:.8g}. '
                     f'Held-out recovered: {h}/{16*len(subset)}; exact binomial p={hpval:.8g}.')
        for size in CONFIG['sizes']:
            group = [r for r in subset if r['size'] == size]
            n_hit = sum(r['choice'] == probes[f'{condition}_{size}']['narrator']['target'] for r in group)
            h_hit = sum(o['choice'] == q['target'] for r in group for o, q in zip(r['heldout'], probes[f'{condition}_{size}']['heldout']))
            n_margins = [margin(r['logprobs'], probes[f'{condition}_{size}']['narrator']['target']) for r in group]
            h_margins = [margin(o['logprobs'], q['target']) for r in group for o, q in zip(r['heldout'], probes[f'{condition}_{size}']['heldout'])]
            lines.append(f'{size} (descriptive): narrator {n_hit}/5, held-out {h_hit}/80; '
                         f'mean target log-probability margin: narrator {np.mean(n_margins):.5f}, held-out {np.mean(h_margins):.5f}.')
    c1p = binomtest(narrator['c1a'], 15, 1/8, alternative='greater').pvalue
    narrator_fisher = fisher_exact([[narrator['k128'], 15 - narrator['k128']],
                                   [narrator['s128'], 15 - narrator['s128']]], alternative='greater').pvalue
    held_fisher = fisher_exact([[heldout['k128'], 240 - heldout['k128']],
                               [heldout['s128'], 240 - heldout['s128']]], alternative='greater').pvalue
    trend = trend_test([narrator[c] for c in ('k0', 'k8', 'k32', 'k128')])
    lines.append(f'## Fixed contrasts\nC1a narrator validity: exact p={c1p:.8g}. '
                 f'Primary narrator k128 > s128: one-sided Fisher p={narrator_fisher:.8g}. '
                 f'K-condition narrator trend (scores 0,1,2,3): one-sided Cochran–Armitage p={trend:.8g}. '
                 f'Held-out k128 > s128: one-sided Fisher p={held_fisher:.8g}.')
    c1 = c1p < CONFIG['alpha']
    h = held_fisher < CONFIG['alpha']
    n = narrator_fisher < CONFIG['alpha'] and trend < CONFIG['alpha']
    if not c1:
        reading, consequence = 'Probe insensitive with the new prefix. Inconclusive.', 'Fix the probe, then rerun as a new revision.'
    elif h and n:
        reading, consequence = 'The rule is carried by structure and transfers to the narrator.', 'Render stated instances of every world rule; withhold only some derived items as Neptunes.'
    elif h:
        reading, consequence = 'The rule is learned within the exemplar format but does not transfer to the self-located case.', 'Render stated instances of every rule; note first-person transfer difficulty relevant to E1’s exact limit.'
    elif not n:
        reading, consequence = 'The learner cannot induce the rule at this scale: a capacity limit.', 'E3 needs longer training, the grokking regime, and E4’s stepwise probe as central.'
    else:
        reading, consequence = 'Anomalous; report without interpretation.', 'Review before E3.'
    lines += [f'## Reading\n{reading}', f'## Consequence for E3\n{consequence}']
    return '\n\n'.join(lines)


def main():
    checks, records, errors, frozen = audit()
    lines = ['# E1a report', f'Freeze digest: `{frozen}`', '## Audit']
    lines.extend(f'- {key}: {"PASS" if value else "FAIL"}' for key, value in checks.items())
    lines += ['## Errors\n' + ('\n'.join('- ' + e for e in errors) if errors else 'None.')]
    if not all(checks.values()):
        lines.append('## Reading\n**AUDIT FAILED — do not interpret**. No recovery rates are available.')
        (ROOT / 'report_e1a.md').write_text('\n\n'.join(lines) + '\n')
        print('AUDIT FAILED — do not interpret; no recovery rates produced.')
        return
    ordered = sorted(records, key=lambda r: r['id'])
    (ROOT / 'results_e1a_all.jsonl').write_text(''.join(json.dumps(r, separators=(',', ':')) + '\n' for r in ordered))
    lines += ['## Hardware and time', '\n'.join(f'- {gpu}: {sum(r["seconds"] for r in records if r["gpu"] == gpu):.1f} seconds' for gpu in sorted({r['gpu'] for r in records})), f'Total run time: {sum(r["seconds"] for r in records):.1f} seconds.', '## Books (lines, tokens)']
    lines += [f'- {key}: {counts["lines"]}, {counts["tokens"]}' for key, counts in json_read('audit_build_e1a.json')['books'].items()]
    lines.append(stats(records))
    (ROOT / 'report_e1a.md').write_text('\n\n'.join(lines) + '\n')
    print('E1a audit passed; report_e1a.md and results_e1a_all.jsonl written.')


if __name__ == '__main__':
    main()
