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
    def progress(step,total,seconds):
        data={'run_id':run['id'],'step':step,'steps':total,'elapsed_seconds':seconds,'utc':datetime.now(timezone.utc).isoformat()}
        temporary=ROOT/'results/progress.tmp'
        temporary.write_text(json.dumps(data)+'\n')
        os.replace(temporary,ROOT/'results/progress.json')
    result=train(words,vocab,queries,run['seed'],steps=300 if smoke else None,every=100 if smoke else None,
                 progress=None if smoke else progress)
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
    train_sec=sum(r['seconds']-r['evaluation_seconds'] for r in results)/sum(r['steps'] for r in results)
    eval_sec=sum(r['evaluation_seconds'] for r in results)/sum(len(r['checkpoints']) for r in results)
    hours=CONFIG['worlds']*len(CONFIG['conditions'])*(CONFIG['transformer']['steps']*train_sec+
           (CONFIG['transformer']['steps']//CONFIG['transformer']['eval_every'])*eval_sec)/3600
    atomic_result(ROOT/'runtime_assessment.json',{'calibration_world':-1,'training_seconds_per_step':train_sec,
        'evaluation_seconds_per_checkpoint':eval_sec,'estimated_total_hours':hours,
        'note':'Separate-world smoke timing only; no recovery inspected; short-run estimate, not a guarantee.'})
    print(f'Smoke passed: finite probes, >=30% loss reduction; training {train_sec:.5f}s/step; estimated {hours:.2f} hours.',flush=True)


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
        print(f'Starting {run["id"]} at {datetime.now(timezone.utc).isoformat()}',flush=True)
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
