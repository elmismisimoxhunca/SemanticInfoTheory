"""Owner-authorized audit-only E1a exception; not part of the original freeze."""
from collections import Counter
import json
from common import ROOT, file_digest, json_read
from freeze import verify
from analyze_e1a import audit, stats

EXPECTED = {
    'FREEZE_E1a.json': '42bee38a2b57b3ccfef7c285244ef1b8faabe535e486d03a6c7d253cc9bb177c',
    'analyze_e1a.py': '2a8cd5036556d7f40178ee71c06e63b2152ccf2548f1f1f87d2d7635565295f5',
    'results/results_e1a.jsonl': 'cfd7778a43f3cdea2fc84a8ac3f05a7e33d576e5de1f22cb0ff13f85bf4d6584',
    'results/smoke_e1a.jsonl': '02bbe2e260fd77430488ebf841c147f5299940fa728ab073da002d13a88c5c2d',
}
BROKEN_CHECK = 'complete unique plan, no unplanned IDs'


def main():
    if any(file_digest(ROOT / name) != digest for name, digest in EXPECTED.items()):
        raise RuntimeError('Original frozen inputs or raw outputs changed; exception forbidden')
    frozen = verify()
    checks, records, errors, audited_freeze = audit()
    if frozen != audited_freeze or set(checks) != {
        'frozen inputs verify', 'build checks', 'unique seeds and IDs', 'valid result JSON',
        BROKEN_CHECK, 'matching plan fields', 'result freeze digests', 'no run errors',
        'finite and seeded probes'}:
        raise RuntimeError('Unexpected frozen audit status')
    if checks[BROKEN_CHECK] or not all(value for name, value in checks.items() if name != BROKEN_CHECK) or errors:
        raise RuntimeError('A different audit result occurred; no statistics allowed')
    plan = json_read('plan.json')['runs']
    actual = Counter(r['id'] for r in records)
    expected = Counter(r['id'] for r in plan)
    if actual != expected or len(records) != len(plan) or len(plan) != 90:
        raise RuntimeError('Corrected completeness audit failed; no statistics allowed')
    ordered = sorted(records, key=lambda r: r['id'])
    (ROOT / 'results_e1a_all.jsonl').write_text(''.join(json.dumps(r, separators=(',', ':')) + '\n' for r in ordered))
    lines = ['# E1a report — owner-authorized audit-only exception',
             'See [`AUDIT_EXCEPTION.md`](AUDIT_EXCEPTION.md) for authorization, the exact bug, immutable input hashes, and interpretation limits.',
             f'Freeze digest: `{frozen}`', '## Audit',
             f'- Original frozen completeness check: FAIL (known `Counter(expected)` software bug; preserved in `report_e1a_original_audit_failed.md`).',
             '- Corrected ID-count check (`Counter(expected.keys())`): PASS (90 unique planned IDs; no missing, duplicate, or unplanned IDs).']
    lines.extend(f'- {name}: PASS' for name, value in checks.items() if name != BROKEN_CHECK and value)
    lines += ['## Errors\nNone.', '## Hardware and time',
              '\n'.join(f'- {gpu}: {sum(r["seconds"] for r in records if r["gpu"] == gpu):.1f} seconds' for gpu in sorted({r['gpu'] for r in records})),
              f'Total run time: {sum(r["seconds"] for r in records):.1f} seconds.', '## Books (lines, tokens)']
    lines += [f'- {name}: {count["lines"]}, {count["tokens"]}' for name, count in json_read('audit_build_e1a.json')['books'].items()]
    lines.append(stats(records))  # frozen prespecified tests and reading, unchanged
    (ROOT / 'report_e1a.md').write_text('\n\n'.join(lines) + '\n')
    print('Authorized corrected audit passed; E1a report and merged results written.')


if __name__ == '__main__':
    main()
