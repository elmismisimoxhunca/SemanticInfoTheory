"""Makes the package `l1` importable when pytest runs from `rung_one/`."""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
