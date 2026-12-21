"""Engine S: statuses decided by the solver z3 (section 6.5).

The records and the statement are translated into formulas over one
unbounded sort of members, with the rules as universally quantified clauses.
The engine then asks whether the records with the statement denied can be
fitted, and whether the records with the statement asserted can be fitted.

Every solver call has a time limit of 60 seconds (section 4).  On expiry the
answer is `undecided (time limit)`.
"""
from __future__ import annotations

import z3

from .language import (AllDifferent, Atom, Number, Rule, SomeStand, STAR, Universal,
                       is_variable)

TIME_LIMIT_MS = 60_000      # section 4
SEED = 0                    # z3's random seed, fixed (hard rule 6)
YES, NO = "yes", "no"
TIME_LIMIT = "undecided (time limit)"


class Translator:
    """Turns records of L1 into z3 formulas over one sort of members."""

    def __init__(self):
        self.ctx = z3.Context()
        self.members = z3.DeclareSort("Member", self.ctx)
        self.bool = z3.BoolSort(self.ctx)
        self.belongs = z3.Function("belongs", self.members, self.members, self.bool)
        self._constants = {}
        self._relations = {}
        self._fresh = 0

    def constant(self, token: str):
        """The member an element token stands for (clause 9.3: one per token)."""
        if token not in self._constants:
            self._constants[token] = z3.Const("token " + token, self.members)
        return self._constants[token]

    def relation(self, word: str, participants: int):
        """The set of tuples of a relation word with its number of participants (section 6.1)."""
        key = (word, participants)
        if key not in self._relations:
            self._relations[key] = z3.Function(
                f"relation {word}/{participants}", *([self.members] * participants), self.bool)
        return self._relations[key]

    def _variables(self, count: int):
        out = []
        for _ in range(count):
            self._fresh += 1
            out.append(z3.Const(f"x{self._fresh}", self.members))
        return out

    def _atom(self, atom: Atom, binding: dict):
        args = [binding[a] if is_variable(a) else self.constant(a) for a in atom.args]
        if atom.kind == "belongs":
            f = self.belongs(args[0], args[1])
        elif atom.kind == "same":
            f = args[0] == args[1]
        else:
            f = self.relation(atom.relation, len(args))(*args)
        return f if atom.positive else z3.Not(f)

    def _at_least(self, n: int, kind):
        """At least n distinct members belong to the kind."""
        if n == 0:
            return z3.BoolVal(True, self.ctx)
        xs = self._variables(n)
        parts = [self.belongs(x, kind) for x in xs]
        if n > 1:
            parts.append(z3.Distinct(*xs))
        return z3.Exists(xs, z3.And(*parts) if len(parts) > 1 else parts[0])

    def _at_most(self, n: int, kind):
        """At most n distinct members belong to the kind.

        Written as: there are n members (not necessarily different) such that
        every member belonging to the kind is one of them.  This says the
        same as "no n + 1 different members all belong", and it needs one
        quantified variable instead of n + 1, which the solver handles far
        better.
        """
        (x,) = self._variables(1)
        if n == 0:
            return z3.ForAll([x], z3.Not(self.belongs(x, kind)))
        cs = self._variables(n)
        one_of_them = z3.Or(*[x == c for c in cs]) if n > 1 else x == cs[0]
        belongs = self.belongs(x, kind)
        return z3.Exists(cs, z3.ForAll([x], z3.Implies(belongs, one_of_them), patterns=[belongs]))

    def denial(self, record):
        """The formula that the record fails.

        For a number record the failing is written out as the opposite
        number record ("not at least n" is "at most n - 1"; "not at most n"
        is "at least n + 1"), so that no quantifier ends up inside a denial
        in a shape the solver cannot decide.
        """
        if isinstance(record, Number):
            kind = self.constant(record.kind)
            if record.bound == "least":
                if record.n == 0:
                    return z3.BoolVal(False, self.ctx)
                return self._at_most(record.n - 1, kind)
            return self._at_least(record.n + 1, kind)
        return z3.Not(self.formula(record))

    def formula(self, record):
        """The reading of section 6.1 as a formula."""
        ctx = self.ctx
        if isinstance(record, Atom):
            return self._atom(record, {})

        if isinstance(record, Universal):
            (x,) = self._variables(1)
            others = [self.constant(o) for o in record.others]
            if record.relation == "":
                inside = self.belongs(x, others[0])
            else:
                inside = self.relation(record.relation, 1 + len(others))(x, *others)
            if record.quantifier == "no":
                inside = z3.Not(inside)
            belongs = self.belongs(x, self.constant(record.kind))
            return z3.ForAll([x], z3.Implies(belongs, inside), patterns=[belongs])

        if isinstance(record, Number):
            kind = self.constant(record.kind)
            if record.bound == "least":
                return self._at_least(record.n, kind)
            return self._at_most(record.n, kind)

        if isinstance(record, Rule):
            names = record.variables()
            xs = self._variables(len(names))
            binding = dict(zip(names, xs))
            conditions = [self._atom(c, binding) for c in record.conditions]
            left = z3.And(*conditions) if len(conditions) > 1 else conditions[0]
            if record.conclusions:
                conclusions = [self._atom(c, binding) for c in record.conclusions]
                right = z3.Or(*conclusions) if len(conclusions) > 1 else conclusions[0]
                body = z3.Implies(left, right)
            else:
                body = z3.Not(left)
            if not xs:
                return body
            # Tell the solver to use the rule whenever all its conditions are
            # met by things it already has ("forward"), as a reader applying
            # the rule would.  This only guides the search; the solver still
            # decides the question in full.
            triggers, covered = [], set()
            for c in record.conditions:
                variables = {a for a in c.args if is_variable(a)}
                if c.kind != "same" and variables:
                    triggers.append(self._atom(Atom(c.kind, c.relation, c.args, True), binding))
                    covered |= variables
            if covered == set(names):
                pattern = z3.MultiPattern(*triggers) if len(triggers) > 1 else triggers[0]
                return z3.ForAll(xs, body, patterns=[pattern])
            return z3.ForAll(xs, body)

        if isinstance(record, AllDifferent):
            if len(record.tokens) < 2:
                return z3.BoolVal(True, ctx)
            return z3.Distinct(*[self.constant(t) for t in record.tokens])

        if isinstance(record, SomeStand):
            xs = self._variables(len(record.places))
            parts = []
            for x, place in zip(xs, record.places):
                if place != STAR:
                    p = self.constant(place)
                    parts.append(z3.Or(x == p, self.belongs(x, p)))
            parts.append(self.relation(record.relation, len(xs))(*xs))
            return z3.Exists(xs, z3.And(*parts) if len(parts) > 1 else parts[0])

        raise TypeError(f"engine S has no reading for {record!r}")


def _answer(solver, result) -> str:
    if result == z3.sat:
        return YES
    if result == z3.unsat:
        return NO
    reason = solver.reason_unknown()
    if "timeout" in reason or "canceled" in reason:
        return TIME_LIMIT
    return f"undecided (solver gave no answer: {reason})"


def _new_solver(ctx):
    solver = z3.Solver(ctx=ctx)
    solver.set("timeout", TIME_LIMIT_MS)
    solver.set("random_seed", SEED)
    return solver


class SolverSession:
    """Engine S for one set of records (a body, with its assumptions if any)."""

    name = "S"

    def __init__(self, records, reuse_structures: bool = True, one_solver: bool = True):
        """`one_solver`: keep one z3 solver and add each question to it for
        the length of the question.  With False a new solver is made for
        every question; z3 then finds a fitting structure for large bodies
        with rules much more readily, at the price of starting over."""
        self.records = tuple(records)
        self.translator = Translator()
        self.formulas = [self.translator.formula(r) for r in self.records]
        self.one_solver = one_solver
        self.solver = _new_solver(self.translator.ctx)
        self.solver.add(*self.formulas)
        self.calls = 0
        self._fit = None
        self._structures = []           # structures z3 has shown to fit the records
        self._reuse = reuse_structures
        self._answers = {}

    def _check(self, extra=None) -> str:
        self.calls += 1
        if extra is None:
            result = self.solver.check()
            answer = _answer(self.solver, result)
            if result == z3.sat:
                self._remember(self.solver.model())
            return answer
        if not self.one_solver:
            solver = _new_solver(self.translator.ctx)
            solver.add(*self.formulas)
            solver.add(extra)
            result = solver.check()
            if result == z3.sat:
                self._remember(solver.model())
            return _answer(solver, result)
        self.solver.push()
        try:
            self.solver.add(extra)
            result = self.solver.check()
            answer = _answer(self.solver, result)
            if result == z3.sat:
                self._remember(self.solver.model())
        finally:
            self.solver.pop()
        return answer

    def _remember(self, model):
        if self._reuse:
            self._structures.append(model)
            del self._structures[:-6]

    def _already_shown(self, statement, wanted: bool) -> bool:
        """Whether a structure already found shows the closed pattern holding
        (wanted) or failing (not wanted).  Only closed patterns are looked up."""
        if not self._reuse or not isinstance(statement, Atom):
            return False
        f = self.translator.formula(statement)
        for model in reversed(self._structures):
            value = model.eval(f, model_completion=True)
            if z3.is_true(value) and wanted:
                return True
            if z3.is_false(value) and not wanted:
                return True
        return False

    def can_fit(self) -> str:
        """Whether some structure fits the records (clause 1.2)."""
        if self._fit is None:
            self._fit = self._check()
        return self._fit

    def can_hold(self, statement) -> str:
        """Whether the records with the statement asserted can be fitted."""
        key = (statement, True)
        if key not in self._answers:
            if self._already_shown(statement, True):
                self._answers[key] = YES
            else:
                self._answers[key] = self._check(self.translator.formula(statement))
        return self._answers[key]

    def can_fail(self, statement) -> str:
        """Whether the records with the statement denied can be fitted."""
        key = (statement, False)
        if key not in self._answers:
            if self._already_shown(statement, False):
                self._answers[key] = YES
            else:
                self._answers[key] = self._check(self.translator.denial(statement))
        return self._answers[key]

    def can_differ(self, first, second) -> str:
        """Whether some structure that fits the records makes all of `first`
        hold and not all of `second`, or the other way round (used for
        "saying the same", clause 3.4)."""
        tr = self.translator

        def all_hold(records):
            return z3.And(*[tr.formula(r) for r in records])

        def one_fails(records):
            return z3.Or(*[tr.denial(r) for r in records])

        return self._check(z3.Or(z3.And(all_hold(first), one_fails(second)),
                                 z3.And(all_hold(second), one_fails(first))))

    def holds_in_a_found_structure(self, statement):
        """True or False if the last structure found settles a closed pattern
        one way; None if there is none or it does not say.  Used only to
        discard candidates before asking the solver."""
        if not self._structures or not isinstance(statement, Atom):
            return None
        value = self._structures[-1].eval(self.translator.formula(statement), model_completion=True)
        if z3.is_true(value):
            return True
        if z3.is_false(value):
            return False
        return None


class SubsetFitter:
    """Answers, for any subset of a list of records, whether some structure
    fits the subset.  Used to find largest agreeing sets (clause 1.9)."""

    def __init__(self, records):
        self.records = tuple(records)
        self.translator = Translator()
        self.solver = _new_solver(self.translator.ctx)
        self.switches = []
        for i, r in enumerate(self.records):
            switch = z3.Bool(f"record {i}", self.translator.ctx)
            self.switches.append(switch)
            self.solver.add(z3.Implies(switch, self.translator.formula(r)))
        self.calls = 0

    def fits(self, indices) -> str:
        """Whether some structure fits the records with the given numbers (clause 1.2)."""
        self.calls += 1
        result = self.solver.check(*[self.switches[i] for i in sorted(indices)])
        return _answer(self.solver, result)
