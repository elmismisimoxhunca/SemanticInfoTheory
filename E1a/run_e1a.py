"""Blinded, resumable E1a runner; main results never summarized here."""
import argparse
import json
import math
import os
import time
from datetime import datetime, timezone
import torch
from common import ROOT, json_read
from freeze import verify
from learners import transformer


def execute(run, frozen, cap=None):
    start = time.monotonic()
    words = (ROOT / 'books' / f"{run['condition']}_{run['size']}.txt").read_text().split()
    vocab = json_read('vocab.json')
    probes = json_read('probes.json')[f"{run['condition']}_{run['size']}"]
    responses, hidden, summary, steps = transformer(words, vocab, probes, run['seed'], cap)
    if len(responses) != 17 or any(len(x['logprobs']) != n or not all(math.isfinite(p) for p in x['logprobs']) for x, n in zip(responses, [8] + [3] * 16)):
        raise ValueError('non-finite or incomplete probe log-probabilities')
    result = dict(run, freeze_digest=frozen, logprobs=responses[0]['logprobs'],
                  choice=responses[0]['choice'], tie=responses[0]['tie'], hidden=hidden,
                  heldout=responses[1:], final_loss_ema=summary['final_loss_ema'], steps=steps,
                  n_tokens=len(words), seconds=time.monotonic() - start,
                  gpu=torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU',
                  torch_version=torch.__version__, cuda_version=torch.version.cuda,
                  timestamp=datetime.now(timezone.utc).isoformat())
    if cap is not None:
        result['first20_loss'] = summary['first20_loss']
    return result


def append(path, result):
    with path.open('a') as f:
        f.write(json.dumps(result, separators=(',', ':')) + '\n')
        f.flush()
        os.fsync(f.fileno())


def smoke():
    plan = json_read('plan.json')['runs']
    runs = [r for r in plan if r['condition'] in ('c1a', 'k128') and r['size'] == 'S' and r['rep'] == 0]
    output = ROOT / 'results/smoke_e1a.jsonl'
    if output.exists():
        raise RuntimeError('Existing smoke output must not be overwritten')
    prepared = []
    for run in runs:
        result = execute(run, 'pre-freeze-smoke', cap=300)
        if result['final_loss_ema'] > 0.7 * result['first20_loss']:
            raise RuntimeError('Transformer smoke loss failed to fall by 30%')
        prepared.append(result)
    for result in prepared:
        append(output, result)
    print('Smoke PASS: both losses fell >=30%; all 17 probes per run finite.')
    print('C1a narrator choice:', next(r['choice'] for r in prepared if r['condition'] == 'c1a'))


def run():
    frozen = verify()
    plan = json_read('plan.json')['runs']
    path = ROOT / 'results/results_e1a.jsonl'
    done = set()
    if path.exists():
        planned = {r['id'] for r in plan}
        for line in path.read_text().splitlines():
            obj = json.loads(line)
            if obj['id'] not in planned or obj['id'] in done or obj['freeze_digest'] != frozen:
                raise RuntimeError('Invalid result ID, duplicate ID, or freeze mismatch')
            done.add(obj['id'])
    print(f'{len(done)}/{len(plan)} complete', flush=True)
    for item in plan:
        if item['id'] in done:
            continue
        for attempt in range(2):
            try:
                result = execute(item, frozen)
                break
            except Exception as exc:
                if attempt == 1:
                    result = dict(item, freeze_digest=frozen, error=f'{type(exc).__name__}: {exc}',
                                  gpu=torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU',
                                  torch_version=torch.__version__, cuda_version=torch.version.cuda,
                                  timestamp=datetime.now(timezone.utc).isoformat())
        append(path, result)
        done.add(item['id'])
        print(f'{len(done)}/{len(plan)} complete', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--smoke', action='store_true')
    mode.add_argument('--run', action='store_true')
    args = parser.parse_args()
    (ROOT / 'results').mkdir(exist_ok=True)
    smoke() if args.smoke else run()
