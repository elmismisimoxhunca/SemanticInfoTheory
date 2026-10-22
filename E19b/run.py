"""Exclusive local GPU runner. Main outputs remain hidden until full audited grid."""
import argparse
import fcntl
import json
import os
import tempfile
from datetime import datetime, timezone
from common import ROOT, CONFIG, seed, read_json
from freeze import atomic_json, verify, verify_pre, runtime_estimate
from learner import train
from runtime import metadata, resources
from validation import validate_record


def write_progress(phase, completed, total, step, steps, seconds):
    """Parent-authorized operational telemetry only; no identity, arm or scores."""
    data={'phase':phase,'completed_runs':completed,'total_runs':total,'current_step':step,
          'steps_per_run':steps,'current_run_seconds':seconds,'utc':datetime.now(timezone.utc).isoformat()}
    folder=ROOT/'results';folder.mkdir(exist_ok=True)
    fd,name=tempfile.mkstemp(prefix='.blindedprogress.',suffix='.tmp',dir=folder)
    with os.fdopen(fd,'w') as out:
        json.dump(data,out);out.write('\n');out.flush();os.fsync(out.fileno())
    os.replace(name,folder/'blindedprogress.json')
    directory=os.open(folder,os.O_DIRECTORY)
    try: os.fsync(directory)
    finally: os.close(directory)


def execute(run, frozen, smoke=False, progress=None):
    provenance=metadata()
    if provenance!=read_json(ROOT/'runtime.json'): raise RuntimeError('Fixed runtime changed')
    before=resources()
    if not smoke and before['free_bytes']<read_json(ROOT/'runtime_assessment.json')['max_peak_reserved_bytes']:
        raise RuntimeError('Insufficient available VRAM; no workloads modified')
    words=(ROOT/f"books/{run['id']}.txt").read_text().split()
    queries=read_json(ROOT/f"queries/{run['id']}.json")
    gates=CONFIG['operational_gates']
    resource_samples=[]
    def monitor(): resource_samples.append(resources())
    result=train(words,read_json(ROOT/'vocab.json'),queries,run['seed'],
                 steps=gates['smoke_steps'] if smoke else None,every=gates['smoke_every'] if smoke else None,monitor=monitor,progress=progress)
    after=resources()
    if smoke:
        # Calibration exposes optimization/finite/timing only, never recovery.
        result['checkpoints']=[{'step':c['step'],'loss_ema':c['loss_ema']} for c in result['checkpoints']]
    return dict(result,**run,freeze_digest=frozen,provenance=provenance,
                resources_before=before,resources_after=after,resource_samples=resource_samples,timestamp=datetime.now(timezone.utc).isoformat())


def smoke_run():
    pre=verify_pre()
    if (ROOT/'FREEZE.json').exists() or (ROOT/'results/smoke.json').exists(): raise RuntimeError('Refusing repeated calibration')
    results=[]
    folder=ROOT/'results/calibration'; folder.mkdir(parents=True,exist_ok=True)
    expected={f'w-1_{e}_{c}' for e in CONFIG['encodings'] for c in CONFIG['conditions']}
    if any(p.stem not in expected for p in folder.glob('*.json')): raise RuntimeError('Unexpected calibration record')
    for e in CONFIG['encodings']:
        for c in CONFIG['conditions']:
            verify_pre()
            run={'id':f'w-1_{e}_{c}','world':-1,'encoding':e,'condition':c,'seed':seed('train',-1)}
            path=folder/(run['id']+'.json')
            if path.exists():
                r=read_json(path)
                if any(r.get(k)!=v for k,v in run.items()) or r['freeze_digest']!=pre or r['provenance']!=read_json(ROOT/'runtime.json'):
                    raise RuntimeError('Invalid interrupted calibration resume')
            else:
                write_progress('calibration',len(results),6,0,300,0.)
                r=execute(run,pre,True,lambda step,steps,seconds:write_progress('calibration',len(results),6,step,steps,seconds))
                verify_pre(); atomic_json(path,r)
            results.append(r)
            write_progress('calibration',len(results),6,300,300,r['seconds'])
    atomic_json(ROOT/'results/smoke.json',results)
    assessment=runtime_estimate(results); atomic_json(ROOT/'runtime_assessment.json',assessment)
    print('Six operational smoke runs persisted; no scientific recovery computed.',flush=True)


def production():
    frozen=verify(); plan=read_json(ROOT/'plan.json')
    folder=ROOT/'results/runs';folder.mkdir(parents=True,exist_ok=True)
    expected={r['id']:r for r in plan}; done=set()
    for path in folder.glob('*.json'):
        r=read_json(path)
        if r.get('id') not in expected or path.stem!=r['id']: raise RuntimeError('Unplanned persisted record')
        validate_record(r,expected[r['id']],frozen); done.add(r['id'])
    print('Main execution active; scientific outcomes blinded until complete audit.',flush=True)
    for run in plan:
        if run['id'] in done: continue
        verify()
        write_progress('main',len(done),96,0,CONFIG['transformer']['steps'],0.)
        result=execute(run,frozen,progress=lambda step,steps,seconds:write_progress('main',len(done),96,step,steps,seconds))
        verify(); validate_record(result,run,frozen)
        atomic_json(folder/f"{run['id']}.json",result)
        done.add(run['id'])
        write_progress('main',len(done),96,result['steps'],result['steps'],result['seconds'])
    from analyze import main
    if main()!=0: raise RuntimeError('Whole-grid audit failed; remain blinded')
    write_progress('audited_complete',96,96,CONFIG['transformer']['steps'],CONFIG['transformer']['steps'],0.)


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['smoke','run']);args=p.parse_args()
    (ROOT/'results').mkdir(exist_ok=True)
    with (ROOT/'results/runner.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        # Validate the live runtime even if resume finds every record complete.
        verify_pre()
        if metadata()!=read_json(ROOT/'runtime.json'): raise RuntimeError('Fixed runtime changed on entry/resume')
        resources()
        (smoke_run if args.mode=='smoke' else production)()

if __name__=='__main__': main()
