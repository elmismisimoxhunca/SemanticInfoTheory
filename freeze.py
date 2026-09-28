"""Freeze every E1 input and verify before all main runs."""
import argparse
from common import ROOT, digest, file_digest, json_read, json_write

INPUTS = ['config.json', 'common.py', 'world.py', 'make_books.py', 'learners.py', 'freeze.py', 'run_e1.py', 'analyze.py', 'vocab.json', 'probes.json', 'plan.json', 'audit_build.json']


def inventory():
    return sorted(INPUTS + [str(p.relative_to(ROOT)) for p in (ROOT / 'books').glob('*.txt')] +
                  [str(p.relative_to(ROOT)) for p in (ROOT / 'tests').glob('test*.py')])


def freeze_digest(files):
    import json
    return digest(json.dumps(files, sort_keys=True, separators=(',', ':')).encode())


def write():
    if not (ROOT / 'results/smoke.jsonl').exists():
        raise RuntimeError('Smoke test must pass before freeze')
    files = {name: file_digest(ROOT / name) for name in inventory()}
    data = {'files': files, 'digest': freeze_digest(files)}
    json_write(ROOT / 'FREEZE.json', data)
    return data['digest']


def verify():
    data = json_read('FREEZE.json')
    if sorted(data['files']) != inventory() or any(not (ROOT / name).is_file() or file_digest(ROOT / name) != value for name, value in data['files'].items()) or freeze_digest(data['files']) != data['digest']:
        raise RuntimeError('FREEZE mismatch: main runs forbidden')
    return data['digest']


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=['write', 'verify'])
    args = parser.parse_args()
    print(write() if args.action == 'write' else verify())
