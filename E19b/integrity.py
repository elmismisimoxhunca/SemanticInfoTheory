"""Read-only original-archive, RevB and generation guards. No archive mutation."""
import hashlib
import subprocess
import sys
from pathlib import PurePosixPath
from common import ROOT, canonical, read_json, sha

ARCHIVES={
 'E1/FREEZE.json':(45,'79409849a7d8598409ce252d6ed2bb134e53081e34d0f11b7129836dae5b5815'),
 'E1a/FREEZE_E1a.json':(32,'42bee38a2b57b3ccfef7c285244ef1b8faabe535e486d03a6c7d253cc9bb177c'),
 'E1a_long/FREEZE_E1a_long.json':(16,'329d790c3b8b0c4d8d4e73bec12b666bd45c7d70b788f8f6544d6f737707279f'),
 'E23_pilot/FREEZE.json':(139,'52ada316cad34458a597fa8da05ac5810a7e9b78be8572f9b115ebac32325e07'),
 'E19/FREEZE.json':(193,'deed67b9133b8a24bc8f8abd8ee879f473fd4ef13291a70b3c8b79e096c4f6a5')}
REVB={
 'REVB_PROTOCOL.md':'9180c10578a1c2f15f96e97ff93893e5e4889dad417531d50b8bc97c81fd04b2',
 'REVB_FREEZE.json':'ec2a97849acc0d93c71d2f8af9744808950e748d6056d5e71bef764d3ae63036',
 'REVB_EXECUTION_SUPPLEMENT_V3.json':'892d30792592de296e8d33c68b8652f62fa2e742896f54c9f1d054f0fd5cf74a'}
SHA_RECORDS=['REVB_FREEZE.sha256','REVB_EXECUTION_SUPPLEMENT_V3.sha256']


def original_bindings():
    repo=ROOT.parent; files={}; manifests={}
    for name,(count,expected_sha) in ARCHIVES.items():
        if sha(repo/name)!=expected_sha: raise RuntimeError('Original archive manifest changed: '+name)
        manifest=read_json(repo/name); bound=manifest['files']
        if len(bound)!=count or hashlib.sha256(canonical(bound)).hexdigest()!=manifest['digest']: raise RuntimeError('Invalid original manifest: '+name)
        directory=PurePosixPath(name).parent
        for relative,digest in bound.items():
            path=PurePosixPath(relative)
            if path.is_absolute() or '..' in path.parts: raise RuntimeError('Unsafe archive binding')
            full=str(directory/path)
            if full in files: raise RuntimeError('Duplicate archive binding')
            files[full]=digest
        manifests[name]=expected_sha
    if len(files)!=425: raise RuntimeError('Original archive coverage mismatch')
    return manifests,files


def verify_revb():
    records={}
    for filename in SHA_RECORDS:
        for line in (ROOT.parent/filename).read_text().splitlines():
            if not line.strip(): continue
            digest,name=line.split(maxsplit=1);name=name.lstrip('*')
            path=PurePosixPath(name)
            if path.is_absolute() or '..' in path.parts or sha(ROOT.parent/name)!=digest: raise RuntimeError('RevB recorded binding failed')
            records[name]=digest
    if any(records.get(name)!=digest or sha(ROOT.parent/name)!=digest for name,digest in REVB.items()):
        raise RuntimeError('RevB three frozen bindings mismatch')
    return {name:sha(ROOT.parent/name) for name in SHA_RECORDS}


def tracked_clean():
    directories=[str(PurePosixPath(p).parent) for p in ARCHIVES]
    for options in [[],['--cached']]:
        result=subprocess.run(['git','diff',*options,'--quiet','--',*directories],cwd=ROOT.parent)
        if result.returncode!=0: raise RuntimeError('Tracked archive diff; preserve originals')


def create_baseline():
    from freeze import atomic_json
    if any((ROOT/p).exists() for p in ['archive_baseline.json','PRECALIBRATION.json','FREEZE.json']): raise RuntimeError('Refusing baseline overwrite or post-seal mutation')
    manifests,files=original_bindings(); records=verify_revb();tracked_clean()
    for name,digest in files.items():
        if sha(ROOT.parent/name)!=digest: raise RuntimeError('Original archive input changed: '+name)
    atomic_json(ROOT/'archive_baseline.json',{'schema':1,'bound_file_count':425,'manifests':manifests,'files':files,
        'revb':REVB,'sha_records':records,'source':'Original five archived FREEZE files; manifest hashes independently recorded by parent before E19b execution'})
    verify_archives()


def verify_archives():
    baseline=read_json(ROOT/'archive_baseline.json');manifests,files=original_bindings()
    if baseline['schema']!=1 or baseline['bound_file_count']!=425 or baseline['manifests']!=manifests or baseline['files']!=files or baseline['revb']!=REVB:
        raise RuntimeError('Archive baseline does not match original425 bindings')
    if baseline['sha_records']!=verify_revb(): raise RuntimeError('RevB sha256 records changed')
    for name,digest in files.items():
        if sha(ROOT.parent/name)!=digest: raise RuntimeError('Original archive input changed: '+name)
    tracked_clean()
    return True


def verify_generation():
    data=read_json(ROOT/'generation.json')
    if data['generator_entrypoint']!='build.py' or data['scientific_arguments']!={}: raise RuntimeError('Unexpected scientific generation arguments')
    if data['config_sha256']!=sha(ROOT/'config.json') or data['python']!=sys.version or data['python_binary_sha256']!=sha(sys.executable): raise RuntimeError('Generation config/Python drift')
    for name,digest in {**data['generator_sources'],**data['inputs']}.items():
        if sha(ROOT/name)!=digest: raise RuntimeError('Generation binding changed: '+name)
    import importlib
    for name,record in data['dependencies'].items():
        module=importlib.import_module(name);origin=getattr(module,'__file__','built-in')
        if origin!=record['origin'] or (sha(origin) if origin!='built-in' else None)!=record['sha256']: raise RuntimeError('Generation dependency changed: '+name)
    return True

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('mode',choices=['baseline','verify'])
    args=parser.parse_args()
    if args.mode=='baseline':create_baseline()
    else:verify_archives();verify_generation()
    print('Original425 archive files, manifest bindings and RevB recorded hashes verified.')
