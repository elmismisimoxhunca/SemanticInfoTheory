"""The threshold (ruling 8; section 7.6 of SPEC.md).

8.1  The threshold of a class of items, in a structure space, is the least
     load of text that settles every item of the class, making each derivable
     or excluded.  It is relative to the class and to the space.

It is computed relative to a pool: a given list of records from which the
text is drawn.  Load is load as written, by W5.  Which load is meant when
thresholds are compared, as written or in its world, is open (ruling 8).
"""
from __future__ import annotations

from dataclasses import dataclass

from .language import Body, line, make_body
from .load import load_as_written
from .status import (Analysis, CONVENTIONS, Conventions, DEFAULT, DERIVABLE, EXCLUDED, INDEPENDENT,
                     Space)

MOST_RECORDS_FOR_EXACT_SEARCH = 20      # section 7.6


@dataclass(frozen=True)
class Threshold:
    """The outcome of a threshold search."""
    settles: bool = False              # some subset of the pool settles the class
    subset: tuple = ()                 # one such subset, of least load found
    load: object = None                # its load as written (a Load)
    given_load: object = None          # the load as written of the records in hand
    given_records: int = 0
    exact: bool = False                # least load over every subset of the pool
    method: str = ""
    undecided: str = ""
    checks: int = 0                    # subsets tried
    why_not: str = ""                  # when no subset settles: what stays open

    def as_json(self) -> dict:
        """What a result file records of the threshold (section 10; clause 8.1)."""
        out = {
            "some_subset_of_the_pool_settles_the_class": self.settles,
            "method": self.method,
            "exact": self.exact,
            "subsets_tried": self.checks,
            "given": {"records": self.given_records,
                      "load_as_written": self.given_load.as_json() if self.given_load else None},
        }
        if self.undecided:
            out["status"] = f"undecided ({self.undecided})"
        if self.settles:
            out["subset"] = {"records": len(self.subset), "lines": [line(r) for r in self.subset],
                             "load_as_written": self.load.as_json()}
            out["load_is"] = "least over every subset of the pool" if self.exact else "an upper bound"
        elif self.why_not:
            out["why_not"] = self.why_not
        return out


class _Settling:
    """Asks whether given + a subset of the pool settles every item of a class."""

    def __init__(self, relations, given, pool, items, space_, conventions, engine="S"):
        self.engine = engine
        self.relations = dict(relations)
        self.given, self.pool, self.items = tuple(given), tuple(pool), list(items)
        self.space, self.conventions = space_, conventions
        self.checks = 0
        self.first = 0           # the item that last stayed open is asked first

    def __call__(self, indices):
        """(settled, reason, monotone).  `monotone` is True when the class is
        left open by an independent item while the records agree and the
        assumption stands: then every structure that shows the item open also
        fits any smaller subset, so no smaller subset settles the class."""
        self.checks += 1
        records = self.given + tuple(self.pool[i] for i in sorted(indices))
        analysis = Analysis(make_body("threshold", self.relations, records), self.space, self.engine,
                            self.conventions)
        fit = analysis.fits_space()
        if fit.value != "fits":
            return False, fit.text(), False
        order = list(range(len(self.items)))
        order = order[self.first:] + order[:self.first]
        for i in order:
            result = analysis.status(self.items[i])
            if result.value not in (DERIVABLE, EXCLUDED):
                self.first = i
                monotone = result.value == INDEPENDENT and not result.conflict
                return False, f"{self.items[i].text()} is {result.text()}", monotone
        return True, "", False


def threshold(pool, items, space_: Space = DEFAULT, given=(), relations=(),
              conventions: Conventions = CONVENTIONS, most_checks: int = 5000,
              engine: str = "S") -> Threshold:
    """`threshold(pool, class, space, given)` of section 7.6.

    Returns the least load as written of a subset of the pool under which,
    together with the records in `given`, every item of the class is
    derivable or excluded in the space, with one such subset.  The search is
    exact for pools of at most 20 records.  For larger pools the subset is
    found by adding records one at a time and removing any that prove
    unnecessary, and the result is an upper bound.

    `relations` are the relation words of the records, as in a body file.
    Load is counted in the body made of `given` and the whole pool.
    """
    pool, given, items = tuple(pool), tuple(given), list(items)
    whole = make_body("given and pool", dict(relations), given + pool)
    settles = _Settling(relations, given, pool, items, space_, conventions, engine)
    given_load = load_as_written(whole, given, conventions) if given else None
    base = dict(given_load=given_load, given_records=len(given))
    n = len(pool)

    def found(indices, exact, method):
        subset = tuple(pool[i] for i in sorted(indices))
        return Threshold(settles=True, subset=subset, load=load_as_written(whole, subset, conventions),
                         exact=exact, method=method, checks=settles.checks, **base)

    # The whole pool first.  If an item stays independent under the whole
    # pool (records agreeing, assumption standing), no subset settles it.
    ok, reason, monotone = settles(range(n))
    if not ok and monotone:
        return Threshold(method="the whole pool leaves an item independent, so every subset does",
                         exact=True, checks=settles.checks, why_not=reason, **base)

    if n <= MOST_RECORDS_FOR_EXACT_SEARCH:
        # Every subset, in order of load as written, then of size.
        masks = [0] * (1 << n)
        parts, part_index = [], {}
        for r in pool:
            load = load_as_written(whole, (r,), conventions)
            mask = 0
            for part in [("e", e) for e in load.elements] + [("r", x) for x in load.relations] + \
                    [("m", m) for m in load.marks]:
                mask |= 1 << part_index.setdefault(part, len(part_index))
            parts.append(mask)
        for s in range(1, 1 << n):
            low = (s & -s).bit_length() - 1
            masks[s] = masks[s & (s - 1)] | parts[low]
        order = sorted(range(1 << n), key=lambda s: (masks[s].bit_count(), s.bit_count(), s))
        open_under = []          # subsets found to leave an item independent
        full = (1 << n) - 1
        for s in order:
            if s == full:
                if ok:
                    return found(range(n), True, "every subset of the pool, in order of load")
                continue
            if any(s & ~bigger == 0 for bigger in open_under):
                continue
            if settles.checks >= most_checks:
                return Threshold(undecided="search too long", method="every subset of the pool",
                                 checks=settles.checks, **base)
            indices = [i for i in range(n) if (s >> i) & 1]
            good, why, mono = settles(indices)
            if good:
                return found(indices, True, "every subset of the pool, in order of load")
            if mono:
                open_under.append(s)
        return Threshold(method="every subset of the pool", exact=True, checks=settles.checks,
                         why_not=reason or "no subset settles every item", **base)

    # A large pool: add records one at a time, then remove the unnecessary.
    if not ok:
        return Threshold(method="the whole pool does not settle the class", checks=settles.checks,
                         why_not=reason, undecided="" if "undecided" not in reason else reason[11:-1],
                         **base)
    chosen = []
    for i in range(n):
        chosen.append(i)
        good, _, _ = settles(chosen)
        if good:
            break
    for i in list(chosen):
        trial = [j for j in chosen if j != i]
        good, _, _ = settles(trial)
        if good:
            chosen = trial
    return found(chosen, False, "records added one at a time in the order of the pool, "
                                "then each removed if the class stays settled")
