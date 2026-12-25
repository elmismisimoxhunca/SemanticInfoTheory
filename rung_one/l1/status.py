"""Statuses, spaces and named assumptions (clauses 1.3, 1.5, 1.9; section 6).

Relative to a body and a space, an item is
  derivable    if it holds in every structure of the space that fits the body,
  excluded     if it fails in every one,
  independent  if it holds in some and fails in others.

The default space is the set of all structures: it admits no law the records
do not state.  A named assumption is a named set of records; the space under
it is the set of structures in which those records hold as well.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from . import ASSUMPTIONS
from .conflict import Conflict, Undecided, find_conflict
from .engine_exhaustive import ExhaustiveSession
from .engine_exhaustive import TOO_FEW_MEMBERS, TOO_LARGE as E_TOO_LARGE
from .engine_solver import NO, YES, SolverSession
from .language import (AllDifferent, Atom, Body, May, SomeStand, line, make_body,
                       parse_record, parse_relations)

DERIVABLE = "derivable"
EXCLUDED = "excluded"
INDEPENDENT = "independent"
NOT_CONTENT = "not_content"
UNDECIDED = "undecided"
REFUTED = "assumption refuted"      # used inside one world; see Result


class EngineDisagreement(AssertionError):
    """Engines S and E gave different answers.  A bug in one of them."""


# ----------------------------------------------------------------------------
# Working conventions (section 7.1), each behind a named switch
# ----------------------------------------------------------------------------

@dataclass(frozen=True)
class Conventions:
    """The assistant's provisional working conventions W1 to W10.

    Each switch is True when the convention is applied as SPEC.md writes it.
    Turning one off gives the nearest reading without it, so that the results
    that depend on it can be listed.
    """
    w1_witness_may_be_derived: bool = True      # off: only stated occurrences are witnesses
    w2_kinds_may_be_derived: bool = True        # off: only stated belongings give kinds
    w3_place_may_be_left_out: bool = True       # off: "*" is refused in may-items
    w4_place_may_keep_its_element: bool = True  # off: a place never matches by sameness
    w5_count_only_what_could_differ: bool = True    # off: every part of a span is counted
    w5_relation_word_counts_once: bool = True   # off: a relation word also counts as an element token
    w7_relation_words_exchanged: bool = True    # off: symmetries keep every relation word in place
    w8_kind_through_members: bool = True        # off: clause 4 of section 7.3 is not used
    w9_no_closed_occurrences: bool = True       # off: what a span says also lists closed occurrences
    w10_rules_only: bool = True                 # off: every record of the body is used, not only its rules

    def names_off(self) -> tuple:
        """The switches that are off (section 7.1)."""
        return tuple(k for k, v in sorted(self.__dict__.items()) if not v)


CONVENTIONS = Conventions()


# ----------------------------------------------------------------------------
# Named assumptions and spaces (sections 6.2 and 6.3)
# ----------------------------------------------------------------------------

@dataclass(frozen=True)
class Assumption:
    """A named set of records, with a one-line statement in plain words."""
    name: str
    statement: str
    records: tuple
    relations: tuple = ()


@dataclass(frozen=True)
class Space:
    """A space: the default one, or the one under some named assumptions."""
    assumptions: tuple = ()

    @property
    def names(self) -> tuple:
        """The names of the assumptions of the space (section 6.3)."""
        return tuple(a.name for a in self.assumptions)

    @property
    def records(self) -> tuple:
        """The records of the assumptions of the space (clause 1.5)."""
        out = []
        for a in self.assumptions:
            out.extend(a.records)
        return tuple(out)

    def label(self):
        """How a result records its space (section 6.3)."""
        return "default" if not self.assumptions else list(self.names)

    def with_(self, *more) -> "Space":
        """The space narrowed by further assumptions (clause 1.5)."""
        return Space(self.assumptions + tuple(more))


DEFAULT = Space()


def space(*assumptions) -> Space:
    """The space under the given named assumptions (clause 1.5)."""
    return Space(tuple(assumptions))


def one_of(subject: str, candidates) -> str:
    """The text "S is the same as C1 or S is the same as C2 or ..."."""
    return " or ".join(f"{subject} is the same as {c}" for c in candidates)


def load_assumption(name: str, as_name: str = "", **parameters) -> Assumption:
    """Read a named assumption from `rung_one/assumptions/<name>.txt`.

    The file gives the statement in plain words on a `#statement` line and
    the records in L1.  Words in braces, such as `{rc}`, are filled in from
    `parameters`, so that one file serves every world it is written for.
    A line `#all_different t1 t2 ...` stands for the records `X is not the
    same as Y` over every two of the listed tokens.  When `subject` and
    `candidates` are given, `{alternatives}` is the text of `one_of`.
    """
    path = Path(ASSUMPTIONS) / f"{name}.txt"
    text = path.read_text(encoding="utf-8")
    values = {k: (" ".join(v) if isinstance(v, (list, tuple)) else str(v)) for k, v in parameters.items()}
    if "subject" in parameters and "candidates" in parameters:
        values["alternatives"] = one_of(parameters["subject"], parameters["candidates"])
    for key, value in values.items():
        text = text.replace("{" + key + "}", value)
    if "{" in text:
        missing = text[text.index("{"):].split("}")[0] + "}"
        raise ValueError(f"assumption {name}: nothing given for {missing}")
    statement, relations, records = "", {}, []
    for raw in text.splitlines():
        stripped = raw.strip()
        if not stripped:
            continue
        head = stripped.split()[0]
        if head == "#statement":
            statement = stripped[len("#statement"):].strip()
        elif head == "#relations":
            relations.update(parse_relations(stripped))
        elif head == "#all_different":
            records.append(AllDifferent(tuple(stripped.split()[1:])))
        elif stripped.startswith("#"):
            continue
        else:
            records.append(parse_record(stripped, relations))
    if not statement:
        raise ValueError(f"assumption {name}: no #statement line")
    return Assumption(as_name or name, statement, tuple(records), tuple(sorted(relations.items())))


def distinct_names(body: Body, tokens=None) -> Assumption:
    """The named assumption `distinct_names`, generated per body (6.3):
    different element tokens are different elements."""
    tokens = tuple(sorted(tokens if tokens is not None else body.member_tokens()))
    return load_assumption("distinct_names", tokens=tokens)


# ----------------------------------------------------------------------------
# Results (sections 7.2 and 10)
# ----------------------------------------------------------------------------

@dataclass(frozen=True)
class Result:
    """A status, with what section 10 asks every result to record."""
    value: str                       # derivable | excluded | independent | not_content | undecided
    reason: str = ""                 # for undecided
    space: object = "default"
    conflict: bool = False
    assumption_refuted: tuple = ()   # names of the assumptions, when refuted
    engine: str = "S"
    cross_checked: bool = False
    in_each_world: tuple = ()        # under conflict: the status in each largest agreeing set

    def text(self) -> str:
        """The status as section 7.2 writes it (clause 1.3)."""
        return self.value if self.value != UNDECIDED else f"undecided ({self.reason})"

    def as_json(self) -> dict:
        """What a result file records of this result (section 10; clause 1.3)."""
        out = {"status": self.text(), "space": self.space, "engine": self.engine,
               "cross_checked": self.cross_checked}
        if self.conflict:
            out["conflict"] = True
            out["status_in_each_largest_agreeing_set"] = list(self.in_each_world)
        if self.assumption_refuted:
            out["assumption_refuted"] = list(self.assumption_refuted)
        return out


def is_undecided(value: str) -> bool:
    """Whether a value is `undecided (reason)` (section 7.2)."""
    return value.startswith(UNDECIDED)


def status_among(session, statement) -> str:
    """Clause 1.3, for the structures that fit the session's records.

    The caller has already checked that some structure fits them.
    """
    can_fail = session.can_fail(statement)
    if can_fail == NO:
        return DERIVABLE
    can_hold = session.can_hold(statement)
    if can_hold == NO:
        return EXCLUDED
    if can_fail == YES and can_hold == YES:
        return INDEPENDENT
    return can_fail if can_fail != YES else can_hold      # the reason it is undecided


class World:
    """One agreeing set of records, read in a space, with both engines.

    Without conflict the world is the whole body.  Under conflict there is
    one world for each largest agreeing set (clause 9.5).
    """

    def __init__(self, records, space_: Space = DEFAULT, engine: str = "both"):
        self.records = tuple(records)
        self.space = space_
        self.engine = engine
        self._all = self.records + space_.records
        self._s = None
        self._e = None
        self._values = {}
        self.unchecked = 0          # answers engine E could not check

    @property
    def s(self) -> SolverSession:
        """Engine S for this world's records in its space (section 6.5; clause 1.3)."""
        if self._s is None:
            self._s = SolverSession(self._all)
        return self._s

    @property
    def shown(self):
        """Engine S with a structure shown where one is needed (closure.py)."""
        if "_shown" not in self.__dict__:
            from .closure import ExhibitThenSolve
            self._shown = ExhibitThenSolve(self._all)
        return self._shown

    @property
    def e(self) -> ExhaustiveSession:
        """Engine E for this world's records in its space (section 6.5; clause 1.3)."""
        if self._e is None:
            self._e = ExhaustiveSession(self._all)
        return self._e

    def _one_engine(self, session, statement) -> str:
        fit = session.can_fit()
        if fit == NO:
            return REFUTED
        if fit != YES:
            return fit
        if statement is None:
            return YES
        return status_among(session, statement)

    def value(self, statement=None, check: bool = True) -> str:
        """The status of a statement in this world: derivable, excluded or
        independent; REFUTED if no structure of the space fits the records;
        or `undecided (reason)`.  With statement None: YES if some structure
        of the space fits, else REFUTED.

        With `check=False` engine E is not asked, and the answer counts as
        one it could not check."""
        if statement in self._values:
            return self._values[statement]
        if self.engine == "E":
            answer = self._one_engine(self.e, statement)
        elif self.engine == "shown":
            answer = self._one_engine(self.shown, statement)
        else:
            answer = self._one_engine(self.s, statement)
            if self.engine == "both" and not check:
                self.unchecked += 1
            elif self.engine == "both":
                other = self._one_engine(self.e, statement)
                if other in (E_TOO_LARGE, TOO_FEW_MEMBERS):
                    self.unchecked += 1
                elif not is_undecided(answer) and other != answer:
                    raise EngineDisagreement(
                        f"statement {statement.text() if statement else '(fit)'}: "
                        f"engine S says {answer}, engine E says {other}; records: "
                        + " ".join(line(r) if not isinstance(r, AllDifferent) else r.text()
                                   for r in self._all))
        self._values[statement] = answer
        return answer

    def derivable_among(self, candidates, check=lambda statement: True) -> list:
        """Those of the closed patterns that are derivable in this world.

        A candidate that fails in a structure already found to fit cannot be
        derivable, so it is set aside without a further question."""
        if self.value() != YES:
            return []
        out = []
        for c in candidates:
            if self.engine in ("S", "both") and self.s.holds_in_a_found_structure(c) is False:
                continue
            if self.value(c, check(c)) == DERIVABLE:
                out.append(c)
        return out

    def uses_only_tokens_at_hand(self, statement) -> bool:
        """Whether every token of the statement that must stand for a member
        already does so in the world's records."""
        from .language import all_member_tokens, member_tokens
        if "_tokens_at_hand" not in self.__dict__:
            self._tokens_at_hand = frozenset(all_member_tokens(self._all))
        return member_tokens(statement) <= self._tokens_at_hand


class Analysis:
    """A body read in a space (sections 6.2 to 6.4).

    Conflict is always computed in the default space.  Within each largest
    agreeing set, statuses are computed in the space asked for.
    """

    def __init__(self, body: Body, space_: Space = DEFAULT, engine: str = "both",
                 conventions: Conventions = CONVENTIONS):
        if engine not in ("S", "E", "both", "shown"):
            raise ValueError("engine is 'S', 'E', 'both' or 'shown'")
        self.body = body
        self.space = space_
        self.engine = engine
        self.conventions = conventions
        self._conflict = "not yet"
        self._undecided = ""
        self._worlds = None

    # -- conflict (clause 1.9) -------------------------------------------------

    @property
    def conflict(self):
        """The Conflict of the body in the default space, or None."""
        if self._conflict == "not yet":
            try:
                if self.engine == "shown" and self._a_structure_is_shown():
                    self._conflict = None
                else:
                    self._conflict = find_conflict(self.body.records)
            except Undecided as why:
                self._conflict = None
                self._undecided = str(why)
            if self._conflict is not None and self.engine == "both":
                self._check_conflict_with_engine_e(self._conflict)
        return self._conflict

    def _a_structure_is_shown(self) -> bool:
        """For large bodies: whether the least structure of the body's
        records fits them.  If so, the body is not in conflict."""
        from .closure import LeastStructure
        return LeastStructure(self.body.records).fits()

    def _check_conflict_with_engine_e(self, conflict: Conflict) -> None:
        """Engine E, where it applies, must agree on each agreeing set."""
        whole = ExhaustiveSession(self.body.records).can_fit()
        if whole == YES:
            raise EngineDisagreement("engine S finds a conflict, engine E finds a fitting structure")
        for kept, out in zip(conflict.largest_agreeing_sets, conflict.left_out):
            if ExhaustiveSession(kept).can_fit() == NO:
                raise EngineDisagreement("engine E finds no structure for an agreeing set")
            for r in out:
                if ExhaustiveSession(kept + (r,)).can_fit() == YES:
                    raise EngineDisagreement("engine E can add a record to a largest agreeing set")

    @property
    def worlds(self) -> list:
        """The worlds within the body: the body itself when its records agree,
        otherwise its largest agreeing sets (clause 9.5)."""
        if self._worlds is None:
            conflict = self.conflict
            if conflict is None:
                self._worlds = [World(self.body.records, self.space, self.engine)]
            else:
                self._worlds = [World(kept, self.space, self.engine)
                                for kept in conflict.largest_agreeing_sets]
        return self._worlds

    # -- statuses ----------------------------------------------------------------

    def fits_space(self) -> Result:
        """Whether some structure of the space fits the body (or each of its
        largest agreeing sets).  If none does and the space is not the
        default one, the assumption is refuted (section 6.2)."""
        return self._result(lambda world: world.value(), fit_only=True)

    def status(self, item) -> Result:
        """The status of an item (clauses 1.3 and 1.9; section 7.2)."""
        if isinstance(item, May):
            from .possibility import may_in_world
            return self._result(lambda world: may_in_world(world, item, self.conventions))
        return self._result(lambda world: world.value(item))

    def statement_status(self, statement) -> Result:
        """As `status`, for any statement the engines can read."""
        return self._result(lambda world: world.value(statement))

    def _result(self, in_world, fit_only: bool = False) -> Result:
        base = dict(space=self.space.label(),
                    engine={"E": "E", "shown": "S, with a structure shown where one is needed"}.get(self.engine, "S"))
        if self._conflict == "not yet":
            self.conflict
        if self._undecided:
            return Result(UNDECIDED, self._undecided[len("undecided ("):-1]
                          if self._undecided.startswith("undecided (") else self._undecided, **base)
        worlds = self.worlds
        before = sum(w.unchecked for w in worlds)
        values = [in_world(w) for w in worlds]
        checked = self.engine == "both" and sum(w.unchecked for w in worlds) == before
        base.update(conflict=self.conflict is not None, cross_checked=checked,
                    in_each_world=tuple(values) if self.conflict is not None else ())
        for v in values:
            if is_undecided(v):
                return Result(UNDECIDED, v[len("undecided ("):-1], **base)
        refuted = [v == REFUTED for v in values]
        if all(refuted):
            return Result(UNDECIDED, "assumption refuted: " + ", ".join(self.space.names),
                          assumption_refuted=self.space.names, **base)
        if any(refuted):
            return Result(UNDECIDED, "assumption refuted in some largest agreeing sets",
                          assumption_refuted=self.space.names, **base)
        if fit_only:
            return Result("fits", **base)
        if all(v == values[0] for v in values):
            return Result(values[0], **base)
        return Result(INDEPENDENT, **base)


def status(body: Body, item, space_: Space = DEFAULT, engine: str = "both") -> Result:
    """The status of one item in a body and a space."""
    if isinstance(item, str):
        item = body.item(item)
    return Analysis(body, space_, engine).status(item)
