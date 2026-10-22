"""Paths, canonical encoding and domain-separated deterministic seeds."""
import hashlib
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent
CONFIG = json.loads((ROOT/'config.json').read_text())

def seed(*parts):
    return int(hashlib.sha256('|'.join(map(str,(CONFIG['base_seed'],*parts))).encode()).hexdigest()[:8],16)

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def canonical(obj):
    return json.dumps(obj,sort_keys=True,separators=(',',':')).encode()

def write_json(path,obj):
    Path(path).parent.mkdir(parents=True,exist_ok=True)
    Path(path).write_text(json.dumps(obj,sort_keys=True,indent=2)+'\n')

def read_json(path):
    return json.loads(Path(path).read_text())
