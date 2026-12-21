"""Load (ruling 3; section 7.5 of SPEC.md).

3.1  Load belongs to a span in its world, not to the span alone.
3.2  The unit is the independent choice: a part of the span that moves as one
     piece, that the body shows could have been otherwise, and whose change
     forces no other part to change.
3.3  The load of a span as written is the number of its independent choices.
3.4  Two spans say the same when the rules the body states make them hold
     together, whatever the events.
3.5  The load of a span in its world is the smallest load as written among
     the spans that say the same.
3.6  Unless an assumption is named, only rules the records state can make two
     spans say the same.

Counting follows the working conventions W5, W6 and W10 of section 7.1.
They are the assistant's and provisional.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from itertools import combinations, product

from .engine_solver import NO, YES, SolverSession
from .language import (Atom, Body, Number, ReadError, Rule, Span, Universal, form, line,
                       member_tokens, relation_words, span as read_span, span_records)
from .status import CONVENTIONS, Conventions, DEFAULT, Space

BELONGING = ("belongs to", 2)       # the built-in belonging, between two elements
SAMENESS = ("is the same as", 2)    # the built-in sameness, between two elements
MARKS = ("plain", "not", "every", "no")


def _relations(record) -> set:
    """The relations of a record, each with its number of participants (W5)."""
    if isinstance(record, Atom):
        if record.kind == "belongs":
            return {BELONGING}
        if record.kind == "same":
            return {SAMENESS}
        return {(record.relation, len(record.args))}
    if isinstance(record, Universal):
        if record.relation == "":
            return {BELONGING}
        return {(record.relation, 1 + len(record.others))}
    if isinstance(record, Rule):
        out = set()
        for atom in record.conditions + record.conclusions:
            out |= _relations(atom)
        return out
    return set()


def _mark(record):
    """The mark of a record: plain, `not`, `every` or `no` (W5).  Number
    records and rules have none of these four."""
    return record.mark if isinstance(record, (Atom, Universal)) else None


@dataclass(frozen=True)
class Load:
    """A load as written, with the parts that were counted."""
    value: object = None            # the number, or None when undecided
    undecided: str = ""
    elements: tuple = ()            # element tokens counted
    relations: tuple = ()           # relations counted
    marks: tuple = ()               # marks counted
    not_counted: tuple = ()         # parts the body does not show could be otherwise
    value_if_relation_words_also_count_as_elements: object = None

    def text(self) -> str:
        """The load as a number, or `undecided (reason)` (clause 3.3)."""
        return str(self.value) if not self.undecided else f"undecided ({self.undecided})"

    def as_json(self) -> dict:
        # A long list of elements is given by its length only.
        """What a result file records of this load (section 10; clause 3.3)."""
        elements = list(self.elements) if len(self.elements) <= 40 else len(self.elements)
        return {"load_as_written": self.value if not self.undecided else self.text(),
                "elements_counted": elements,
                "relations_counted": [f"{w}/{n}" for w, n in self.relations],
                "marks_counted": list(self.marks),
                "parts_not_counted": list(self.not_counted),
                "load_if_relation_words_also_count_as_elements":
                    self.value_if_relation_words_also_count_as_elements}


def _records_of(body: Body, sp) -> tuple:
    if isinstance(sp, str):
        sp = read_span(sp)
    if isinstance(sp, Span):
        return tuple(dict.fromkeys(span_records(sp, body.relation_map)))
    return tuple(dict.fromkeys(sp))       # already a sequence of records


def load_as_written(body: Body, sp, conventions: Conventions = CONVENTIONS) -> Load:
    """The number of independent choices of a span as written (clause 3.3),
    counted by W5 for spans made of records or record-shaped patterns:

      1. each distinct element token of the span, once however often it
         occurs (W6: occurrences of one token must change together);
      2. each distinct relation of the span, whether a relation word or the
         built-in belonging or sameness, once;
      3. the mark of each record (plain, `not`, `every`, `no`), once for each
         distinct mark, and only if the body has records with another mark.

    A part is counted only if the body shows it could have been otherwise:
    the body has another element token, or another relation with the same
    number of participants.
    """
    try:
        records = _records_of(body, sp)
    except ReadError as why:
        return Load(undecided=f"W5 counts only spans made of records or record-shaped patterns: {why}")
    if any(isinstance(r, (Number, Rule)) for r in records):
        return Load(undecided="W5 does not say how to count a number record or a rule")
    return _count(body, records, conventions)


def _body_inventory(body: Body):
    relations, marks = set(), set()
    for r in body.records:
        relations |= _relations(r)
        if _mark(r) is not None:
            marks.add(_mark(r))
    return set(body.member_tokens()), relations, marks


def _count(body: Body, records, conventions: Conventions) -> Load:
    body_tokens, body_relations, body_marks = _body_inventory(body)
    strict = conventions.w5_count_only_what_could_differ
    elements, relations, marks = set(), set(), set()
    for r in records:
        elements |= member_tokens(r)
        relations |= _relations(r)
        marks.add(_mark(r))

    counted_elements, counted_relations, counted_marks, skipped = [], [], [], []
    for t in sorted(elements):
        if not strict or (body_tokens - {t}):
            counted_elements.append(t)
        else:
            skipped.append(f"element {t}")
    for rel in sorted(relations):
        others = {r for r in body_relations if r[1] == rel[1] and r != rel}
        if not strict or others:
            counted_relations.append(rel)
        else:
            skipped.append(f"relation {rel[0]}/{rel[1]}")
    for m in MARKS:
        if m in marks:
            if not strict or (body_marks - {m}):
                counted_marks.append(m)
            else:
                skipped.append(f"mark {m}")

    value = len(counted_elements) + len(counted_relations) + len(counted_marks)
    # The other reading of W5: a relation word is an element token too (5.1),
    # so it is also counted under point 1.  See QUESTIONS_FOR_OWNER.md.
    words = set()
    for r in records:
        words |= relation_words(r)
    all_tokens = set(body.element_tokens())
    extra = sum(1 for w in words - elements if not strict or (all_tokens - {w}))
    if not conventions.w5_relation_word_counts_once:
        value, extra_value = value + extra, value
    else:
        extra_value = value + extra
    return Load(value=value, elements=tuple(counted_elements), relations=tuple(counted_relations),
                marks=tuple(counted_marks), not_counted=tuple(skipped),
                value_if_relation_words_also_count_as_elements=(
                    extra_value if conventions.w5_relation_word_counts_once else value))


# ----------------------------------------------------------------------------
# Saying the same (clause 3.4; W10)
# ----------------------------------------------------------------------------

SAME = "say the same"
NOT_SAME = "do not say the same"


def rules_of(body: Body, conventions: Conventions = CONVENTIONS) -> tuple:
    """The rules a body states: its records of forms R4 and R7 (W10)."""
    if not conventions.w10_rules_only:
        return body.records
    return tuple(r for r in body.records if form(r) in ("R4", "R7"))


def say_the_same(body: Body, first, second, space_: Space = DEFAULT,
                 conventions: Conventions = CONVENTIONS, session: SolverSession = None) -> str:
    """Whether two spans, each made of records, say the same in a body (3.4).

    By W10: in every structure in which the rules the body states hold (and
    the records of any named assumption), the records of the one all hold
    exactly when the records of the other all hold.  The body's particular
    events play no part.  Decided with engine S.
    """
    a, b = _records_of(body, first), _records_of(body, second)
    session = session or SolverSession(rules_of(body, conventions) + space_.records)
    fit = session.can_fit()
    if fit == NO:
        return "undecided (no structure fits the rules)"
    if fit != YES:
        return fit
    differ = session.can_differ(a, b)
    if differ == NO:
        return SAME
    if differ == YES:
        return NOT_SAME
    return differ


# ----------------------------------------------------------------------------
# Load in its world (clause 3.5)
# ----------------------------------------------------------------------------

@dataclass(frozen=True)
class WorldLoad:
    """The load of a span in its world, as an upper bound (section 7.5)."""
    upper_bound: object = None
    undecided: str = ""
    as_written: object = None
    reached_by: tuple = ()          # a span of smallest load found that says the same
    search: str = ""                # the class searched and how far
    exhaustive_within_class: bool = False

    def as_json(self) -> dict:
        """What a result file records of the load in its world (section 10; clause 3.5)."""
        return {"load_in_its_world_upper_bound":
                    self.upper_bound if not self.undecided else f"undecided ({self.undecided})",
                "load_as_written": self.as_written,
                "reached_by": [line(r) for r in self.reached_by],
                "search": self.search,
                "exhaustive_within_the_class_searched": self.exhaustive_within_class}


def _single_records(body: Body) -> list:
    """Every record of forms R1 to R5 over the tokens and relations of the body."""
    tokens = list(body.member_tokens())
    used = set()
    for r in body.records:
        used |= relation_words(r)
    relations = [(w, n) for w, n in body.relations if w in used]
    out = []
    for x, k in product(tokens, repeat=2):
        out.append(Atom("belongs", "", (x, k)))
        out.append(Atom("belongs", "", (x, k), False))
        if x <= k:
            out.append(Atom("same", "", (x, k)))
            out.append(Atom("same", "", (x, k), False))
        for q in ("every", "no"):
            out.append(Universal(q, x, "", (k,)))
    for word, n in relations:
        for args in product(tokens, repeat=n):
            out.append(Atom("occurs", word, args))
            out.append(Atom("occurs", word, args, False))
            for q in ("every", "no"):
                out.append(Universal(q, args[0], word, args[1:]))
    return out


def load_in_its_world(body: Body, sp, space_: Space = DEFAULT, conventions: Conventions = CONVENTIONS,
                      most_checks: int = 3000) -> WorldLoad:
    """The smallest load as written among spans that say the same (3.5).

    In general this cannot be computed (THEORY.md, section 5).  The search
    goes over spans made of at most as many records as the given span, each
    record of form R1 to R5 over the body's tokens, in order of load as
    written, and stops at the first that says the same.  The result is an
    upper bound; the bound of the search is stated with it.
    """
    try:
        given = _records_of(body, sp)
    except ReadError as why:
        return WorldLoad(undecided=str(why))
    written = load_as_written(body, given, conventions)
    if written.undecided:
        return WorldLoad(undecided=written.undecided)
    singles = _single_records(body)
    spans = [(r,) for r in singles]
    described = f"spans of one record of form R1 to R5 over the body's tokens ({len(singles)} records)"
    complete = len(given) <= 1
    if len(given) >= 2 and len(singles) <= 150:
        spans += list(combinations(singles, 2))
        described = (f"spans of one or two records of form R1 to R5 over the body's tokens "
                     f"({len(singles)} records)")
        complete = len(given) <= 2
    scored = []
    for candidate in spans:
        value = _count(body, candidate, conventions).value
        if value < written.value:
            scored.append((value, tuple(line(r) for r in candidate), candidate))
    scored.sort(key=lambda s: (s[0], s[1]))
    session = SolverSession(rules_of(body, conventions) + space_.records)
    checks = 0
    for value, _, candidate in scored:
        if checks >= most_checks:
            complete = False
            break
        checks += 1
        if say_the_same(body, given, candidate, space_, conventions, session) == SAME:
            return WorldLoad(upper_bound=value, as_written=written.value, reached_by=candidate,
                             search=f"{described}; {checks} spans of smaller load compared",
                             exhaustive_within_class=complete)
    return WorldLoad(upper_bound=written.value, as_written=written.value, reached_by=given,
                     search=f"{described}; {checks} spans of smaller load compared, none says the same",
                     exhaustive_within_class=complete and checks < most_checks)
