"""Parent-operated local launcher. No services, cloud or dependency changes."""
import argparse
import fcntl
import os
import subprocess
import sys
from common import ROOT, read_json, sha
from freeze import atomic_json, inventory, precreate, verify_pre, create, verify


def acceptance():
    before={p:sha(ROOT/p) for p in inventory()}
    command=[sys.executable,'-m','unittest','discover','-s','tests','-v']
    result=subprocess.run(command,cwd=ROOT,text=True,capture_output=True)
    after={p:sha(ROOT/p) for p in inventory()}
    passed=result.returncode==0 and before==after
    record={'status':'passed' if passed else 'failed','exit_code':result.returncode if before==after else 1,
            'source_hashes':after,'command':command,'stdout':result.stdout,'stderr':result.stderr}
    atomic_json(ROOT/'acceptance.json',record)
    print(result.stdout+result.stderr,flush=True)
    if not passed: raise RuntimeError('CPU acceptance failed; no calibration/main launch')


def prepare():
    from integrity import verify_archives,verify_generation
    verify_archives();verify_generation()
    from runtime import metadata,resources,competing_compute
    if (ROOT/'PRECALIBRATION.json').exists():
        verify_pre();return
    if not (ROOT/'acceptance.json').exists(): acceptance()
    if not (ROOT/'runtime.json').exists():
        resources();runtime=metadata()
        if competing_compute(include_self=True): raise RuntimeError('Launcher must not own a CUDA context; compute must be idle')
        atomic_json(ROOT/'runtime.json',runtime)
    precreate()


def launch():
    prepare()
    if not (ROOT/'results/smoke.json').exists():
        subprocess.run([sys.executable,str(ROOT/'run.py'),'smoke'],cwd=ROOT,check=True)
    if not (ROOT/'runtime_assessment.json').exists():
        from freeze import runtime_estimate, operational_gates
        smoke=read_json(ROOT/'results/smoke.json');assessment=runtime_estimate(smoke)
        operational_gates(smoke,assessment)
        atomic_json(ROOT/'runtime_assessment.json',assessment)
    if not (ROOT/'FREEZE.json').exists(): create()
    verify()
    from runtime import metadata,resources,competing_compute
    if metadata()!=read_json(ROOT/'runtime.json'): raise RuntimeError('Runtime changed')
    if competing_compute(include_self=True): raise RuntimeError('Launcher/other CUDA context competes with child')
    if resources()['free_bytes']<read_json(ROOT/'runtime_assessment.json')['max_peak_reserved_bytes']: raise RuntimeError('VRAM gate failed')
    subprocess.run([sys.executable,str(ROOT/'run.py'),'run'],cwd=ROOT,check=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['test','prepare','auto']);a=p.parse_args()
    if os.path.abspath(sys.executable)!=str(ROOT.parent/'.venv/bin/python'): raise SystemExit('Use ../.venv/bin/python from E19b')
    (ROOT/'results').mkdir(exist_ok=True)
    with (ROOT/'results/launch.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        {'test':acceptance,'prepare':prepare,'auto':launch}[a.mode]()
