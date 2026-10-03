"""Immutable pilot inputs; freeze only after acceptance and separate-world smoke."""
import argparse
import hashlib
from common import ROOT,CONFIG,sha,canonical,read_json,write_json


def inventory():
    files=[]
    for pattern in ['*.py','SPEC.md','config.json','plan.json','vocab.json','input_audit.json','power_assessment.json',
                    'acceptance.json','runtime_assessment.json','reference_checks.json','tests/test*.py','books/*.txt','queries/*.json','oracle/*.json','results/smoke.json']:
        files += [str(p.relative_to(ROOT)) for p in ROOT.glob(pattern)]
    return sorted(set(files))


def fingerprint(files): return hashlib.sha256(canonical(files)).hexdigest()


def verify():
    data=read_json(ROOT/'FREEZE.json')
    if sorted(data['files'])!=inventory() or fingerprint(data['files'])!=data['digest']:
        raise RuntimeError('Freeze inventory/digest mismatch')
    for name,h in data['files'].items():
        if sha(ROOT/name)!=h: raise RuntimeError('Frozen input changed: '+name)
    return data['digest']


def create():
    if (ROOT/'FREEZE.json').exists(): raise RuntimeError('Freeze exists; refuse overwrite')
    acceptance=read_json(ROOT/'acceptance.json')
    smoke=read_json(ROOT/'results/smoke.json')
    if acceptance.get('status')!='passed' or acceptance.get('exit_code')!=0: raise RuntimeError('Acceptance not passed')
    if len(smoke)!=len(CONFIG['conditions']) or {r['condition'] for r in smoke}!=set(CONFIG['conditions']): raise RuntimeError('Smoke coverage')
    for r in smoke:
        if r['world']!=-1 or r['steps']!=300 or r['final_loss_ema']>.7*r['first20_loss']:
            raise RuntimeError('Smoke failed')
    required=['SPEC.md','config.json','plan.json','vocab.json','input_audit.json','power_assessment.json',
              'runtime_assessment.json','reference.py','build.py','learner.py','model.py','run.py','analyze.py','statistics_plan.py']
    if any(not (ROOT/p).is_file() for p in required): raise RuntimeError('Required input missing')
    for name,h in acceptance['source_hashes'].items():
        if sha(ROOT/name)!=h: raise RuntimeError('Code changed after acceptance: '+name)
    files={f:sha(ROOT/f) for f in inventory()}
    write_json(ROOT/'FREEZE.json',{'digest':fingerprint(files),'files':files})
    return verify()


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['write','verify']);args=p.parse_args()
    print(create() if args.mode=='write' else verify())
