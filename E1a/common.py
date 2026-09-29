"""E1 paths, canonical hashing, seeds and tokenisation."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONFIG = json.loads((ROOT / 'config.json').read_text())


def digest(data):
    return hashlib.sha256(data).hexdigest()


def file_digest(path):
    return digest(Path(path).read_bytes())


def derive_seed(*parts):
    text = '|'.join(map(str, (CONFIG['base_seed'], *parts)))
    return int(digest(text.encode())[:8], 16)


def tokens(lines):
    return [word for line in lines for word in line.split(' ')]


def json_write(path, obj):
    Path(path).write_text(json.dumps(obj, indent=2, sort_keys=True) + '\n')


def json_read(name):
    return json.loads((ROOT / name).read_text())
