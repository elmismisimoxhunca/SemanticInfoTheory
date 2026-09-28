"""Resumable, blinded E1 shard runner and pre-freeze smoke test."""
import argparse
import json
import math
import os
import time
from datetime import datetime, timezone
import torch
from common import CONFIG, ROOT, json_read
from freeze import verify
from learners import ngram, transformer


def shard_for(index):
    pos = index % sum(CONFIG['shard_weights'])
    for shard, weight in enumerate(CONFIG['shard_weights']):
        if pos < weight:
            return shard
        pos -= weight
    raise AssertionError('invalid shard')


def execute(run, freeze_digest, cap=None):
    start = time.monotonic()
    name = f"{run['condition']}_{run['size']}_o{run['owner']}.txt"
    words = (ROOT / 'books' / name).read_text().split()
    vocab = json_read('vocab.json')
    probe = json_read('probes.json')
    if run['learner'] == 'ngram':
        scores, choice, tie, hidden, summary, steps = ngram(words, vocab, probe['prefix'], probe['candidates'], run['seed'])
    else:
        scores, choice, tie, hidden, summary, steps = transformer(words, vocab, probe['prefix'], probe['candidates'], run['seed'], cap)
    if len(scores) != 8 or not all(math.isfinite(score) for score in scores):
        raise ValueError('non-finite or incorrect probe output')
    result = dict(run, freeze_digest=freeze_digest, logprobs=scores, choice=choice, tie=tie,
                  final_loss_ema=summary['final_loss_ema'] if summary else None, steps=steps,
                  n_tokens=len(words), seconds=time.monotonic() - start,
                  gpu=torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU',
                  torch_version=torch.__version__, cuda_version=torch.version.cuda,
                  timestamp=datetime.now(timezone.utc).isoformat())
    if hidden is not None:
        result['hidden'] = hidden
    if cap is not None and summary is not None:
        result['first20_loss'] = summary['first20_loss']
    return result


def append(path, result):
    with path.open('a') as f:
        f.write(json.dumps(result, separators=(',', ':')) + '\n')
        f.flush()
        os.fsync(f.fileno())


def smoke():
    plan = json_read('plan.json')
    runs = [r for r in plan['runs'] if r['condition'] in ('sym', 'c1') and r['size'] == 'S' and r['owner'] == plan['special'] and r['rep'] == 0]
    output = ROOT / 'results/smoke.jsonl'
    if output.exists():
        raise RuntimeError('Smoke output already exists; do not overwrite')
    prepared = []
    for run in runs:
        result = execute(run, 'pre-freeze-smoke', cap=300)
        if run['learner'] == 'transformer' and not result['final_loss_ema'] <= 0.7 * result['first20_loss']:
            raise RuntimeError('Smoke loss did not fall by 30%')
        if run['condition'] == 'c1' and run['learner'] == 'ngram' and result['choice'] != plan['special']:
            raise RuntimeError('N-gram C1 smoke failed')
        prepared.append(result)
    for result in prepared:
        append(output, result)
    print('Smoke PASS: 4 probes finite; transformer loss criterion met; n-gram C1 recovered.')
    print('Transformer C1 choice:', prepared[[r['condition'] + r['learner'] for r in prepared].index('c1transformer')]['choice'])


def run_shard(shard):
    frozen = verify()
    plan = json_read('plan.json')['runs']
    runs = [run for i, run in enumerate(plan) if shard_for(i) == shard]
    path = ROOT / f'results/results_shard{shard}.jsonl'
    done = set()
    if path.exists():
        for line in path.read_text().splitlines():
            obj = json.loads(line)
            if obj['id'] in done or obj['id'] not in {r['id'] for r in runs} or obj['freeze_digest'] != frozen:
                raise RuntimeError('Invalid shard results: duplicate/unplanned ID or freeze mismatch')
            done.add(obj['id'])
    print(f'Shard {shard}: {len(done)}/{len(runs)} complete', flush=True)
    for run in runs:
        if run['id'] in done:
            continue
        for attempt in range(2):
            try:
                result = execute(run, frozen)
                break
            except Exception as exc:
                if attempt == 1:
                    result = dict(run, freeze_digest=frozen, error=f'{type(exc).__name__}: {exc}',
                                  gpu=torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU',
                                  torch_version=torch.__version__, cuda_version=torch.version.cuda,
                                  timestamp=datetime.now(timezone.utc).isoformat())
        append(path, result)
        done.add(run['id'])
        print(f'Shard {shard}: {len(done)}/{len(runs)} complete', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--smoke', action='store_true')
    mode.add_argument('--shard', type=int, choices=range(len(CONFIG['shard_weights'])))
    args = parser.parse_args()
    (ROOT / 'results').mkdir(exist_ok=True)
    if args.smoke:
        smoke()
    else:
        run_shard(args.shard)
