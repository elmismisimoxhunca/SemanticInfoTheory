"""Conflict and largest agreeing sets (clause 1.9; section 6.4 of SPEC.md).

Records conflict when no structure of the default space fits them all.  No
record is discarded and none is preferred.  A largest agreeing set is a set
of the body's records that some structure fits and to which no further record
of the body can be added without losing that.  By clause 9.5 these sets are
the worlds within the body.
"""
from __future__ import annotations

from dataclasses import dataclass

import z3

from .engine_solver import NO, YES, SubsetFitter
from .language import line

MOST_RECORDS_TAKING_PART = 20     # section 6.4
TOO_LARGE = "undecided (conflict too large)"


@dataclass(frozen=True)
class Conflict:
    """The conflict itself, which is content (clause 1.9)."""
    largest_agreeing_sets: tuple      # each a tuple of records, in body order
    left_out: tuple                   # for each set, the records it leaves out
    taking_part: tuple                # records left out of at least one set
    smallest_conflicting_sets: tuple  # sets of records no structure fits, none of
                                      # which can lose a record and stay so

    def as_json(self) -> dict:
        """The conflict as a result file records it (clause 1.9: the conflict itself is content)."""
        return {
            "largest_agreeing_sets": [
                {"records": [line(r) for r in kept], "leaves_out": [line(r) for r in out]}
                for kept, out in zip(self.largest_agreeing_sets, self.left_out)
            ],
            "records_taking_part": [line(r) for r in self.taking_part],
            "smallest_conflicting_sets": [[line(r) for r in s] for s in self.smallest_conflicting_sets],
        }


class Undecided(Exception):
    """The search could not be completed; the message is the reason."""


def find_conflict(records):
    """None if some structure of the default space fits all the records.
    Otherwise the Conflict.  Raises Undecided when more than 20 records take
    part, or when the solver gives no answer.

    The search goes over sets of records, keeping what it has already found:
    no set containing a conflicting set already found is tried again, and no
    set inside an agreeing set already found is tried again.  Every set is
    treated alike.
    """
    records = tuple(records)
    n = len(records)
    fitter = SubsetFitter(records)

    def fits(indices) -> bool:
        answer = fitter.fits(indices)
        if answer == YES:
            return True
        if answer == NO:
            return False
        raise Undecided(answer)

    if fits(range(n)):
        return None

    # `chart` remembers which sets of records are still worth trying.
    chart = z3.Solver()
    use = [z3.Bool(f"use {i}") for i in range(n)]
    agreeing, conflicting = [], []
    while chart.check() == z3.sat:
        model = chart.model()
        seed = {i for i in range(n) if z3.is_true(model.eval(use[i], model_completion=True))}
        if fits(seed):
            # Grow the set until no further record can be added.
            for i in range(n):
                if i not in seed and fits(seed | {i}):
                    seed.add(i)
            agreeing.append(frozenset(seed))
            chart.add(z3.Or([use[i] for i in range(n) if i not in seed]))
        else:
            # Shrink the set until every record in it is needed for the conflict.
            for i in sorted(seed):
                if not fits(seed - {i}):
                    seed.discard(i)
            conflicting.append(frozenset(seed))
            chart.add(z3.Or([z3.Not(use[i]) for i in seed]))
            taking_part = set().union(*conflicting)
            if len(taking_part) > MOST_RECORDS_TAKING_PART:
                raise Undecided(TOO_LARGE)

    agreeing.sort(key=lambda s: sorted(set(range(n)) - s))
    conflicting.sort(key=sorted)
    taking_part = sorted(set().union(*conflicting))
    return Conflict(
        largest_agreeing_sets=tuple(tuple(records[i] for i in sorted(s)) for s in agreeing),
        left_out=tuple(tuple(records[i] for i in range(n) if i not in s) for s in agreeing),
        taking_part=tuple(records[i] for i in taking_part),
        smallest_conflicting_sets=tuple(tuple(records[i] for i in sorted(s)) for s in conflicting),
    )
