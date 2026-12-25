# Rung one

> **Note added 25 December 2026 by an assistant, at the author's request, when this folder was merged into `main`.** Three things here are known to be wrong or unsettled, and have not been corrected:
>
> 1. A relation is tied to its word, not to the element the word stands for (corollary 2 in `../meaning_theory/RULINGS.md` says the opposite). No book of the experiments turns on it.
> 2. A name in a possibility is read as if it could be a kind, so `not Fido bit Tom .` does not exclude `may Fido bit Tom` (discrepancy D1).
> 3. The load figures, the 7 for the four worked examples of E19 included, rest on a way of counting that the author has not decided.
>
> The statuses reported for the books of E1, E19, E19b and the pilot do not depend on these. The folder speaks of nine rulings; rulings 10 and 11 were adopted after it was written.

Rung one is a program that computes what the nine rulings define, for the simplest case: a small controlled language, L1, whose units are given by construction.

Every result here holds under that given segmentation. In L1, tokens are separated by spaces and a record ends with the token `.`.

The full brief is `SPEC.md`. The findings are in `REPORT.md`. Start there.

## What is in this folder

| Path | What it is |
|---|---|
| `SPEC.md` | The instructions. Not changed. |
| `REPORT.md` | What was done and what came out. |
| `DISCREPANCIES.md` | Where the program and an expected answer differ. |
| `QUESTIONS_FOR_OWNER.md` | Points the clauses and conventions do not decide. |
| `LEAN_NOTES.md` | General claims the program relies on without proof. |
| `l1/` | The program. |
| `bodies/` | The L1 bodies of section 9, one file each. |
| `assumptions/` | The named assumptions, one file each, each with a one-line statement. |
| `part_a.py` | The cases of section 9, each with its expected answer. |
| `properties.py` | The seven properties of section 9.8 on 300 random bodies. |
| `tests/` | The tests: one file for each ruling, plus the properties and the engines. |
| `worlds/` | Part B: one adapter for each experiment. |
| `run_part_a.py` | Runs Part A and writes `results/part_a.json`. |
| `run_worlds.py` | Runs Part B and writes one result file for each experiment. |
| `results/` | The result files, in JSON. |

## The program, module by module

| Module | What it does | Clauses |
|---|---|---|
| `l1/language.py` | Tokens, records, items, spans, and the reader for body files. | 7.1, 9.1 to 9.3 |
| `l1/structures.py` | A structure, and what holds in it. | 1.1, 1.2 |
| `l1/engine_solver.py` | Engine S: asks the solver z3 whether a body can be fitted. | 1.3 |
| `l1/engine_exhaustive.py` | Engine E: lists every small structure and reads the answer off. | 1.3 |
| `l1/closure.py` | The faster path: builds one structure by applying the rules until nothing new follows, and checks every record against it. | 1.2, 1.7 |
| `l1/status.py` | Statuses, spaces, named assumptions, working conventions. | 1.3, 1.5, 1.9 |
| `l1/conflict.py` | Conflict and largest agreeing sets. | 1.9, 9.5 |
| `l1/possibility.py` | May-items. | 1.6, 1.10, 1.11, 7.3 |
| `l1/span.py` | What a span says. | 2.1 to 2.4 |
| `l1/load.py` | Load as written, saying the same, load in its world. | 3.1 to 3.6 |
| `l1/threshold.py` | The threshold. | 8.1 |
| `l1/symmetry.py` | Symmetries, recoding, counterparts, anchors, grades. | 4.2, 5.2, 6.1 to 6.3 |
| `l1/bodies.py` | Join, apart, reordering. | 9.2 to 9.4 |
| `l1/results.py` | What every result file records. | |

## How to install

You need Python 3.10 or later. No GPU is used. The work was done with Python 3.13.5.

From the repository root:

```
python3 -m venv rung_one/.venv
rung_one/.venv/bin/python -m pip install -r rung_one/requirements.txt
```

On a system whose Python has no `venv` module with `pip`, `uv venv --seed rung_one/.venv` does the same.

`requirements.txt` lists exactly three packages: `z3-solver`, `networkx` and `pytest`. No other package was added.

## How to run

All commands are run from inside `rung_one/`.

**The tests of Part A.**

```
.venv/bin/python -m pytest
```

It takes about two minutes. Four tests are marked as expected failures. Each one is a case where the program's answer differs from the expected answer, kept as it is and written up in `DISCREPANCIES.md`.

**The result file of Part A.**

```
.venv/bin/python run_part_a.py
```

It takes about three minutes and writes `results/part_a.json`.

**Part B, the existing worlds.**

```
.venv/bin/python run_worlds.py
```

It writes `results/e19.json`, `results/e19b.json`, `results/pilot.json` and `results/e1.json`. To run one experiment only, name it: `.venv/bin/python run_worlds.py pilot`.

The experiment folders are only read. Nothing is written outside `rung_one/`.

## How to ask the program something

```python
from l1 import BODIES
from l1.language import read_body
from l1.status import status, space, distinct_names

body = read_body(BODIES / "luna.txt")
print(status(body, "Luna barks").text())                 # independent
print(status(body, "may Luna barks").text())             # derivable
print(status(body, "there are at least 2 dog",
             space(distinct_names(body))).text())        # derivable
```

`status` gives one of `derivable`, `excluded`, `independent`, `not_content`, or `undecided (reason)`. It also says whether the body is in conflict and whether a named assumption is refuted.

## How a body file is written

One record on each line. A line beginning with `#relations` declares the relation words and how many participants each takes. Any other line beginning with `#` is ignored.

```
#relations barks/1 bit/2
Rex belongs to dog .
Rex barks .
Rex bit Bill .
not Fido bit Tom .
every dog barks .
Rex is not the same as Fido .
there are at least 2 dog .
if ?x bit ?y then ?y is not the same as ?x .
```

## How a result file is read

Each file in `results/` is JSON with its field names sorted. It carries no clock time, so two runs give identical files.

The head of each file records the versions of the three packages, the solver's seed and its time limit, and the statement on segmentation.

In `part_a.json` each case carries everything section 10 of the instructions asks for: the body and the SHA-256 of its file, the space, the item or span, the answer, the engine, whether engine E cross-checked it, the working conventions it depends on, and the seed where one was used.

In the Part B files, results are grouped by book. What every result of a group shares is written once at the head of the group: the book and its SHA-256, the space, and the path that produced the statuses. Each result then gives its item and its status.

## The two engines, and a third path

Engine S asks z3. Engine E lists small structures. On every small body both are run and must agree; a disagreement stops the program.

For the large books of Part B, z3 answers quickly when a body *cannot* be fitted, and often not at all within its time limit when it *can*. So there the answer "can be fitted" is given by showing a structure and checking every record against it, and the answer "cannot be fitted" is always z3's. `REPORT.md` says exactly which results came from which path.
