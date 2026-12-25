"""The possibility layer (clauses 1.6, 1.10, 1.11 and 7.3; section 7.3 of SPEC.md).

From an occurrence, a possibility for its kind.  From a possibility for a
kind, a possibility for each member, unless the records exclude it.  A
possibility with no witness in the records is not content.

A may-item `may P1 V P2 ... Pn` is
  excluded     if "some elements, taken as the places say, stand in V" is
               excluded in the space;
  derivable    otherwise, if some witness matches it in every place;
  not_content  otherwise.

The working conventions W1, W2, W3, W4 and W8 of section 7.1 are applied
here.  They are the assistant's and provisional.
"""
from __future__ import annotations

from itertools import product

from .language import (Atom, May, SomeStand, STAR, all_member_tokens, member_tokens)
from .status import (CONVENTIONS, Conventions, DERIVABLE, EXCLUDED, NOT_CONTENT, REFUTED, World,
                     is_undecided)
from .engine_solver import YES


class Possibilities:
    """What one world gives the possibility layer: which tokens are derivably
    the same, which belong to which, and the witnesses of each relation."""

    def __init__(self, world: World, conventions: Conventions = CONVENTIONS):
        self.world = world
        self.conventions = conventions
        self.records = world.records + world.space.records
        self.tokens = list(all_member_tokens(self.records))
        self._same = {}
        self._belongs = {}
        self._kinds = {}
        self._members = {}
        self._witnesses = {}
        self._filled = False

    # -- tables, filled when first needed -------------------------------------

    def _fill(self):
        """Ask once for every sameness and every belonging among the tokens."""
        if self._filled:
            return
        self._filled = True
        tokens = self.tokens
        pairs = [Atom("same", "", (a, b)) for i, a in enumerate(tokens) for b in tokens[i + 1:]]
        for atom in self.world.derivable_among(pairs):
            self._same[atom.args] = True
        if self.conventions.w2_kinds_may_be_derived:
            belongings = [Atom("belongs", "", (a, k)) for a in tokens for k in tokens]
            found = self.world.derivable_among(belongings)
        else:
            # Without W2 only belongings the records state give kinds.
            found = [r for r in self.records
                     if isinstance(r, Atom) and r.kind == "belongs" and r.positive]
        for atom in found:
            self._belongs[atom.args] = True

    def _extend(self, token: str):
        """Take in a token the records do not use (it came with a may-item)."""
        if token in self.tokens or token == STAR:
            return
        self._fill()
        others = list(self.tokens)
        self.tokens.append(token)
        self.tokens.sort()
        self._kinds.clear()
        self._members.clear()
        self._witnesses.clear()
        for atom in self.world.derivable_among(
                [Atom("same", "", tuple(sorted((token, o)))) for o in others]):
            self._same[atom.args] = True
        if self.conventions.w2_kinds_may_be_derived:
            candidates = [Atom("belongs", "", (token, o)) for o in others + [token]]
            candidates += [Atom("belongs", "", (o, token)) for o in others]
            for atom in self.world.derivable_among(candidates):
                self._belongs[atom.args] = True

    def same(self, a: str, b: str) -> bool:
        """Whether two tokens are derivably the same element (clause 6.2)."""
        if a == b:
            return True
        self._fill()
        return tuple(sorted((a, b))) in self._same

    def belongs(self, a: str, kind: str) -> bool:
        """Whether "a belongs to kind" is derivable (W2; clause 1.11)."""
        self._fill()
        return (a, kind) in self._belongs

    def kinds(self, a: str) -> frozenset:
        """The kinds of an element: every K such that "a belongs to K" is
        derivable (W2)."""
        if a not in self._kinds:
            self._kinds[a] = frozenset(k for k in self.tokens if self.belongs(a, k))
        return self._kinds[a]

    def members(self, kind: str) -> frozenset:
        """The elements that derivably belong to a kind (W2; clause 1.11)."""
        if kind not in self._members:
            self._members[kind] = frozenset(a for a in self.tokens if self.belongs(a, kind))
        return self._members[kind]

    def witnesses(self, relation: str, places: int) -> list:
        """W1: every closed occurrence of the relation, over the tokens, that
        is derivable in the space, whether stated or not."""
        key = (relation, places)
        if key not in self._witnesses:
            if self.conventions.w1_witness_may_be_derived:
                candidates = [Atom("occurs", relation, args)
                              for args in product(self.tokens, repeat=places)]
                found = self.world.derivable_among(candidates)
            else:
                # Without W1 only occurrences the records state are witnesses.
                found = [r for r in self.records
                         if isinstance(r, Atom) and r.kind == "occurs" and r.positive
                         and r.relation == relation and len(r.args) == places]
            self._witnesses[key] = [a.args for a in found]
        return self._witnesses[key]

    # -- matching (section 7.3) ---------------------------------------------------

    def place_matches(self, place: str, participant: str) -> bool:
        """Whether a place of a may-item matches a participant of a witness."""
        if place == STAR:
            return True
        c = self.conventions
        # 1. the place holds the participant itself (W4)
        if c.w4_place_may_keep_its_element and self.same(place, participant):
            return True
        # 2. the place names a kind of the participant
        if self.belongs(participant, place):
            return True
        # 3. the place names another member of a kind of the participant
        kinds = self.kinds(participant)
        if kinds & self.kinds(place):
            return True
        # 4. some element that belongs to the place shares a kind with the participant (W8)
        if c.w8_kind_through_members:
            for element in self.members(place):
                if kinds & self.kinds(element):
                    return True
        return False

    def witness_for(self, may: May):
        """A witness that matches the may-item in every place, or None."""
        for place in may.places:
            self._extend(place)
        for args in self.witnesses(may.relation, len(may.places)):
            if all(self.place_matches(p, a) for p, a in zip(may.places, args)):
                return args
        return None


def possibilities(world: World, conventions: Conventions = CONVENTIONS) -> Possibilities:
    """The tables of the possibility layer for one world, made once (section 7.3; clause 1.6)."""
    cache = world.__dict__.setdefault("_possibilities", {})
    if conventions not in cache:
        cache[conventions] = Possibilities(world, conventions)
    return cache[conventions]


def may_in_world(world: World, may: May, conventions: Conventions = CONVENTIONS) -> str:
    """The status of a may-item in one world (section 7.3): `excluded`,
    `derivable` or `not_content`; REFUTED if no structure of the space fits
    the world's records; or `undecided (reason)`."""
    fit = world.value()
    if fit != YES:
        return fit
    if STAR in may.places and not conventions.w3_place_may_be_left_out:
        return "undecided (without W3 a place cannot be left out)"
    excluded = world.value(SomeStand(may.relation, may.places))
    if is_undecided(excluded):
        return excluded
    if excluded == EXCLUDED:
        return EXCLUDED
    if possibilities(world, conventions).witness_for(may) is not None:
        return DERIVABLE
    return NOT_CONTENT


def may_is_derivable(world: World, may: May, conventions: Conventions = CONVENTIONS) -> bool:
    """Whether a may-item is derivable in one world.  The witness is sought
    first, so that the solver is asked about exclusion only when one exists."""
    if STAR in may.places and not conventions.w3_place_may_be_left_out:
        return False
    if possibilities(world, conventions).witness_for(may) is None:
        return False
    return world.value(SomeStand(may.relation, may.places)) not in (EXCLUDED,) and \
        not is_undecided(world.value(SomeStand(may.relation, may.places)))
