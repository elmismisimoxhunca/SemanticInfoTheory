"""Shared by the adapters of Part B (section 11 of SPEC.md).

An adapter reads the experiment's own files and produces L1 bodies in memory.
It reads the book as text and takes no answer from the experiment's stored
targets or generator metadata when building a body.  Stored targets are used
only afterwards, for comparison.  Nothing is written outside `rung_one/`.
"""
from __future__ import annotations

import importlib.util
import random
import sys

from l1 import ROOT
from l1.closure import FasterPath
from l1.engine_solver import SolverSession
from l1.language import Body, line
from l1.results import sha256_of
from l1.status import (DEFAULT, REFUTED, Analysis, Space, World, status_among)
from l1.engine_solver import YES

REPO = ROOT.parent
SEED = 20261221
SAMPLE = 200                     # items per world checked against engine S (section 6.5)
PATH = ("\"can be fitted\": a structure is shown and every record checked against it, "
        "or else engine S; \"cannot be fitted\": engine S")


def import_readonly(folder: str, module: str):
    """Import a Python module of an experiment without writing anything
    there: no bytecode is written, and none of its scripts is run."""
    sys.dont_write_bytecode = True
    path = REPO / folder
    saved = sys.modules.pop("common", None)     # each experiment has its own `common`
    sys.path.insert(0, str(path))
    try:
        spec = importlib.util.spec_from_file_location(f"experiment_{folder}_{module}", path / f"{module}.py")
        loaded = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(loaded)
    finally:
        sys.path.remove(str(path))
        sys.modules.pop("common", None)
        if saved is not None:
            sys.modules["common"] = saved
    return loaded


def book_counts(body: Body, relative_path: str) -> dict:
    """What section 11 asks of every world: the number of records, of element
    tokens, and whether the body is in conflict."""
    conflict = Analysis(body, DEFAULT, "shown").conflict
    return {
        "book": relative_path,
        "sha256": sha256_of(REPO / relative_path),
        "records": len(body.records),
        "element_tokens": len(body.element_tokens()),
        "in_conflict": conflict is not None,
    }


def statuses_in(body: Body, space_: Space, items) -> dict:
    """The status of each item in one body and one space, by the path PATH.
    Returns {"fits": bool, "statuses": {item text: status}}; when no
    structure of the space fits the body the statuses are left out and the
    assumption is reported as refuted."""
    world = World(body.records, space_, "shown")
    fit = world.value()
    out = {"space": space_.label(), "path": PATH}
    if fit == REFUTED:
        out["assumption_refuted"] = list(space_.names) if space_.names else None
        out["fits"] = False
        return out
    if fit != YES:
        out["fits"] = fit
        return out
    out["fits"] = True
    out["statuses"] = {item.text(): world.value(item) for item in items}
    return out


def faster_path_check(body: Body, space_: Space, pool, seed: int, whole: bool = True) -> dict:
    """Section 6.5: the faster path against engine S alone, on a sample of
    the items in `pool`.  Only for records in the class of the faster path.

    With `whole` engine S is asked both questions about every sampled item.
    Without it (used under a rule, on the large books) engine S is asked
    whether the item can fail only when the faster path calls it derivable,
    and whether it can hold only when the faster path calls it independent.
    The question left out, whether an item the faster path calls independent
    can fail, takes engine S about a minute an item on these books, which is
    its time limit; asking it would make the result depend on the clock.
    """
    records = body.records + space_.records
    fast = FasterPath(records)
    if not fast.applies:
        return {"applies": False,
                "why": "the records are not all of forms R1, R2, R5 (sameness) and single-conclusion rules"}
    pool = sorted(set(pool), key=lambda i: i.text())
    sample = random.Random(seed).sample(pool, min(SAMPLE, len(pool)))
    solver = SolverSession(records, reuse_structures=True, one_solver=False)
    solver.can_fit()
    out = {"applies": True, "seed": seed, "items_sampled": len(sample)}
    if whole:
        agree, differ, undecided = 0, [], 0
        for item in sample:
            by_solver = status_among(solver, item)
            by_path = fast.status(item)
            if by_solver.startswith("undecided"):
                undecided += 1
            elif by_solver == by_path:
                agree += 1
            else:
                differ.append({"item": item.text(), "faster_path": by_path, "engine_S": by_solver})
        out.update(engine_S_asked="both questions about every item", agree=agree, differ=differ,
                   engine_S_undecided=undecided)
        return out
    derivable = independent = confirmed_derivable = confirmed_can_hold = 0
    differ = []
    for item in sample:
        by_path = fast.status(item)
        if by_path == "derivable":
            derivable += 1
            answer = solver.can_fail(item)
            if answer == "no":
                confirmed_derivable += 1
            else:
                differ.append({"item": item.text(), "faster_path": by_path, "engine_S_can_fail": answer})
        else:
            independent += 1
            answer = solver.can_hold(item)
            if answer == YES:
                confirmed_can_hold += 1
            else:
                differ.append({"item": item.text(), "faster_path": by_path, "engine_S_can_hold": answer})
    out.update(
        engine_S_asked="whether a derivable item can fail; whether an independent item can hold",
        faster_path_derivable=derivable, engine_S_agrees_it_cannot_fail=confirmed_derivable,
        faster_path_independent=independent, engine_S_agrees_it_can_hold=confirmed_can_hold,
        not_asked_of_engine_S="whether an item the faster path calls independent can fail",
        differ=differ)
    return out


def tally(statuses: dict) -> dict:
    """How many items have each status (clause 1.3)."""
    out = {}
    for value in statuses.values():
        out[value] = out.get(value, 0) + 1
    return dict(sorted(out.items()))
