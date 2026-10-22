"""Two append-only seals: prospective calibration seal, then operational main seal."""
import argparse
import hashlib
import math
from common import ROOT, CONFIG, sha, canonical, read_json


def atomic_json(path, data):
    import json, os, tempfile
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists(): raise RuntimeError('Refusing overwrite: '+str(path))
    fd,name=tempfile.mkstemp(prefix='.'+path.name+'.',suffix='.tmp',dir=path.parent)
    with os.fdopen(fd,'w') as f:
        json.dump(data,f,sort_keys=True,separators=(',',':')); f.write('\n'); f.flush(); os.fsync(f.fileno())
    # Hard link is atomic and fails if a record already exists, unlike replace.
    os.link(name,path); os.unlink(name)
    directory=os.open(path.parent,os.O_DIRECTORY)
    try: os.fsync(directory)
    finally: os.close(directory)


def inventory():
    paths=[]
    for pattern in ['*.py','tests/*.py','SPEC.md','README.md','config.json','plan.json','vocab.json','input_audit.json',
                    'generation.json','archive_baseline.json','archive_parent_snapshot.json',
                    'power_assessment.json','books/*.txt','queries/*.json','oracle/*.json']:
        paths += [str(p.relative_to(ROOT)) for p in ROOT.glob(pattern)]
    return sorted(set(paths))


def fingerprint(files): return hashlib.sha256(canonical(files)).hexdigest()


def verify_pre():
    from integrity import verify_archives, verify_generation
    verify_archives();verify_generation()
    seal=read_json(ROOT/'PRECALIBRATION.json')
    if sorted(seal['files'])!=inventory() or fingerprint(seal['files'])!=seal['digest']: raise RuntimeError('Prospective inventory changed')
    for name,h in seal['files'].items():
        if sha(ROOT/name)!=h: raise RuntimeError('Prospectively frozen file changed: '+name)
    if sha(ROOT/'acceptance.json')!=seal['acceptance_sha256']: raise RuntimeError('Acceptance changed')
    if sha(ROOT/'runtime.json')!=seal['runtime_sha256']: raise RuntimeError('Runtime changed')
    return seal['digest']


def precreate():
    from integrity import verify_archives, verify_generation
    verify_archives();verify_generation()
    if (ROOT/'PRECALIBRATION.json').exists(): raise RuntimeError('Already sealed')
    required=['SPEC.md','statistics_plan.py','power.py','power_assessment.json','input_audit.json','plan.json',
              'vocab.json','acceptance.json','runtime.json','launch.py','analyze.py','generation.json','archive_baseline.json']
    if any(not (ROOT/p).is_file() for p in required): raise RuntimeError('Required prospective input missing')
    a=read_json(ROOT/'acceptance.json')
    if a['exit_code']!=0 or a['status']!='passed' or a['source_hashes']!={p:sha(ROOT/p) for p in inventory()}: raise RuntimeError('CPU acceptance stale or failed')
    files={p:sha(ROOT/p) for p in inventory()}
    atomic_json(ROOT/'PRECALIBRATION.json',{'files':files,'digest':fingerprint(files),
                'acceptance_sha256':sha(ROOT/'acceptance.json'),'runtime_sha256':sha(ROOT/'runtime.json')})
    return verify_pre()


def operational_gates(smoke, assessment):
    gates=CONFIG['operational_gates']; cfg=CONFIG['transformer']
    expected={(e,c) for e in CONFIG['encodings'] for c in CONFIG['conditions']}
    if len(smoke)!=6 or {(r['encoding'],r['condition']) for r in smoke}!=expected: raise RuntimeError('Six-run smoke coverage')
    runtime=read_json(ROOT/'runtime.json'); pre=verify_pre()
    for r in smoke:
        if r['world']!=-1 or r['steps']!=gates['smoke_steps'] or r['freeze_digest']!=pre or r['provenance']!=runtime: raise RuntimeError('Smoke identity/provenance mismatch')
        from common import seed
        if r['id']!=f"w-1_{r['encoding']}_{r['condition']}" or r['seed']!=seed('train',-1): raise RuntimeError('Smoke seed/id mismatch')
        if r['parameters']!=smoke[0]['parameters']: raise RuntimeError('Unmatched parameter count')
        if len(r['resource_samples'])!=gates['smoke_steps']//gates['resource_check_every'] or any(s['competing_compute'] for s in r['resource_samples']): raise RuntimeError('Calibration resource samples invalid')
        if r['finite'] is not True: raise RuntimeError('Nonfinite smoke')
        if [c['step'] for c in r['checkpoints']]!=[100,200,300]: raise RuntimeError('Smoke checkpoint mismatch')
        for k in ['first20_loss','final_loss_ema','seconds','evaluation_seconds','peak_reserved_bytes']:
            if not math.isfinite(r[k]) or r[k]<=0: raise RuntimeError('Invalid calibration metric')
        if r['final_loss_ema']>(1-gates['min_loss_drop'])*r['first20_loss']: raise RuntimeError('Smoke loss drop failed')
        if r['resources_before']['competing_compute'] or r['resources_after']['competing_compute']: raise RuntimeError('Competing calibration compute')
        if r['peak_reserved_bytes']>r['resources_before']['free_bytes']: raise RuntimeError('Smoke VRAM exceeds available')
    derived=runtime_estimate(smoke)
    if assessment!=derived or assessment['estimated_total_hours']>gates['max_main_hours']: raise RuntimeError('Runtime gate failed')
    return True


def runtime_estimate(smoke):
    # Conservative slowest encoding/arm, fixed checkpoints; includes all measured train overhead.
    train=max((r['seconds']-r['evaluation_seconds'])/r['steps'] for r in smoke)
    evaluate=max(r['evaluation_seconds']/len(r['checkpoints']) for r in smoke)
    cfg=CONFIG['transformer']
    return {'calibration_world':-1,'training_seconds_per_step':train,'evaluation_seconds_per_checkpoint':evaluate,
            'estimated_total_hours':96*(cfg['steps']*train+cfg['steps']//cfg['eval_every']*evaluate)/3600,
            'max_peak_reserved_bytes':max(r['peak_reserved_bytes'] for r in smoke),
            'method':'slowest of six smoke runs; estimate not guarantee; no recovery inspected'}


def create():
    pre=verify_pre()
    if (ROOT/'FREEZE.json').exists(): raise RuntimeError('Freeze exists')
    operational_gates(read_json(ROOT/'results/smoke.json'),read_json(ROOT/'runtime_assessment.json'))
    files={p:sha(ROOT/p) for p in ['PRECALIBRATION.json','acceptance.json','runtime.json','results/smoke.json','runtime_assessment.json']}
    atomic_json(ROOT/'FREEZE.json',{'files':files,'digest':fingerprint(files),'prospective_digest':pre})
    return verify()


def verify():
    pre=verify_pre(); seal=read_json(ROOT/'FREEZE.json')
    if seal['prospective_digest']!=pre or fingerprint(seal['files'])!=seal['digest']: raise RuntimeError('Main seal mismatch')
    for name,h in seal['files'].items():
        if sha(ROOT/name)!=h: raise RuntimeError('Main frozen file changed: '+name)
    operational_gates(read_json(ROOT/'results/smoke.json'),read_json(ROOT/'runtime_assessment.json'))
    return seal['digest']

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['prewrite','preverify','write','verify']); a=p.parse_args()
    print({'prewrite':precreate,'preverify':verify_pre,'write':create,'verify':verify}[a.mode]())
