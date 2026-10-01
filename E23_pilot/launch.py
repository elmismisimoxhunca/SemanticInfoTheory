"""Launch a detached file-backed runner; use BB terminal to tail its console log."""
import os
import subprocess
import sys
import fcntl
from common import ROOT
from freeze import verify


def main():
    verify()
    out=ROOT/'results';out.mkdir(exist_ok=True)
    with (out/'launch.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        pid_file=out/'run.pid'
        if pid_file.exists():
            pid=int(pid_file.read_text())
            try:
                os.kill(pid,0)
            except ProcessLookupError: pass
            else: raise RuntimeError(f'Prior PID {pid} still exists; inspect before launching')
        # run.py also holds a lifetime lock; launch.lock closes the spawn race here.
        with (out/'console.log').open('ab',buffering=0) as log:
            p=subprocess.Popen([sys.executable,'-u',str(ROOT/'run.py'),'run'],cwd=ROOT,
                               stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
        pid_file.write_text(str(p.pid)+'\n')
        print(f'Started PID {p.pid}; console: {out/"console.log"}')


if __name__=='__main__': main()
