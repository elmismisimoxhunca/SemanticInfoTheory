"""Blinded, resumable E1a-long runner; probe outcomes are never summarized here."""
import argparse
import json
import math
import os
import time
from datetime import datetime, timezone
import torch
from common import ROOT, json_read
from freeze import verify
from learners import ordered_probes, transformer


def execute(run, frozen, cap=None, eval_every=None):
    start = time.monotonic()
    words = (ROOT / 'books' / f"{run['condition']}_{run['size']}.txt").read_text().split()
    vocab = json_read('vocab.json')
    probes = json_read('probes.json')[f"{run['condition']}_{run['size']}"]
    checkpoints, summary, steps = transformer(words, vocab, probes, run['seed'], cap, eval_every)
    n = len(ordered_probes(probes))
    if not checkpoints or checkpoints[-1]['step'] != steps or any(
            len(c['choices']) != n or not all(math.isfinite(m) for m in c['margins']) for c in checkpoints) or not all(
            math.isfinite(v) for row in checkpoints[-1]['logprobs'] for v in row):
        raise ValueError('non-finite or incomplete probe outputs')
    result = dict(run, freeze_digest=frozen, checkpoints=checkpoints, final_loss_ema=summary['final_loss_ema'],
                  first20_loss=summary['first20_loss'], steps=steps, n_tokens=len(words),
                  seconds=time.monotonic() - start,
                  gpu=torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU',
                  torch_version=torch.__version__, cuda_version=torch.version.cuda,
                  timestamp=datetime.now(timezone.utc).isoformat())
    return result


def append(path, result):
    with path.open('a') as f:
        f.write(json.dumps(result, separators=(',', ':')) + '\n')
        f.flush()
        os.fsync(f.fileno())


def smoke():
    plan = json_read('plan.json')['runs']
    runs = [r for r in plan if r['condition'] in ('c1a', 'k128') and r['rep'] == 0]
    output = ROOT / 'results/smoke.jsonl'
    if output.exists():
        raise RuntimeError('Existing smoke output must not be overwritten')
    prepared = []
    for run in runs:
        result = execute(run, 'pre-freeze-smoke', cap=300, eval_every=100)
        if result['final_loss_ema'] > 0.7 * result['first20_loss']:
            raise RuntimeError('Transformer smoke loss failed to fall by 30%')
        if [c['step'] for c in result['checkpoints']] != [100, 200, 300]:
            raise RuntimeError('Checkpoint schedule wrong')
        prepared.append(result)
    for result in prepared:
        append(output, result)
    seconds = sum(r['seconds'] for r in prepared) / sum(r['steps'] for r in prepared)
    print(f'Smoke PASS: losses fell >=30%; all probes finite at every checkpoint; {seconds:.4f} s/step.')
    print('C1a narrator choice at step 300:', next(r['checkpoints'][-1]['choices'][0] for r in prepared if r['condition'] == 'c1a'))


def run():
    frozen = verify()
    plan = json_read('plan.json')['runs']
    path = ROOT / 'results/results.jsonl'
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
        print(f'{len(done)}/{len(plan)} complete at {datetime.now().strftime("%H:%M")}', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--smoke', action='store_true')
    mode.add_argument('--run', action='store_true')
    args = parser.parse_args()
    (ROOT / 'results').mkdir(exist_ok=True)
    smoke() if args.smoke else run()
