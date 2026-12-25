"""Bodies: join, apart and reordering (ruling 9; section 7.8 of SPEC.md).

9.2  Which records make up the body is given with the span.
9.3  Within a body, the same glyphs are the same element wherever they occur.
9.4  Elements of two bodies are distinct until a record joins them.  Taking
     two bodies as one joins what they write alike.  What they write
     differently still needs a record stating that it is the same.

A body is a set of records.  The order of records plays no part.
"""
from __future__ import annotations

import random

from .language import Body, make_body, parse_record
from .symmetry import recode_record


def join(first: Body, second: Body, name: str = "") -> Body:
    """Take two bodies as one: the union of their records.  What they write
    alike is thereby the same element (clauses 9.3 and 9.4)."""
    relations = dict(first.relations)
    for word, n in second.relations:
        if relations.get(word, n) != n:
            raise ValueError(f"relation {word!r} has different numbers of participants in the two bodies")
        relations[word] = n
    return make_body(name or f"join({first.name}, {second.name})", relations,
                     first.records + second.records)


def marked(token: str, body_name: str) -> str:
    """A token marked with the name of its body, so that it is shared with no
    other body."""
    return f"{token}@{body_name}"


def _marking(body: Body) -> dict:
    tokens = set(body.element_tokens()) | {w for w, _ in body.relations}
    return {t: marked(t, body.name) for t in tokens}


def apart(first: Body, second: Body, joining=(), name: str = "") -> Body:
    """Keep two bodies as two: every element token of each, relation words
    included, is marked with the name of its body, so that nothing is shared
    (clause 9.4).  `joining` are lines of form R5 between tokens of the two,
    written with the marked tokens; they are added as joining records."""
    if first.name == second.name:
        raise ValueError("the two bodies need different names to be kept apart")
    relations, records = {}, []
    for body in (first, second):
        m = _marking(body)
        relations.update({m[w]: n for w, n in body.relations})
        records += [recode_record(r, m) for r in body.records]
    records += [parse_record(l, relations) for l in joining]
    return make_body(name or f"apart({first.name}, {second.name})", relations, records)


def reorder(body: Body, seed: int) -> Body:
    """The same body with its records in another order.  No result may
    change (section 7.8)."""
    records = list(body.records)
    random.Random(seed).shuffle(records)
    return make_body(body.name, dict(body.relations), records, body.sha256, body.added)
