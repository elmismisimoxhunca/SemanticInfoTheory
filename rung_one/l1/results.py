"""What every result file records (section 10 of SPEC.md).

Each file in `results/` is JSON with keys sorted.  It carries no clock time,
so that two runs give identical files (hard rule 6).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from . import ROOT
from .engine_solver import SEED as SOLVER_SEED, TIME_LIMIT_MS


def versions() -> dict:
    """The versions in `requirements.txt`, as installed."""
    out = {}
    for raw in (ROOT / "requirements.txt").read_text().splitlines():
        if "==" in raw:
            name, version = raw.strip().split("==")
            out[name] = version
    import networkx
    import z3
    installed = {"z3-solver": z3.get_version_string(), "networkx": networkx.__version__}
    for name, version in installed.items():
        if not out.get(name, "").startswith(version):
            raise RuntimeError(f"{name} {version} is installed, requirements.txt says {out.get(name)}")
    return out


def sha256_of(path) -> str:
    """The SHA-256 of a file (section 10)."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def header(what: str) -> dict:
    """The head of a result file."""
    return {
        "what": what,
        "segmentation": "Every result holds under the given segmentation of L1: tokens are separated "
                        "by spaces and a record ends with the token '.' (SPEC.md, section 5).",
        "versions": versions(),
        "solver": {"random_seed": SOLVER_SEED, "time_limit_seconds_per_call": TIME_LIMIT_MS // 1000},
    }


def write_json(path, content: dict) -> None:
    """Write a result file: JSON with its field names sorted and no clock time (section 10)."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(content, sort_keys=True, indent=1, ensure_ascii=False) + "\n",
                    encoding="utf-8")
