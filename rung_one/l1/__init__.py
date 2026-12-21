"""Rung one: the definitions of the nine rulings written as a program for L1.

Every result holds under the given segmentation of L1 (SPEC.md, section 5).
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BODIES = ROOT / "bodies"
ASSUMPTIONS = ROOT / "assumptions"
RESULTS = ROOT / "results"
