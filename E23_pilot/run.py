"""One exclusive GPU runner, atomic per-run records, blinded progress, no oracle access."""
import argparse
import fcntl
import json
import os
from datetime import datetime,timezone
from common import ROOT,CONFIG,seed,read_json
from freeze import verify
from learner import train


def atomic_result(path,result):
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists(): raise RuntimeError('Refusing to overwrite completed record')
    temporary=path.with_suffix('.tmp')
    with temporary.open('w') as f:
        json.dump(result,f,separators=(',',':'));f.write('\n');f.flush();os.fsync(f.fileno())
    os.replace(temporary,path)
    fd=os.open(path.parent,os.O_DIRECTORY)
    try: os.fsync(fd)
    finally: os.close(fd)


def execute(run,frozen,smoke=False):
    words=(ROOT/f"books/{run['id']}.txt").read_text().split()
    queries=read_json(ROOT/f"queries/{run['id']}.json")
    vocab=read_json(ROOT/'vocab.json')
    result=train(words,vocab,queries,run['seed'],steps=300 if smoke else None,every=100 if smoke else None)
    return dict(result,**run,freeze_digest=frozen,timestamp=datetime.now(timezone.utc).isoformat())


def smoke_run():
    if (ROOT/'FREEZE.json').exists(): raise RuntimeError('Already frozen')
    out=ROOT/'results/smoke.json'
    if out.exists(): raise RuntimeError('Preserve existing smoke')
    results=[]
    for c in CONFIG['conditions']:
        r=execute({'id':f'w-1_{c}','world':-1,'condition':c,'seed':seed('train',-1)},'smoke',True)
        if r['final_loss_ema']>.7*r['first20_loss']: raise RuntimeError('Smoke loss reduction <30%')
        if [p['step'] for p in r['checkpoints']]!=[100,200,300]: raise RuntimeError('Smoke schedule')
        results.append(r)
    atomic_result(out,results)
    sec=sum(r['seconds'] for r in results)/600
    print(f'Smoke passed: finite probes, >=30% loss reduction, {sec:.5f}s/step; estimated training hours {sec*CONFIG["worlds"]*2*CONFIG["transformer"]["steps"]/3600:.2f}',flush=True)


def production():
    frozen=verify();plan=read_json(ROOT/'plan.json')
    from analyze import validate_record
    folder=ROOT/'results/runs';folder.mkdir(parents=True,exist_ok=True)
    expected={r['id']:r for r in plan}
    done=set()
    for path in folder.glob('*.json'):
        r=read_json(path)
        if r.get('id') not in expected or path.stem!=r['id']: raise RuntimeError('Unplanned result file')
        validate_record(r,expected[r['id']],frozen)
        done.add(r['id'])
    print(f'{len(done)}/{len(plan)} complete',flush=True)
    for run in plan:
        if run['id'] in done: continue
        verify()
        result=execute(run,frozen)
        validate_record(result,run,frozen)
        atomic_result(folder/f"{run['id']}.json",result)
        done.add(run['id'])
        print(f'{len(done)}/{len(plan)} complete at {datetime.now(timezone.utc).isoformat()}',flush=True)
    print('All planned runs saved; audit and analysis may now run.',flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['smoke','run']);args=p.parse_args()
    (ROOT/'results').mkdir(exist_ok=True)
    with (ROOT/'results/runner.lock').open('a') as lock:
        try: fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError: raise SystemExit('Another pilot runner holds the lock')
        if args.mode=='smoke': smoke_run()
        else:
            production()
            from analyze import main
            raise SystemExit(main())
