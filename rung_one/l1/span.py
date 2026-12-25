"""What a span says (ruling 2; section 7.4 of SPEC.md).

What a span says is everything derivable in the sense of ruling 1,
possibilities included, that is a single relation one of the span's own
elements takes part in (clause 2.2).  A chain of relations passing through an
element the span does not contain is not a relation of the span (clause 2.3):
it never appears here, because every item is a single relation.

By working convention W9 the output holds belongings, sameness and
difference, universals, numbers and may-items, and never a closed occurrence.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import product

from .language import (Atom, Body, May, Number, STAR, Span, Universal, relation_words, span as read_span)
from .possibility import may_is_derivable
from .status import (Analysis, CONVENTIONS, Conventions, DEFAULT, DERIVABLE, REFUTED, Space,
                     is_undecided)
from .engine_solver import YES

MOST_ELEMENT_TOKENS = 30        # section 7.4
NUMBERS_TRIED = (1, 2, 3)       # section 7.4


@dataclass(frozen=True)
class Says:
    """What a span says, or why it could not be listed."""
    span: str
    items: tuple = ()            # the derivable items, in a fixed order
    undecided: str = ""          # reason, when the listing could not be made
    space: object = "default"
    conflict: bool = False
    candidates: int = 0
    engine: str = "S"
    cross_checked: bool = False  # engine E confirmed every answer it was asked
    unchecked: int = 0           # answers engine E could not check

    @property
    def texts(self) -> tuple:
        """The items said, as they are written (clause 2.2)."""
        return tuple(i.text() for i in self.items)

    def contains(self, item_text: str) -> bool:
        """Whether an item is among what the span says (clause 2.2)."""
        return " ".join(item_text.split()) in self.texts

    def as_json(self) -> dict:
        """What a result file records of the listing (section 10; clause 2.2)."""
        return {"span": self.span, "says": list(self.texts) if not self.undecided else None,
                "status": f"undecided ({self.undecided})" if self.undecided else "listed",
                "space": self.space, "conflict": self.conflict, "candidates": self.candidates,
                "engine": self.engine, "cross_checked": self.cross_checked,
                "answers_engine_E_could_not_check": self.unchecked}


def candidates(body: Body, sp: Span, conventions: Conventions = CONVENTIONS,
               reflexive_sameness: bool = False) -> list:
    """Every item, built from the element tokens of the body and "*", in
    which at least one element of the span takes part, whether as a
    participant, as a kind or as the relation word (section 7.4).

    `X is the same as X` holds in every structure for every token; it is left
    out unless `reflexive_sameness` is set.  A sameness is listed once for
    each pair of tokens, whichever way round it is written.
    """
    tokens = list(body.element_tokens())
    mine = set(sp.elements)
    used = set()
    for r in body.records:
        used |= relation_words(r)
    relations = [(w, n) for w, n in body.relations if w in used]
    out = []

    for x, k in product(tokens, repeat=2):
        if x in mine or k in mine:
            out.append(Atom("belongs", "", (x, k)))
    for i, x in enumerate(tokens):
        if reflexive_sameness and x in mine:
            out.append(Atom("same", "", (x, x)))
        for y in tokens[i + 1:]:
            if x in mine or y in mine:
                out.append(Atom("same", "", (x, y)))
                out.append(Atom("same", "", (x, y), False))
    for quantifier in ("every", "no"):
        for k, j in product(tokens, repeat=2):
            if k in mine or j in mine:
                out.append(Universal(quantifier, k, "", (j,)))
        for word, n in relations:
            for k in tokens:
                for others in product(tokens, repeat=n - 1):
                    if word in mine or k in mine or mine & set(others):
                        out.append(Universal(quantifier, k, word, others))
    for k in tokens:
        if k in mine:
            for n in NUMBERS_TRIED:
                out.append(Number("least", n, k))
                out.append(Number("most", n, k))
    places = tokens + ([STAR] if conventions.w3_place_may_be_left_out else [])
    for word, n in relations:
        for chosen in product(places, repeat=n):
            if word in mine or mine & set(chosen):
                out.append(May(word, chosen))
    if not conventions.w9_no_closed_occurrences:
        for word, n in relations:
            for args in product(tokens, repeat=n):
                if word in mine or mine & set(args):
                    out.append(Atom("occurs", word, args))
    return out


def what_span_says(body: Body, sp, space_: Space = DEFAULT, engine: str = "both",
                   conventions: Conventions = CONVENTIONS, analysis: Analysis = None,
                   reflexive_sameness: bool = False) -> Says:
    """List what a span says in a body and a space (clause 2.2).

    Under conflict an item is listed when it is derivable in every largest
    agreeing set (clause 1.9).  Bodies with more than 30 element tokens are
    answered `undecided (too large)`.
    """
    if isinstance(sp, str):
        sp = read_span(sp)
    base = dict(span=sp.text(), space=space_.label(), engine="E" if engine == "E" else "S")
    if len(body.element_tokens()) > MOST_ELEMENT_TOKENS:
        return Says(undecided="too large", **base)
    analysis = analysis or Analysis(body, space_, engine, conventions)
    conflict = analysis.conflict
    if analysis._undecided:
        return Says(undecided=analysis._undecided, **base)
    todo = candidates(body, sp, conventions, reflexive_sameness)
    worlds = analysis.worlds
    before = sum(w.unchecked for w in worlds)
    kept = None
    for world in worlds:
        fit = world.value()
        if fit == REFUTED:
            return Says(undecided="assumption refuted: " + ", ".join(space_.names), **base)
        if fit != YES:
            return Says(undecided=fit, **base)
        at_hand = world.uses_only_tokens_at_hand
        atoms = [c for c in todo if isinstance(c, Atom)]
        here = set(world.derivable_among(atoms, check=at_hand))
        for c in todo:
            if isinstance(c, May):
                if may_is_derivable(world, c, conventions):
                    here.add(c)
            elif not isinstance(c, Atom):
                value = world.value(c, at_hand(c))
                if is_undecided(value):
                    return Says(undecided=value, **base)
                if value == DERIVABLE:
                    here.add(c)
        kept = here if kept is None else kept & here
    unchecked = sum(w.unchecked for w in worlds) - before
    items = tuple(c for c in todo if c in kept)
    return Says(items=items, conflict=conflict is not None, candidates=len(todo),
                cross_checked=(engine == "both" and unchecked == 0), unchecked=unchecked, **base)
