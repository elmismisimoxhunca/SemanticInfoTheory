"""Structures and what holds in them (section 6.1 of SPEC.md; clauses 1.1, 1.2).

A structure is one complete way things could be.  For L1 it has a non-empty
set of members, a member for each element token, a belonging relation between
members, and a set of tuples of members for each relation word.

The readings below of belonging, sameness, `every` and `no` are the rules of
the built-in relations that clause 7.2 left to be written out.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from itertools import product

from .language import (AllDifferent, Atom, Number, Rule, SomeStand, STAR, Universal,
                       is_variable)


@dataclass
class Structure:
    """One structure for L1 (clause 1.1)."""
    members: frozenset                    # non-empty
    stands_for: dict                      # element token -> member
    belongs: set = field(default_factory=set)        # pairs (member, kind member)
    relations: dict = field(default_factory=dict)    # relation word -> set of tuples

    def __post_init__(self):
        if not self.members:
            raise ValueError("a structure has a non-empty set of members")

    def member(self, token: str):
        """The member an element token stands for (clause 9.3)."""
        return self.stands_for[token]


def _atom_holds(atom: Atom, s: Structure, binding: dict) -> bool:
    values = tuple(binding[a] if is_variable(a) else s.member(a) for a in atom.args)
    if atom.kind == "belongs":
        inside = values in s.belongs
    elif atom.kind == "same":
        inside = values[0] == values[1]
    else:
        inside = values in s.relations.get(atom.relation, ())
    return inside if atom.positive else not inside


def holds(record, s: Structure) -> bool:
    """Whether a record, or an item of form R1 to R6, holds in a structure.

    R1: the member X stands for belongs to the member K stands for.
    R2: the tuple of the participants' members is in the set for V.
    R3: the corresponding R1 or R2 fails.
    R4: for every member belonging to K's member, the occurrence (or the
        belonging) with that member in the first place holds; with `no`,
        it fails for every such member.
    R5: the two tokens stand for the same member, or do not.
    R6: at least, or at most, N distinct members belong to K's member.
    R7: for every choice of members for the variables, if all conditions
        hold then at least one conclusion holds; with `never`, the
        conditions do not all hold.
    """
    if isinstance(record, Atom):
        return _atom_holds(record, s, {})
    if isinstance(record, Universal):
        kind = s.member(record.kind)
        others = tuple(s.member(o) for o in record.others)
        for m in s.members:
            if (m, kind) not in s.belongs:
                continue
            if record.relation == "":
                inside = (m, others[0]) in s.belongs
            else:
                inside = ((m,) + others) in s.relations.get(record.relation, ())
            if inside != (record.quantifier == "every"):
                return False
        return True
    if isinstance(record, Number):
        kind = s.member(record.kind)
        count = sum(1 for m in s.members if (m, kind) in s.belongs)
        return count >= record.n if record.bound == "least" else count <= record.n
    if isinstance(record, Rule):
        variables = record.variables()
        members = sorted(s.members)
        for choice in product(members, repeat=len(variables)):
            binding = dict(zip(variables, choice))
            if all(_atom_holds(c, s, binding) for c in record.conditions):
                if not any(_atom_holds(c, s, binding) for c in record.conclusions):
                    return False
        return True
    if isinstance(record, AllDifferent):
        seen = [s.member(t) for t in record.tokens]
        return len(set(seen)) == len(seen)
    if isinstance(record, SomeStand):
        return _some_stand(record, s)
    raise TypeError(f"no reading in a structure for {record!r}")


def _some_stand(statement: SomeStand, s: Structure) -> bool:
    """Section 7.3: some elements, taken as the places say, stand in V.

    For a place holding a token p: p itself, or any element belonging to p.
    For "*": any element.
    """
    choices = []
    for place in statement.places:
        if place == STAR:
            choices.append(sorted(s.members))
        else:
            p = s.member(place)
            choices.append(sorted(m for m in s.members if m == p or (m, p) in s.belongs))
    tuples = s.relations.get(statement.relation, ())
    return any(t in tuples for t in product(*choices))


def fits(s: Structure, records) -> bool:
    """A structure fits a body when every record of the body holds in it (1.2)."""
    return all(holds(r, s) for r in records)
