"""E1a frozen-input inventory and SHA-256 verification."""
import argparse
from common import ROOT, digest, file_digest, json_read, json_write

INPUTS = ['E1a_IMPLEMENTATION_SPEC.md', 'config.json', 'common.py', 'world.py', 'make_books.py',
          'learners.py', 'freeze.py', 'run_e1a.py', 'analyze_e1a.py', 'vocab.json',
          'probes.json', 'plan.json', 'audit_build_e1a.json']


def inventory():
    return sorted(INPUTS + [str(p.relative_to(ROOT)) for p in (ROOT / 'books').glob('*.txt')] +
                  [str(p.relative_to(ROOT)) for p in (ROOT / 'tests').glob('test*.py')])


def freeze_digest(files):
    import json
    return digest(json.dumps(files, sort_keys=True, separators=(',', ':')).encode())


def write():
    if not (ROOT / 'results/smoke_e1a.jsonl').exists():
        raise RuntimeError('Smoke must pass before freeze')
    files = {name: file_digest(ROOT / name) for name in inventory()}
    data = {'files': files, 'digest': freeze_digest(files)}
    json_write(ROOT / 'FREEZE_E1a.json', data)
    return data['digest']


def verify():
    data = json_read('FREEZE_E1a.json')
    if sorted(data['files']) != inventory() or any(not (ROOT / name).is_file() or file_digest(ROOT / name) != value for name, value in data['files'].items()) or freeze_digest(data['files']) != data['digest']:
        raise RuntimeError('FREEZE_E1a mismatch: main runs forbidden')
    return data['digest']


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=['write', 'verify'])
    args = parser.parse_args()
    print(write() if args.action == 'write' else verify())
