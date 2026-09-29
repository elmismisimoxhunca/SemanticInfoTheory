"""E1a-long: audit before any hits, fixed tests at the final checkpoint, descriptive curves."""
from collections import Counter
import json
import math
from scipy.stats import binomtest, fisher_exact
from common import CONFIG, ROOT, json_read
from freeze import verify
from learners import choose, ordered_probes

FAMILIES = ['narrator', 'heldout', 'lane_colour', 'lane_resident', 'speaker_colour', 'ring_colour', 'ring_resident', 'narrator_colour']
CHANCE = {'narrator': 1/8, 'heldout': 1/3, 'lane_colour': 1/6, 'lane_resident': 1/3, 'speaker_colour': 1/6,
          'ring_colour': 1/2, 'ring_resident': 1/8, 'narrator_colour': 1/2}


def families(probes):
    return ['narrator'] + ['heldout'] * len(probes['heldout']) + [p['family'] for p in probes['facts']]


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
    checks['input checks'] = all(json_read('audit_inputs.json')['checks'].values())
    checks['unique seeds and IDs'] = len({r['seed'] for r in plan}) == len(plan) == len({r['id'] for r in plan}) == 9
    path = ROOT / 'results/results.jsonl'
    records = []
    try:
        if path.exists():
            records = [json.loads(line) for line in path.read_text().splitlines()]
        checks['valid result JSON'] = True
    except (ValueError, KeyError):
        checks['valid result JSON'] = False
    expected = {r['id']: r for r in plan}
    checks['complete unique plan, no unplanned IDs'] = Counter(r.get('id') for r in records) == Counter(expected.keys())
    checks['matching plan fields'] = all(all(r.get(k) == v for k, v in expected[r['id']].items()) for r in records if r.get('id') in expected)
    checks['result freeze digests'] = frozen is not None and all(r.get('freeze_digest') == frozen for r in records)
    errors = [f"{r.get('id')}: {r['error']}" for r in records if 'error' in r]
    checks['no run errors'] = not errors
    cfg = CONFIG['transformer']
    schedule = list(range(cfg['eval_every'], cfg['steps'] + 1, cfg['eval_every']))
    def valid(r):
        rows = ordered_probes(probes[f"{r['condition']}_{r['size']}"])
        final = r['checkpoints'][-1]
        return (r['steps'] == cfg['steps'] and [c['step'] for c in r['checkpoints']] == schedule and
                all(len(c['choices']) == len(c['margins']) == len(rows) and all(math.isfinite(m) for m in c['margins'])
                    for c in r['checkpoints']) and
                all(len(s) == len(q['candidates']) and all(math.isfinite(v) for v in s) and choose(s, r['seed'])[0] == c
                    for s, q, c in zip(final['logprobs'], rows, final['choices'])))
    try:
        checks['complete schedule, finite and seeded probes'] = all(valid(r) for r in records if 'error' not in r)
    except (KeyError, ValueError, TypeError, IndexError):
        checks['complete schedule, finite and seeded probes'] = False
    return checks, records, errors, frozen


def hits(records, probes, family, index=-1):
    """Pooled (hits, trials) for one probe family at one checkpoint."""
    h = n = 0
    for r in records:
        p = probes[f"{r['condition']}_{r['size']}"]
        c = r['checkpoints'][index]
        for fam, q, choice in zip(families(p), ordered_probes(p), c['choices']):
            if fam == family:
                h += choice == q['target']
                n += 1
    return h, n


def stats(records):
    probes = json_read('probes.json')
    alpha = CONFIG['alpha']
    by = {c: [r for r in records if r['condition'] == c] for c in CONFIG['conditions']}
    lines = ['## Final checkpoint (step 60,000), by condition and family',
             '| Family (chance) | ' + ' | '.join(CONFIG['conditions']) + ' |', '| --- |' + ' ---: |' * len(by)]
    for fam in FAMILIES:
        cells = []
        for c in CONFIG['conditions']:
            h, n = hits(by[c], probes, fam)
            cells.append(f'{h}/{n}')
        lines.append(f'| {fam} ({CHANCE[fam]:.3g}) | ' + ' | '.join(cells) + ' |')
    c1_h, c1_n = hits(by['c1a'], probes, 'narrator')
    c1p = binomtest(c1_h, c1_n, 1/8, alternative='greater').pvalue
    kh, kn = hits(by['k128'], probes, 'heldout')
    sh, sn = hits(by['s128'], probes, 'heldout')
    primary = fisher_exact([[kh, kn - kh], [sh, sn - sh]], alternative='greater').pvalue
    k_chance = binomtest(kh, kn, 1/3, alternative='greater').pvalue
    colour = binomtest(*hits(by['k128'], probes, 'lane_colour'), 1/6, alternative='greater').pvalue
    resident = binomtest(*hits(by['k128'], probes, 'lane_resident'), 1/3, alternative='greater').pvalue
    lines.append('## Fixed tests (one-sided; alpha = 0.01)\n'
                 f'C1a narrator validity: {c1_h}/{c1_n}, exact p={c1p:.8g}. '
                 f'Primary held-out k128 > s128: {kh}/{kn} vs {sh}/{sn}, Fisher p={primary:.8g}. '
                 f'k128 held-out > 1/3: exact p={k_chance:.8g}. '
                 f'Storage in k128: lane_colour p={colour:.8g}; lane_resident p={resident:.8g}.')
    lines += ['## Curves (descriptive): pooled hits per checkpoint',
              '| Step | ' + ' | '.join(f'{c} {f}' for c in CONFIG['conditions'] for f in ('heldout', 'narrator', 'lane_colour', 'lane_resident')) + ' | loss (k128, s128, c1a) |',
              '| ---: |' + ' ---: |' * (4 * len(by) + 1)]
    first = None
    for i, step in enumerate(c['step'] for c in by['k128'][0]['checkpoints']):
        cells = [f'{hits(by[c], probes, f, i)[0]}' for c in CONFIG['conditions'] for f in ('heldout', 'narrator', 'lane_colour', 'lane_resident')]
        loss = ', '.join(f"{sum(r['checkpoints'][i]['loss_ema'] for r in by[c]) / len(by[c]):.3f}" for c in CONFIG['conditions'])
        lines.append(f'| {step} | ' + ' | '.join(cells) + f' | {loss} |')
        if first is None and hits(by['k128'], probes, 'heldout', i)[0] >= 40:
            first = step
    lines.append(f'First checkpoint with k128 held-out >= 40/48: {first if first else "none"}.')
    stored = colour < alpha and resident < alpha
    if c1p >= alpha:
        reading, consequence = 'Probe insensitive. Inconclusive.', 'Review before E3.'
    elif primary < alpha and k_chance < alpha:
        reading, consequence = ("The rule is recovered with long training: E1a's null was a training-budget limit.",
                                'E3 in the grokking regime is viable; size it by the checkpoint curve.')
    elif stored:
        reading, consequence = ('Premises stored but not chained at 60,000 steps.',
                                "E3 needs E4's stepwise probe as central and a further lever (weight decay, depth, scale).")
    else:
        reading, consequence = ('The learner did not store the premises.',
                                "E1a's null does not bear on derivation; fix storage before E3.")
    lines += [f'## Reading\n{reading}', f'## Consequence for E3\n{consequence}']
    return '\n\n'.join(lines)


def main():
    checks, records, errors, frozen = audit()
    lines = ['# E1a-long report', f'Freeze digest: `{frozen}`', '## Audit']
    lines.extend(f'- {key}: {"PASS" if value else "FAIL"}' for key, value in checks.items())
    lines += ['## Errors\n' + ('\n'.join('- ' + e for e in errors) if errors else 'None.')]
    if not all(checks.values()):
        lines.append('## Reading\n**AUDIT FAILED — do not interpret**. No recovery rates are available.')
        (ROOT / 'report.md').write_text('\n\n'.join(lines) + '\n')
        print('AUDIT FAILED — do not interpret; no recovery rates produced.')
        return
    lines += ['## Hardware and time', f"- {records[0]['gpu']}: {sum(r['seconds'] for r in records):.1f} seconds"]
    lines.append(stats(records))
    (ROOT / 'report.md').write_text('\n\n'.join(lines) + '\n')
    print('E1a-long audit passed; report.md written.')


if __name__ == '__main__':
    main()
