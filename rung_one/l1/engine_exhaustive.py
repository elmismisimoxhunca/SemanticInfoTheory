"""Engine E: statuses read off an exhaustive list of structures (section 6.5).

Members are taken as one member for each group of tokens made the same, over
every way of grouping the tokens, plus zero, one and two further members.
Only the yes-or-no choices that the records and the statement can depend on
are listed: the closed patterns they contain and, for each universal record,
number record or rule, its instances over the members.

The engine answers only when this gives at most two million structures.
It shares no code with engine S beyond the language itself.
"""
from __future__ import annotations

from itertools import product

from .language import (AllDifferent, Atom, Number, Rule, SomeStand, STAR, Universal,
                       all_member_tokens, is_variable, member_tokens)
from .structures import Structure

LIMIT = 2_000_000           # section 6.5
FURTHER_MEMBERS = (0, 1, 2)  # section 6.5
BELL = [1, 1, 2, 5, 15, 52, 203, 877, 4140, 21147, 115975, 678570]

YES, NO = "yes", "no"
TOO_LARGE = "undecided (too large)"
TOO_FEW_MEMBERS = "undecided (two further members may not be enough)"


def witnesses_needed(record, asserted: bool = True) -> int:
    """How many members, beyond those the tokens stand for, a structure may
    need in order to make the record hold (asserted) or fail (not asserted).

    `there are at least N K` may need N; the failing of `there are at most
    N K` may need N + 1; the failing of a universal may need one; "some
    elements stand in V" may need one for each place.  Everything else needs
    none.  With at most two needed, the two further members of this engine
    are enough (see LEAN_NOTES.md); with more, a "no" from this engine would
    not be safe, and it answers TOO_FEW_MEMBERS instead.
    """
    if isinstance(record, Number):
        if record.bound == "least":
            return record.n if asserted else 0
        return 0 if asserted else record.n + 1
    if isinstance(record, Universal):
        return 0 if asserted else 1
    if isinstance(record, SomeStand):
        return len(record.places) if asserted else 0
    if isinstance(record, Rule):
        return 0 if asserted else len(record.variables())
    return 0


def groupings(tokens):
    """Every way of grouping the tokens: each grouping maps token -> group number."""
    tokens = list(tokens)
    if not tokens:
        yield {}
        return

    def extend(i, assignment, groups):
        if i == len(tokens):
            yield dict(zip(tokens, assignment))
            return
        for g in range(groups + 1):
            yield from extend(i + 1, assignment + [g], max(groups, g + 1))

    yield from extend(0, [], 0)


# ----------------------------------------------------------------------------
# Writing a record out over the members of one layout
# ----------------------------------------------------------------------------
# A formula is True, False, ("lit", bit, positive), ("and", [..]), ("or", [..])
# or ("count", mask, bound, n).  `bit` is the position of one yes-or-no choice.

class _Atoms:
    """The yes-or-no choices of one layout, each with a bit position."""

    def __init__(self, base=None):
        self.index = dict(base.index) if base else {}

    def bit(self, relation, args):
        key = (relation, args)
        if key not in self.index:
            self.index[key] = len(self.index)
        return self.index[key]

    def __len__(self):
        return len(self.index)


def _literal(atom: Atom, value, atoms: _Atoms):
    """One closed-over-members literal: a static answer or a ("lit", ...)."""
    args = tuple(value(a) for a in atom.args)
    if atom.kind == "same":
        return (args[0] == args[1]) == atom.positive
    relation = "" if atom.kind == "belongs" else atom.relation
    return ("lit", atoms.bit(relation, args), atom.positive)


def _or(parts):
    out = []
    for p in parts:
        if p is True:
            return True
        if p is not False:
            out.append(p)
    if not out:
        return False
    return out[0] if len(out) == 1 else ("or", out)


def _and(parts):
    out = []
    for p in parts:
        if p is False:
            return False
        if p is not True:
            out.append(p)
    if not out:
        return True
    return out[0] if len(out) == 1 else ("and", out)


def _not(f):
    if f is True or f is False:
        return not f
    if f[0] == "lit":
        return ("lit", f[1], not f[2])
    raise ValueError("only a literal is denied here")


def ground(record, member_of: dict, n_members: int, atoms: _Atoms):
    """The record written out over the members: a formula over the choices.

    This is the reading of section 6.1, instance by instance.
    """
    members = range(n_members)
    constant = member_of.__getitem__

    if isinstance(record, Atom):
        return _literal(record, constant, atoms)

    if isinstance(record, Universal):
        kind = constant(record.kind)
        others = tuple(constant(o) for o in record.others)
        parts = []
        for m in members:
            belongs = ("lit", atoms.bit("", (m, kind)), True)
            if record.relation == "":
                inside = ("lit", atoms.bit("", (m, others[0])), True)
            else:
                inside = ("lit", atoms.bit(record.relation, (m,) + others), True)
            if record.quantifier == "no":
                inside = _not(inside)
            parts.append(_or([_not(belongs), inside]))
        return _and(parts)

    if isinstance(record, Number):
        kind = constant(record.kind)
        mask = 0
        for m in members:
            mask |= 1 << atoms.bit("", (m, kind))
        return ("count", mask, record.bound, record.n)

    if isinstance(record, Rule):
        variables = record.variables()
        parts = []
        for choice in product(members, repeat=len(variables)):
            binding = dict(zip(variables, choice))
            value = lambda a: binding[a] if is_variable(a) else constant(a)
            clause = [_not_literal(_literal(c, value, atoms)) for c in record.conditions]
            clause += [_literal(c, value, atoms) for c in record.conclusions]
            parts.append(_or(clause))
        return _and(parts)

    if isinstance(record, AllDifferent):
        seen = [constant(t) for t in record.tokens]
        return len(set(seen)) == len(seen)

    if isinstance(record, SomeStand):
        choices = []
        for place in record.places:
            if place == STAR:
                choices.append([(m, True) for m in members])
            else:
                p = constant(place)
                row = []
                for m in members:
                    row.append((m, True if m == p else ("lit", atoms.bit("", (m, p)), True)))
                choices.append(row)
        parts = []
        for combo in product(*choices):
            stand = ("lit", atoms.bit(record.relation, tuple(m for m, _ in combo)), True)
            parts.append(_and([cond for _, cond in combo] + [stand]))
        return _or(parts)

    raise TypeError(f"engine E has no reading for {record!r}")


def _not_literal(f):
    return _not(f)


def evaluate(f, x: int) -> bool:
    """Whether a formula holds when the choices are as the bits of x say."""
    if f is True or f is False:
        return f
    tag = f[0]
    if tag == "lit":
        return bool((x >> f[1]) & 1) == f[2]
    if tag == "and":
        return all(evaluate(p, x) for p in f[1])
    if tag == "or":
        return any(evaluate(p, x) for p in f[1])
    count = (x & f[1]).bit_count()
    return count >= f[3] if f[2] == "least" else count <= f[3]


def _as_clauses(f):
    """If f is a conjunction of clauses of literals, the clauses as pairs of
    bit masks (literals that must be yes, literals that must be no)."""
    conjuncts = f[1] if (f is not True and f is not False and f[0] == "and") else [f]
    out = []
    for c in conjuncts:
        if c is True:
            continue
        literals = c[1] if c[0] == "or" else [c]
        pos = neg = 0
        for l in literals:
            if l is True or l is False or l[0] != "lit":
                return None
            if l[2]:
                pos |= 1 << l[1]
            else:
                neg |= 1 << l[1]
        if pos & neg:
            continue                      # holds whatever the choices
        out.append((pos, neg))
    return out


class _Layout:
    """One grouping of the tokens with a number of further members."""

    def __init__(self, records, member_of, n_members):
        self.member_of = member_of
        self.n_members = n_members
        self.atoms = _Atoms()
        self.clauses = []
        self.others = []
        self.impossible = False
        for r in records:
            f = ground(r, member_of, n_members, self.atoms)
            if f is True:
                continue
            if f is False:
                self.impossible = True
                continue
            clauses = _as_clauses(f)
            if clauses is None:
                self.others.append(f)
            else:
                self.clauses.extend(clauses)
        self.n_atoms = len(self.atoms)
        self._fitting = None

    def fitting(self):
        """Every setting of this layout's choices under which all records hold."""
        if self._fitting is None:
            self._fitting = self._enumerate()
        return self._fitting

    def _enumerate(self):
        if self.impossible:
            return []
        # Choices settled by a record on its own are fixed first.
        true = false = 0
        clauses = self.clauses
        changed = True
        while changed:
            changed = False
            rest = []
            for pos, neg in clauses:
                if pos & true or neg & false:
                    continue
                pos, neg = pos & ~false, neg & ~true
                open_literals = pos.bit_count() + neg.bit_count()
                if open_literals == 0:
                    return []
                if open_literals == 1:
                    true |= pos
                    false |= neg
                    changed = True
                else:
                    rest.append((pos, neg))
            clauses = rest
        free = ((1 << self.n_atoms) - 1) & ~(true | false)
        out = []
        sub = free
        while True:
            x = true | sub
            if all((x & pos) or (x & neg) != neg for pos, neg in clauses) and \
                    all(evaluate(f, x) for f in self.others):
                out.append(x)
            if sub == 0:
                break
            sub = (sub - 1) & free
        return out

    def structure(self, x: int, relations=()) -> Structure:
        """The structure a setting of the choices describes."""
        s = Structure(frozenset(range(self.n_members)), dict(self.member_of), set(),
                      {w: set() for w in relations})
        for (relation, args), bit in self.atoms.index.items():
            if (x >> bit) & 1:
                if relation == "":
                    s.belongs.add(args)
                else:
                    s.relations.setdefault(relation, set()).add(args)
        return s


class ExhaustiveSession:
    """Engine E for one set of records (a body, with its assumptions if any)."""

    name = "E"

    def __init__(self, records):
        self.records = tuple(records)
        self._layouts = {}
        self._answers = {}
        self._needed = sum(witnesses_needed(r) for r in self.records)

    def _layouts_for(self, tokens: tuple):
        if tokens not in self._layouts:
            layouts = []
            for member_of in groupings(tokens):
                groups = len(set(member_of.values()))
                for further in FURTHER_MEMBERS:
                    if groups + further == 0:
                        continue          # a structure has a non-empty set of members
                    layouts.append(_Layout(self.records, member_of, groups + further))
            self._layouts[tokens] = layouts
        return self._layouts[tokens]

    def _evaluate(self, statement):
        """(fit, holds, fails): whether some listed structure fits the records,
        and among those that fit, whether the statement holds in some and
        fails in some.  Or TOO_LARGE."""
        key = statement
        if key in self._answers:
            return self._answers[key]
        answer = self._evaluate_now(statement)
        self._answers[key] = answer
        return answer

    def _evaluate_now(self, statement):
        tokens = set(all_member_tokens(self.records))
        if statement is not None:
            tokens |= member_tokens(statement)
        tokens = tuple(sorted(tokens))
        n = len(tokens)
        if n >= len(BELL) or 3 * BELL[n] > LIMIT:
            return TOO_LARGE
        # A quick lower bound: no layout has fewer choices than the one in
        # which all tokens are one member and there is no further member.
        merged = {t: 0 for t in tokens}
        smallest = _Layout(self.records, merged, 1)
        fewest = len(smallest.atoms)
        if statement is not None:
            trial = _Atoms(smallest.atoms)
            ground(statement, merged, 1, trial)
            fewest = len(trial)
        n_layouts = BELL[n] * 3 - (1 if n == 0 else 0)
        if n_layouts * (1 << fewest) > LIMIT:
            return TOO_LARGE

        layouts = self._layouts_for(tokens)
        total = 0
        grounded = []
        for layout in layouts:
            if statement is None:
                total += 1 << layout.n_atoms
                grounded.append((None, 0))
            else:
                atoms = _Atoms(layout.atoms)
                f = ground(statement, layout.member_of, layout.n_members, atoms)
                total += 1 << len(atoms)
                grounded.append((f, len(atoms) - layout.n_atoms))
            if total > LIMIT:
                return TOO_LARGE

        fit = holds = fails = False
        for layout, (f, new_bits) in zip(layouts, grounded):
            for x in layout.fitting():
                fit = True
                if statement is None:
                    return (True, False, False)
                for extra in range(1 << new_bits):
                    if evaluate(f, x | (extra << layout.n_atoms)):
                        holds = True
                    else:
                        fails = True
                    if holds and fails:
                        return (True, True, True)
        return (fit, holds, fails)

    # -- the three questions every engine answers ----------------------------
    # A "yes" shows a structure and is always safe.  A "no" is given only
    # when two further members are shown to be enough for the question.

    def _no(self, needed: int) -> str:
        return NO if self._needed + needed <= max(FURTHER_MEMBERS) else TOO_FEW_MEMBERS

    def can_fit(self) -> str:
        """Whether some structure fits the records (clause 1.2)."""
        answer = self._evaluate(None)
        if answer == TOO_LARGE:
            return TOO_LARGE
        return YES if answer[0] else self._no(0)

    def can_hold(self, statement) -> str:
        """Whether the statement holds in some structure that fits the records."""
        answer = self._evaluate(statement)
        if answer == TOO_LARGE:
            return TOO_LARGE
        return YES if answer[1] else self._no(witnesses_needed(statement, True))

    def can_fail(self, statement) -> str:
        """Whether the statement fails in some structure that fits the records."""
        answer = self._evaluate(statement)
        if answer == TOO_LARGE:
            return TOO_LARGE
        return YES if answer[2] else self._no(witnesses_needed(statement, False))

    def some_structure(self):
        """One structure that fits the records, or None."""
        if self.can_fit() != YES:
            return None
        tokens = all_member_tokens(self.records)
        for layout in self._layouts_for(tokens):
            fitting = layout.fitting()
            if fitting:
                return layout.structure(fitting[0])
        return None
