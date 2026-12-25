"""The faster path of section 6.5: applying the rules until nothing new follows.

For large bodies the solver may not find a fitting structure within its time
limit, though it shows quickly that none exists when that is so.  This module
builds one structure directly: the least structure, in which the positive
closed records hold, the rules with a single conclusion have been applied
until nothing new follows, tokens stated or derived to be the same are one
member, and nothing else holds.

Two uses are made of it.

1. As SPEC.md describes the faster path: when the records are only of forms
   R1, R2, R5 (sameness) and rules with a single conclusion, what is in the
   least structure is taken as what is derivable.  That this agrees with
   engine S is a claim relied on without proof (LEAN_NOTES.md), and it is
   checked against engine S on samples.

2. As a structure that is shown: `fits` checks, record by record and by the
   reading of section 6.1, that every record holds in the least structure,
   whatever the forms of the records.  When it does, some structure fits the
   records, and this rests on no unproven claim.  `ExhibitThenSolve` answers
   "can be fitted" this way where it can and asks engine S otherwise; every
   "cannot be fitted" is engine S's.
"""
from __future__ import annotations

from .engine_solver import NO, YES, SolverSession
from .language import (AllDifferent, Atom, Number, Rule, SomeStand, STAR, Universal,
                       all_member_tokens, is_variable, member_tokens)

UNKNOWN = "undecided (the least structure does not show it)"
MOST_BINDINGS_TRIED = 2_000_000


def in_the_class_of_the_faster_path(records) -> bool:
    """Whether the records are only of forms R1, R2, R5 (sameness only) and
    rules of form R7 with positive conditions and a single positive
    conclusion: the class section 6.5 allows the faster path for."""
    for r in records:
        if isinstance(r, Atom):
            if not r.positive:
                return False
        elif isinstance(r, Rule):
            if not _single_conclusion(r):
                return False
        else:
            return False
    return True


def _single_conclusion(rule: Rule) -> bool:
    return (len(rule.conclusions) == 1 and rule.conclusions[0].positive
            and all(c.positive for c in rule.conditions))


def _relation(atom: Atom) -> str:
    return "" if atom.kind == "belongs" else atom.relation


class TooMany(Exception):
    """A rule could not be checked within the bound on bindings."""


class LeastStructure:
    """The least structure of some records (see the module text)."""

    def __init__(self, records, further_tokens=()):
        self.records = tuple(records)
        self.parent = {t: t for t in all_member_tokens(self.records)}
        for t in further_tokens:        # tokens of an item that the records do not use
            self.parent.setdefault(t, t)
        self.what_holds = set()
        self.rules = []                 # applied until nothing new follows
        self.differences = []           # records that can fail only when tokens become the same
        self.to_recheck = []            # records that a new entry can make fail
        for r in self.records:
            if isinstance(r, Atom) and r.positive:
                if r.kind == "same":
                    self._union(r.args[0], r.args[1])
                else:
                    self.what_holds.add((_relation(r), r.args))
            elif isinstance(r, Atom) and r.kind == "same":
                self.differences.append(r)
            elif isinstance(r, AllDifferent):
                self.differences.append(r)
            elif isinstance(r, Rule) and _single_conclusion(r):
                self.rules.append(r)
            elif isinstance(r, Universal) and r.quantifier == "every":
                # "every K ..." is the rule "if ?m belongs to K then ?m ...".
                head = (Atom("occurs", r.relation, ("?m",) + r.others) if r.relation
                        else Atom("belongs", "", ("?m", r.others[0])))
                self.rules.append(Rule((Atom("belongs", "", ("?m", r.kind)),), (head,)))
            elif isinstance(r, Number) and r.bound == "least":
                pass                    # more that holds never makes it fail
            else:
                self.to_recheck.append(r)
        self._renew()
        self._fits = None
        self._close()

    def extended(self, atom: Atom) -> "LeastStructure":
        """The least structure of these records with one positive closed
        pattern added, built from this one without starting again."""
        other = LeastStructure.__new__(LeastStructure)
        other.records = self.records + (atom,)
        other.parent = dict(self.parent)
        for a in atom.args:
            other.parent.setdefault(a, a)
        other.what_holds = set(self.what_holds)
        other.rules, other.differences, other.to_recheck = self.rules, self.differences, self.to_recheck
        other._index = {k: list(v) for k, v in self._index.items()}
        other._by_relation = {k: list(v) for k, v in self._by_relation.items()}
        other._fits = None
        base_fits = self.fits() and set(other.parent) == set(self.parent)
        merged = False
        if atom.kind == "same":
            merged = other._union(atom.args[0], atom.args[1])
            if merged:
                other._renew()
            new = []
        else:
            entry = (_relation(atom), tuple(other.find(a) for a in atom.args))
            new = [entry] if entry not in other.what_holds else []
            for f in new:
                other.what_holds.add(f)
                other._add_to_index(f)
        if merged and not all(other.holds(d) for d in other.differences):
            other._fits = False         # two tokens stated to be different became one
            return other
        merged |= other._close(None if merged else new)
        if other._fits is None and base_fits and not merged:
            # Only a record that a new entry can make fail needs another look.
            try:
                other._fits = all(other.holds(r) for r in other.to_recheck)
            except TooMany:
                other._fits = False
        return other

    # -- members: one for each group of tokens that are the same -------------

    def find(self, token: str) -> str:
        """The member a token stands for.  The token must be one the
        structure was built with."""
        parent = self.parent
        root = token
        while parent[root] != root:
            root = parent[root]
        while parent[token] != root:
            parent[token], token = root, parent[token]
        return root

    def _union(self, a: str, b: str) -> bool:
        a, b = self.find(a), self.find(b)
        if a == b:
            return False
        if b < a:
            a, b = b, a
        self.parent[b] = a
        return True

    def members(self) -> set:
        """The members of the structure: one for each group of tokens that are the same (clause 6.2)."""
        out = {self.find(t) for t in list(self.parent)}
        return out or {"(a member)"}

    def _renew(self):
        """Write every entry with the present member of each token, and index them."""
        self.what_holds = {(rel, tuple(self.find(a) for a in args)) for rel, args in self.what_holds}
        self._index = {}
        self._by_relation = {}
        for entry in self.what_holds:
            self._add_to_index(entry)

    def _add_to_index(self, entry):
        rel, args = entry
        self._by_relation.setdefault((rel, len(args)), []).append(args)
        for i, a in enumerate(args):
            self._index.setdefault((rel, len(args), i, a), []).append(args)

    # -- matching the conditions of a rule against what holds ------------------

    def _matches(self, conditions, binding=None, budget=None):
        """Every way of giving members to the variables so that all the
        conditions hold.  Yields dictionaries variable -> member."""
        budget = budget if budget is not None else [MOST_BINDINGS_TRIED]
        binding = binding or {}
        if not conditions:
            yield binding
            return

        def value(term):
            return binding.get(term) if is_variable(term) else self.find(term)

        # Choose the condition that leaves least to try: a positive belonging
        # or occurrence with the most places already settled.
        best, best_score = None, None
        for i, c in enumerate(conditions):
            settled = sum(1 for a in c.args if value(a) is not None)
            if c.kind == "same" or not c.positive:
                score = (2, 0) if settled == len(c.args) else (-1, settled)
            else:
                score = (1, settled)
            if best_score is None or score > best_score:
                best, best_score = i, score
        c = conditions[best]
        rest = conditions[:best] + conditions[best + 1:]
        values = [value(a) for a in c.args]

        if c.kind == "same" or not c.positive:
            open_variables = [a for a, v in zip(c.args, values) if v is None]
            if open_variables:
                # A variable no positive condition settles: try every member.
                for m in sorted(self.members()):
                    budget[0] -= 1
                    if budget[0] < 0:
                        raise TooMany
                    yield from self._matches(conditions, {**binding, open_variables[0]: m}, budget)
                return
            if c.kind == "same":
                inside = values[0] == values[1]
            else:
                inside = (_relation(c), tuple(values)) in self.what_holds
            if inside == c.positive:
                yield from self._matches(rest, binding, budget)
            return

        rel, n = _relation(c), len(c.args)
        candidates = None
        for i, v in enumerate(values):
            if v is not None:
                found = self._index.get((rel, n, i, v), ())
                if candidates is None or len(found) < len(candidates):
                    candidates = found
        if candidates is None:
            candidates = self._by_relation.get((rel, n), ())
        for args in list(candidates):
            budget[0] -= 1
            if budget[0] < 0:
                raise TooMany
            new = dict(binding)
            for term, v, a in zip(c.args, values, args):
                if v is None:
                    if is_variable(term) and new.get(term, a) == a:
                        new[term] = a
                    else:
                        break
                elif v != a:
                    break
            else:
                yield from self._matches(rest, new, budget)

    def _unify(self, condition: Atom, args):
        """The binding under which a positive condition is the given entry, or None."""
        binding = {}
        for term, a in zip(condition.args, args):
            if is_variable(term):
                if binding.setdefault(term, a) != a:
                    return None
            elif self.find(term) != a:
                return None
        return binding

    def _close(self, new=None) -> bool:
        """Apply the rules until nothing new follows.  With `new` given, only
        what follows from those new entries is sought.  Returns whether any
        tokens became the same on the way."""
        ever_merged = False
        while True:
            found, merges = [], []
            for rule in self.rules:
                head = rule.conclusions[0]
                if new is None:
                    bindings = self._matches(rule.conditions)
                else:
                    bindings = self._matches_using(rule.conditions, new)
                for binding in bindings:
                    values = tuple(binding[a] if is_variable(a) else self.find(a) for a in head.args)
                    if head.kind == "same":
                        if values[0] != values[1]:
                            merges.append(values)
                    else:
                        entry = (_relation(head), values)
                        if entry not in self.what_holds:
                            self.what_holds.add(entry)
                            self._add_to_index(entry)
                            found.append(entry)
            merged = False
            for a, b in merges:
                merged |= self._union(a, b)
            if merged:
                ever_merged = True
                self._renew()
                if not all(self.holds(d) for d in self.differences):
                    # Two tokens stated to be different have become one.
                    # Nothing further can mend that: the structure does not fit.
                    self._fits = False
                    return True
                new = None              # members changed: look at everything again
                continue
            if not found:
                return ever_merged
            new = found

    def _matches_using(self, conditions, new):
        """As `_matches`, but only the ways that use at least one new entry."""
        seen = set()
        for i, c in enumerate(conditions):
            if c.kind == "same" or not c.positive:
                continue
            rest = conditions[:i] + conditions[i + 1:]
            for rel, args in new:
                if rel != _relation(c) or len(args) != len(c.args):
                    continue
                binding = self._unify(c, args)
                if binding is None:
                    continue
                for full in self._matches(rest, binding):
                    key = tuple(sorted(full.items()))
                    if key not in seen:
                        seen.add(key)
                        yield full

    # -- what holds in the least structure (the reading of section 6.1) -------

    def atom_holds(self, atom: Atom, binding=None) -> bool:
        """Whether one pattern of form R1, R2, R3 or R5 holds in the least structure (section 6.1)."""
        binding = binding or {}
        values = tuple(binding[a] if is_variable(a) else self.find(a) for a in atom.args)
        if atom.kind == "same":
            inside = values[0] == values[1]
        else:
            inside = (_relation(atom), values) in self.what_holds
        return inside == atom.positive

    def holds(self, record) -> bool:
        """Whether a record or statement holds in the least structure."""
        if isinstance(record, Atom):
            return self.atom_holds(record)
        if isinstance(record, Universal):
            kind = self.find(record.kind)
            others = tuple(self.find(o) for o in record.others)
            for (m, _) in self._index.get(("", 2, 1, kind), ()):
                inside = ((record.relation, (m,) + others) in self.what_holds) if record.relation \
                    else (("", (m, others[0])) in self.what_holds)
                if inside != (record.quantifier == "every"):
                    return False
            return True
        if isinstance(record, Number):
            count = len(self._index.get(("", 2, 1, self.find(record.kind)), ()))
            return count >= record.n if record.bound == "least" else count <= record.n
        if isinstance(record, Rule):
            for binding in self._matches(record.conditions):
                if not any(self.atom_holds(c, binding) for c in record.conclusions):
                    return False
            return True
        if isinstance(record, AllDifferent):
            seen = [self.find(t) for t in record.tokens]
            return len(set(seen)) == len(seen)
        if isinstance(record, SomeStand):
            for args in self._by_relation.get((record.relation, len(record.places)), ()):
                if all(p == STAR or a == self.find(p) or ("", (a, self.find(p))) in self.what_holds
                       for p, a in zip(record.places, args)):
                    return True
            return False
        raise TypeError(record)

    def fits(self) -> bool:
        """Whether every record holds in the least structure (clause 1.2).
        False also when a rule could not be checked within the bound."""
        if self._fits is None:
            try:
                self._fits = all(self.holds(r) for r in self.records)
            except TooMany:
                self._fits = False
        return self._fits


class FasterPath:
    """The faster path as section 6.5 describes it, for records in its class:
    a positive closed pattern is derivable if it is in the least structure
    and independent otherwise.  (That nothing is excluded, and that this
    agrees with engine S, are claims listed in LEAN_NOTES.md.)"""

    name = "faster path"

    def __init__(self, records):
        self.records = tuple(records)
        self.applies = in_the_class_of_the_faster_path(self.records)
        self.least = LeastStructure(self.records) if self.applies else None
        self._with_tokens = {}

    def status(self, item) -> str:
        """The status of a closed pattern by the faster path of section 6.5 (clause 1.3)."""
        if not self.applies or not isinstance(item, Atom) or any(is_variable(a) for a in item.args):
            return "undecided (outside the class of the faster path)"
        least = self.least
        new = tuple(sorted(a for a in item.args if a not in least.parent))
        if new:
            if new not in self._with_tokens:
                self._with_tokens[new] = LeastStructure(self.records, new)
            least = self._with_tokens[new]
        inside = least.atom_holds(Atom(item.kind, item.relation, item.args, True))
        if item.positive:
            return "derivable" if inside else "independent"
        return "excluded" if inside else "independent"


class ExhibitThenSolve:
    """Answers the three questions of an engine for large bodies.

    "Can be fitted" is answered by showing the least structure and checking
    every record against it; where that does not settle the question, engine
    S is asked.  "Cannot be fitted" is always engine S's answer.
    """

    name = "S, with a structure shown where one is needed"

    def __init__(self, records):
        self.records = tuple(records)
        self.least = LeastStructure(self.records)
        self._solver = None
        self._answers = {}

    @property
    def solver(self) -> SolverSession:
        """Engine S for the same records, made when it is first needed (section 6.5)."""
        if self._solver is None:
            self._solver = SolverSession(self.records, reuse_structures=False)
        return self._solver

    def can_fit(self) -> str:
        """Whether some structure fits the records (clause 1.2)."""
        if "fit" not in self._answers:
            self._answers["fit"] = YES if self.least.fits() else self.solver.can_fit()
        return self._answers["fit"]

    def _ask(self, statement, wanted: bool) -> str:
        """In turn: the least structure of the records; for a closed pattern,
        the least structure with the pattern added; then engine S."""
        key = (statement, wanted)
        if key in self._answers:
            return self._answers[key]
        new = tuple(sorted(t for t in member_tokens(statement) if t not in self.least.parent))
        least = self.least if not new else LeastStructure(self.records, new)
        answer = None
        if least.fits() and least.holds(statement) == wanted:
            answer = YES
        elif isinstance(statement, Atom):
            target = statement if wanted else statement.denial()
            if target.positive and least.extended(target).fits():
                answer = YES
        if answer is None:
            answer = self.solver.can_hold(statement) if wanted else self.solver.can_fail(statement)
        self._answers[key] = answer
        return answer

    def can_hold(self, statement) -> str:
        """Whether the statement holds in some structure that fits the records (clause 1.3)."""
        return self._ask(statement, True)

    def can_fail(self, statement) -> str:
        """Whether the statement fails in some structure that fits the records (clause 1.3)."""
        return self._ask(statement, False)
