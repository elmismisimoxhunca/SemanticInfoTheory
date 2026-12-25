"""Part A: the cases of section 9 of SPEC.md, each with its expected answer.

The tests in `tests/` and the script `run_part_a.py` both read this list, so
that a case is written down once.  "Expected" is the answer from the decided
tables of `meaning_theory/RULINGS.md`, as section 9 gives it.  An expected
answer is never changed to make a test pass (hard rule 3): where the program
disagrees, the case carries a pointer into DISCREPANCIES.md.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from functools import lru_cache
from itertools import combinations

from l1 import BODIES
from l1.language import read_body
from l1.status import (Analysis, CONVENTIONS, Conventions, DEFAULT, Space, distinct_names,
                       load_assumption)

CASES = []


@dataclass
class Case:
    """One case of Part A (section 9 of SPEC.md)."""
    id: str                    # unique, e.g. "9.1 luna: Luna barks"
    section: str               # section of SPEC.md, e.g. "9.1"
    ruling: int                # the ruling the case belongs to
    body: str                  # the body, with any records added or removed
    space: object              # "default" or a list of named assumptions
    question: str              # the item, span or other thing asked
    expected: object           # the expected answer; None when the spec asks only for a report
    compute: object            # function (conventions) -> dict with key "answer"
    source: str = "SPEC section 9"     # where the expected answer comes from
    table_row: str = ""        # the row of a decided table this case answers, if any
    predicted: str = ""        # the text of a "Predicted" of SPEC.md this case tests, if any
    discrepancy: str = ""      # pointer into DISCREPANCIES.md, when the case is written up there
    fails: bool = False        # the program's answer differs from `expected`; the test is kept
                               # and marked as an expected failure (hard rule 3)
    supplementary: bool = False    # not in section 9; added to answer a row of a decided table
    kind: str = "status"       # status | may | conflict | says | load | same | threshold | symmetry | reader

    def run(self, conventions: Conventions = CONVENTIONS) -> dict:
        """Compute the program's answer and compare it with the expected one (hard rule 3)."""
        out = self.compute(conventions)
        out["agrees"] = None if self.expected is None else (out["answer"] == self.expected)
        return out


def add(**fields) -> Case:
    """Add a case to the list of Part A."""
    c = Case(**fields)
    if any(c.id == other.id for other in CASES):
        raise ValueError(f"case id used twice: {c.id}")
    CASES.append(c)
    return c


def cases(ruling=None, section=None) -> list:
    """The cases of one ruling or of one section of SPEC.md."""
    return [c for c in CASES
            if (ruling is None or c.ruling == ruling) and (section is None or c.section == section)]


# ----------------------------------------------------------------------------
# Bodies, spaces and analyses, built once
# ----------------------------------------------------------------------------

@lru_cache(maxsize=None)
def body(name: str, add_lines: tuple = (), remove_lines: tuple = (), relations: str = ""):
    """A body of section 9, with records added or taken out in memory."""
    b = read_body(BODIES / f"{name}.txt")
    if remove_lines:
        b = b.without([b.record(l) for l in remove_lines])
    if add_lines:
        b = b.with_lines(add_lines, relations)
    return b


def describe(name: str, add_lines=(), remove_lines=()) -> str:
    """How a body with records added or taken out is named in a result (section 10)."""
    text = name
    if remove_lines:
        text += " without [" + " ".join(remove_lines) + "]"
    if add_lines:
        text += " with [" + " ".join(add_lines) + "]"
    return text


RESIDENTS = tuple(f"n{k}" for k in range(1, 9))
HOUSES = tuple(f"h{k}" for k in range(1, 9))


def assumption_for(b, name: str):
    """The named assumption `name`, written for the body `b` where it is
    generated per body (section 6.3)."""
    if name == "distinct_names":
        return distinct_names(b)
    if name == "distinct_names_except_first_person":
        tokens = tuple(t for t in b.member_tokens() if t not in ("I", "myhouse"))
        return load_assumption(name, tokens=tokens)
    if name == "i_is_a_resident":
        return load_assumption(name, subject="I", candidates=RESIDENTS)
    if name == "myhouse_is_a_house":
        return load_assumption(name, subject="myhouse", candidates=HOUSES)
    if name == "nothing_belongs_to":
        raise ValueError("use nothing_belongs_to(tokens)")
    return load_assumption(name)


@lru_cache(maxsize=None)
def analysis(b, names: tuple = (), conventions: Conventions = CONVENTIONS, engine: str = "both"):
    """The analysis of a body in a space, made once (sections 6.2 to 6.4)."""
    space_ = Space(tuple(assumption_for(b, n) for n in names))
    return Analysis(b, space_, engine, conventions)


def space_label(names) -> object:
    """How a result names its space (section 6.3)."""
    return "default" if not names else list(names)


# ----------------------------------------------------------------------------
# Kinds of case
# ----------------------------------------------------------------------------

def status_case(section, ruling, name, item, expected, *, add_lines=(), remove_lines=(),
                relations="", space=(), **more):
    """The status of one item in one body and one space."""
    add_lines, remove_lines, space = tuple(add_lines), tuple(remove_lines), tuple(space)

    def compute(conventions):
        b = body(name, add_lines, remove_lines, relations)
        result = analysis(b, space, conventions).status(b.item(item))
        out = result.as_json()
        out["answer"] = result.text()
        return out

    label = describe(name, add_lines, remove_lines)
    suffix = "" if not space else " under " + "+".join(space)
    more.setdefault("kind", "may" if item.startswith("may ") else "status")
    return add(id=f"{section} {label}: {item}{suffix}", section=section, ruling=ruling, body=label,
               space=space_label(space), question=item, expected=expected, compute=compute, **more)


def conflict_case(section, ruling, name, expected, *, add_lines=(), relations="", **more):
    """Whether a body is in conflict, with its largest agreeing sets (clause 1.9)."""
    add_lines = tuple(add_lines)

    def compute(conventions):
        b = body(name, add_lines, (), relations)
        conflict = analysis(b, (), conventions).conflict
        out = {"answer": "conflict" if conflict is not None else "no conflict",
               "engine": "S", "cross_checked": True, "space": "default"}
        if conflict is not None:
            out.update(conflict.as_json())
        return out

    label = describe(name, add_lines)
    return add(id=f"{section} {label}: conflict?", section=section, ruling=ruling, body=label,
               space="default", question="is the body in conflict?", expected=expected,
               compute=compute, kind="conflict", **more)


def smallest_combinations(name, item, candidates, conventions):
    """Every smallest combination of the candidate assumptions under which the
    item becomes derivable, with what each combination gives."""
    b = body(name)
    outcome = {}
    for size in range(len(candidates) + 1):
        for combo in combinations(candidates, size):
            outcome[combo] = analysis(b, combo, conventions, "S").status(b.item(item)).text()
    derivable = [c for c, v in outcome.items() if v == "derivable"]
    smallest = [c for c in derivable if not any(set(d) < set(c) for d in derivable)]
    return outcome, sorted(smallest, key=lambda c: (len(c), c))


# ----------------------------------------------------------------------------
# 9.1 Ruling 1 (statuses and conflict; may-items are added further down)
# ----------------------------------------------------------------------------

T1 = "ruling 1, first table"
status_case("9.1", 1, "luna", "Luna barks", "independent", table_row=f"{T1}: Luna barks")
status_case("9.1", 1, "luna", "every dog barks", "independent", table_row=f"{T1}: Every dog barks")
status_case("9.1", 1, "luna", "Luna barks", "derivable", add_lines=["Luna barks ."],
            source="SPEC section 9.1 (clause 5.1: a new record settles it)")

GENOVEVA_RULES = ("if ?p firstseen ?y and ?p firstseen ?z then ?y is the same as ?z .",
                  "y1697 is not the same as y1781 .")
TG = "ruling 1, table for clause 1.9 (Genoveva)"
conflict_case("9.1", 1, "genoveva", "no conflict",
              source="SPEC section 9.1, prediction",
              predicted="genoveva, as written, is not in conflict in the default space, because no "
                        "record states that a first sighting is unique or that the two years are two")
conflict_case("9.1", 1, "genoveva", "conflict", add_lines=GENOVEVA_RULES,
              discrepancy="D2 (presentation only: the decided table lists three records, the conflict needs five)")
status_case("9.1", 1, "genoveva", "there are at least 1 planet", "derivable", add_lines=GENOVEVA_RULES,
            table_row=f"{TG}: There is such a planet")
status_case("9.1", 1, "genoveva", "P1 firstseen y1697", "independent", add_lines=GENOVEVA_RULES,
            table_row=f"{TG}: First seen in 1697")
status_case("9.1", 1, "genoveva", "P2 firstseen y1781", "independent", add_lines=GENOVEVA_RULES,
            table_row=f"{TG}: First seen in 1781")
status_case("9.1", 1, "genoveva", "P1 is the same as P2", "independent", add_lines=GENOVEVA_RULES,
            table_row=f"{TG}: The two planets are one || ruling 6 table: The two planets in the case of Genoveva")


# ----------------------------------------------------------------------------
# 9.4 Rulings 4, 5 and 6 (statuses; symmetries are added further down)
# ----------------------------------------------------------------------------

T5 = "ruling 5 table"
T6 = "ruling 6 table"
for k in range(1, 9):
    status_case("9.4", 5, "ring", f"I is the same as n{k}", "independent",
                table_row=f"{T5}: The symmetric world of E1 (whom \"I\" names)" if k == 1 else "")
status_case("9.4", 5, "ring", "I is the same as n3", "derivable", add_lines=["I is the same as n3 ."],
            source="SPEC section 9.4 (clause 5.4: a record that states whom \"I\" names)")

HOUSE_RECORDS = tuple(f"h{k} belongs to house ." for k in range(1, 9))
EIGHT = ("\"there are at least 8 house\" is independent in the default space and derivable under "
         "distinct_names; the table under ruling 6 says \"eight\"")
status_case("9.4", 6, "ring", "there are at least 8 house", "derivable", add_lines=HOUSE_RECORDS,
            source="decided table under ruling 6 (\"Eight\")",
            table_row=f"{T6}: The eight positions of the symmetric world in E1",
            predicted=EIGHT, discrepancy="D3", fails=True)
status_case("9.4", 6, "ring", "there are at least 8 house", "derivable", add_lines=HOUSE_RECORDS,
            space=["distinct_names"], source="SPEC section 9.4, prediction", predicted=EIGHT)

status_case("9.4", 5, "ring_red", "I is the same as n3", "independent",
            source="SPEC section 9.4, prediction",
            predicted="in ring_red, \"I is the same as n3\" is independent in the default space")

RING_RED_CANDIDATES = ("distinct_names", "i_lives_in_one_house", "one_resident_each",
                       "one_colour_each", "i_is_a_resident", "myhouse_is_a_house")
RING_RED_PREDICTED = [
    ("distinct_names", "i_is_a_resident", "i_lives_in_one_house", "one_colour_each"),
    ("distinct_names", "myhouse_is_a_house", "one_colour_each", "one_resident_each"),
]


def _ring_red_search(candidates):
    def compute(conventions):
        outcome, smallest = smallest_combinations("ring_red", "I is the same as n3", candidates, conventions)
        refuted = sorted(c for c, v in outcome.items() if "assumption refuted" in v)
        smallest_refuted = [c for c in refuted if not any(set(d) < set(c) for d in refuted)]
        return {
            "answer": sorted(tuple(sorted(c)) for c in smallest),
            "engine": "S", "cross_checked": False, "space": "each combination of the candidates",
            "combinations_tried": len(outcome),
            "derivable_under": [list(c) for c, v in outcome.items() if v == "derivable"],
            "excluded_under": [list(c) for c, v in outcome.items() if v == "excluded"],
            "smallest_refuted_combinations": [list(c) for c in smallest_refuted],
        }
    return compute


add(id="9.4 ring_red: smallest combinations of the six candidate assumptions",
    section="9.4", ruling=5, body="ring_red", space="each combination of the six candidates",
    question="every smallest combination under which \"I is the same as n3\" is derivable",
    expected=sorted(RING_RED_PREDICTED), compute=_ring_red_search(RING_RED_CANDIDATES),
    source="SPEC section 9.4, prediction",
    predicted="two smallest combinations make \"I is the same as n3\" derivable in ring_red: "
              "(distinct_names, one_colour_each, myhouse_is_a_house, one_resident_each) and "
              "(distinct_names, one_colour_each, i_is_a_resident, i_lives_in_one_house)",
    discrepancy="D4", fails=True)

RING_RED_VARIANT = ("distinct_names_except_first_person",) + RING_RED_CANDIDATES[1:]
add(id="9.4 ring_red: smallest combinations, with distinct_names leaving out I and myhouse",
    section="9.4", ruling=5, body="ring_red",
    space="each combination of the candidates, distinct_names replaced by distinct_names_except_first_person",
    question="every smallest combination under which \"I is the same as n3\" is derivable",
    expected=sorted(tuple(sorted("distinct_names_except_first_person" if n == "distinct_names" else n
                                 for n in combo)) for combo in RING_RED_PREDICTED),
    compute=_ring_red_search(RING_RED_VARIANT),
    source="the prediction of SPEC section 9.4, read with a weaker assumption (see D4)",
    supplementary=True)

status_case("9.4", 5, "ana_ben_stated", "I is the same as Ana", "derivable",
            table_row=f"{T5}: \"Ana lives in house 1. Ben lives in house 2. I am Ana.\"")
status_case("9.4", 5, "ana_ben_tea", "I is the same as Ana", "independent",
            table_row=f"{T5}: \"Ana lives in house 1, which is red. Ben lives in house 2, which is white. I like tea.\"")
status_case("9.4", 5, "ana_ben_tea", "I is the same as Ben", "independent")
status_case("9.4", 5, "ana_ben_uneven", "I is the same as Ana", "independent")
status_case("9.4", 5, "ana_ben_uneven", "I is the same as Ben", "independent")

status_case("9.4", 6, "two_gods", "g1 is the same as g2", "excluded",
            table_row=f"{T6}: Two gods, each on a mountain the other is not on (they are two)")
status_case("9.4", 5, "two_gods", "I is the same as g1", "independent",
            table_row=f"{T5}: Two gods, each unable to tell which of the two he is")
status_case("9.4", 5, "two_gods", "I is the same as g2", "independent")

status_case("9.4", 6, "luna", "there are at least 1 dog", "derivable")
status_case("9.4", 6, "luna", "there are at least 2 dog", "independent")
status_case("9.4", 6, "luna", "there are at least 2 dog", "derivable", space=["distinct_names"])
status_case("9.4", 6, "luna", "there are at least 5 dog", "independent")
status_case("9.4", 6, "luna", "there are at least 5 dog", "independent", space=["distinct_names"])
status_case("9.4", 6, "luna", "there are at least 2 dog", "derivable",
            add_lines=["there are at least 2 dog ."],
            table_row=f"{T6}: \"Two dogs came in.\" (the record states the number)")


def _rex_barks(conventions):
    from l1.language import read_body_text
    b = read_body_text("#relations barks/1\nRex belongs to dog .\nRex barks .\n", "rex_barks")
    a = Analysis(b, DEFAULT, "both", conventions)
    more = a.status(b.item("there are at least 2 dog"))
    one = a.status(b.item("there are at most 1 dog"))
    answer = "independent" if more.value == one.value == "independent" else [more.text(), one.text()]
    return {"answer": answer, "engine": "S", "cross_checked": more.cross_checked and one.cross_checked,
            "space": "default", "there are at least 2 dog": more.text(), "there are at most 1 dog": one.text()}


add(id="9.4 rex_barks: how many dogs there are that the records never mention", section="9.4", ruling=6,
    body="[Rex belongs to dog . Rex barks .]", space="default",
    question="there are at least 2 dog; there are at most 1 dog",
    expected="independent", compute=_rex_barks, source="decided table under ruling 6", supplementary=True,
    table_row=f"{T6}: \"Rex is a dog. Rex barks.\" How many dogs there are that the records never mention")


# ----------------------------------------------------------------------------
# 9.7 Ruling 9 (statuses and conflict; may-items, join and apart further down)
# ----------------------------------------------------------------------------

T9 = "ruling 9 table"
conflict_case("9.7", 9, "fable", "conflict",
              table_row=f"{T9}: A fable in which a dog talks and a zoology that states that no dog talks (two worlds)")
conflict_case("9.7", 9, "bite_not", "no conflict",
              table_row=f"{T9}: Dogs that bite and dogs that do not, in one body (no conflict)")
status_case("9.7", 9, "bite_not", "every dog bit Bill", "independent",
            table_row=f"{T9}: Dogs that bite and dogs that do not (\"every dog bites\" was never derivable)")
status_case("9.7", 9, "rex_merged", "Rex bornin Chillan", "derivable",
            table_row=f"{T9}: Two dogs both written \"Rex\" (one element with both histories)")
status_case("9.7", 9, "rex_merged", "Rex diedin Lima", "derivable")
status_case("9.7", 9, "rex_apart", "d1 diedin Lima", "independent",
            table_row=f"{T9}: Two dogs both written \"Rex\" (unless a record states that they are two)")
status_case("9.7", 9, "rex_apart", "d1 is the same as d2", "excluded")


# ----------------------------------------------------------------------------
# 9.1 Ruling 1: may-items
# ----------------------------------------------------------------------------

status_case("9.1", 1, "luna", "may dog barks", "derivable", table_row=f"{T1}: A dog can bark")
status_case("9.1", 1, "luna", "may Luna barks", "derivable",
            table_row=f"{T1}: Luna could bark (witnessed by Rex)")
status_case("9.1", 1, "luna", "may Luna flies", "not_content",
            table_row=f"{T1}: Luna could fly (no witness)")
status_case("9.1", 1, "luna", "may Zed barks", "derivable", add_lines=["Zed belongs to dog ."],
            table_row=f"{T1}: Every dog may bark, a dog the records never mention included")
status_case("9.1", 1, "luna", "may Tom barks", "derivable",
            add_lines=["Rex belongs to animal .", "Tom belongs to cat .", "Tom belongs to animal ."],
            table_row=f"{T1}: Tom, a cat and an animal, could bark")


# ----------------------------------------------------------------------------
# 9.5 Ruling 7
# ----------------------------------------------------------------------------

T7 = "ruling 7, table for clause 7.3"
status_case("9.5", 7, "bite", "may dog bit man", "derivable", table_row=f"{T7}: A dog can bite a man")
status_case("9.5", 7, "bite", "may dog bit *", "derivable", table_row=f"{T7}: A dog can bite")
status_case("9.5", 7, "bite", "may * bit man", "derivable", table_row=f"{T7}: A man can be bitten")
status_case("9.5", 7, "bite", "may Fido bit Tom", "derivable", table_row=f"{T7}: Fido could bite Tom")
status_case("9.5", 7, "bite", "may man bit dog", "not_content", table_row=f"{T7}: A man can bite a dog")
ANIMALS = tuple(f"{x} belongs to animal ." for x in ("Rex", "Fido", "Bill", "Tom"))
status_case("9.5", 7, "bite", "may Bill bit Rex", "derivable", add_lines=ANIMALS,
            table_row=f"{T7}: Bill could bite Rex, if the records also call all four animals")
status_case("9.5", 7, "mother", "may Ana motherof Ana", "derivable",
            table_row="ruling 7, weak possibilities: Ana could be the mother of Ana")


def _kind_pairs(name, conventions):
    """The derivable may-items of `bit` with a kind in both places."""
    b = body(name)
    a = analysis(b, (), conventions)
    kinds = sorted({r.args[1] for r in b.records if getattr(r, "kind", "") == "belongs"})
    return sorted(f"may {k} bit {j}" for k in kinds for j in kinds
                  if a.status(b.item(f"may {k} bit {j}")).value == "derivable")


def _pairing(conventions):
    one, two = _kind_pairs("pairing_1", conventions), _kind_pairs("pairing_2", conventions)
    return {"answer": "differ" if one != two else "the same", "engine": "S", "cross_checked": False,
            "space": "default", "pairing_1": one, "pairing_2": two}


add(kind="may", id="9.5 pairing_1 and pairing_2: derivable may-items with kinds in both places",
    section="9.5", ruling=7, body="pairing_1, pairing_2", space="default",
    question="do the two sets of derivable may-items with kinds in both places differ?",
    expected="differ", compute=_pairing,
    table_row="ruling 7, text under the table for clause 7.3: two bodies that differ only in who does what to whom stay different")


def _reader_case(conventions):
    from l1.language import NotAnItem, Rule, parse_item, parse_record
    relations = {"livesin": 2}
    text = "if Rex is the same as Rex then Rex belongs to dog or Bill livesin Chillan ."
    as_record = isinstance(parse_record(text, relations), Rule)
    try:
        parse_item(text, relations)
        as_item = True
    except NotAnItem:
        as_item = False
    answer = "accepted as a record, refused as an item" if as_record and not as_item else "otherwise"
    return {"answer": answer, "engine": "reader", "cross_checked": False, "space": "default"}


add(kind="reader", id="9.5 reader: a rule of form R7 is a record and not an item", section="9.5", ruling=7,
    body="(none)", space="default",
    question="\"Rex is a dog or Bill lives in Chillan\", written as a rule of form R7",
    expected="accepted as a record, refused as an item", compute=_reader_case,
    table_row="ruling 7, table for clause 7.1: \"Rex is a dog or Bill lives in Chillan\" is not an item")


def _item_case(text, relations):
    def compute(conventions):
        from l1.language import ReadError, parse_item
        try:
            parse_item(text, relations)
            answer = "an item"
        except ReadError:
            answer = "not an item"
        return {"answer": answer, "engine": "reader", "cross_checked": False, "space": "default"}
    return compute


for row, text in [("\"Rex is a dog\"", "Rex belongs to dog"), ("\"Rex bit Bill\"", "Rex bit Bill"),
                  ("\"A dog can bite a man\"", "may dog bit man"), ("\"Every dog barks\"", "every dog barks"),
                  ("\"The two planets are one\"", "P1 is the same as P2")]:
    add(kind="reader", id=f"9.5 reader: {text} is an item", section="9.5", ruling=7, body="(none)", space="default",
        question=text, expected="an item", compute=_item_case(text, {"bit": 2, "barks": 1}),
        source="decided table under ruling 7", supplementary=True,
        table_row=f"ruling 7, table for clause 7.1: {row} is an item")


# ----------------------------------------------------------------------------
# 9.7 Ruling 9: may-items
# ----------------------------------------------------------------------------

status_case("9.7", 9, "fable", "may dog talks", "independent",
            table_row=f"{T9}: A fable and a zoology in one body (\"A dog can talk\" is independent)")
status_case("9.7", 9, "fable", "may dog talks", "derivable", remove_lines=["no dog talks ."],
            source="decided table under ruling 9", supplementary=True,
            table_row=f"{T9}: The same fable taken up on its own (in it a dog can talk)")
status_case("9.7", 9, "bite_not", "may dog bit man", "derivable")
status_case("9.7", 9, "bite_not", "may Fido bit Tom", "excluded", discrepancy="D1", fails=True)
status_case("9.7", 9, "bite_not", "may Fido bit Tom", "excluded",
            space=["fido_and_tom_have_no_members"],
            source="the expected answer of SPEC section 9.7, under an assumption that makes the program agree (see D1)",
            supplementary=True)


# ----------------------------------------------------------------------------
# 9.2 Ruling 2: what a span says
# ----------------------------------------------------------------------------

@lru_cache(maxsize=None)
def says(name: str, span_text: str, names: tuple = (), conventions: Conventions = CONVENTIONS):
    """What a span says in a body, computed once (clause 2.2)."""
    from l1.span import what_span_says
    b = body(name)
    a = analysis(b, names, conventions)
    return what_span_says(b, span_text, a.space, "both", conventions, analysis=a)


def says_case(section, ruling, name, span_text, item, expected, **more):
    """Whether one item is among what a span says."""
    def compute(conventions):
        result = says(name, span_text, (), conventions)
        out = result.as_json()
        del out["says"]
        out["answer"] = ("undecided" if result.undecided
                         else "said" if result.contains(item) else "not said")
        return out

    return add(id=f"{section} {name}, span \"{span_text}\": {item}", section=section, ruling=ruling,
               body=name, space="default", question=f"is \"{item}\" among what the span \"{span_text}\" says?",
               expected=expected, compute=compute, kind="says", **more)


T2 = "ruling 2 table"
says_case("9.2", 2, "rex_chillan", "dog bit man", "Rex belongs to dog", "said",
          table_row=f"{T2}: Rex belongs to the class dog")
says_case("9.2", 2, "rex_chillan", "dog bit man", "m1 belongs to man", "said")
says_case("9.2", 2, "rex_chillan", "dog bit man", "may dog bit *", "said",
          table_row=f"{T2}: A dog can be the agent of biting")
says_case("9.2", 2, "rex_chillan", "dog bit man", "may * bit *", "said",
          table_row="THEORY.md section 4, worked example: Biting takes a patient")
says_case("9.2", 2, "rex_chillan", "dog bit man", "may dog bit man", "said",
          table_row="THEORY.md section 4, worked example: a dog can bite a man (since ruling 7)")
says_case("9.2", 2, "rex_chillan", "dog bit man", "may man called propername", "said",
          table_row=f"{T2}: A man can bear a proper name")


def _nothing_about_chillan(conventions):
    result = says("rex_chillan", "dog bit man", (), conventions)
    out = result.as_json()
    with_chillan = [t for t in result.texts if "Chillan" in t.split()]
    out["answer"] = "undecided" if result.undecided else ("none" if not with_chillan else with_chillan)
    return out


add(kind="says", id="9.2 rex_chillan, span \"dog bit man\": items in which Chillan takes part", section="9.2",
    ruling=2, body="rex_chillan", space="default",
    question="which items among what the span \"dog bit man\" says have Chillan taking part?",
    expected="none", compute=_nothing_about_chillan,
    table_row=f"{T2}: Anything about Chillan")
says_case("9.2", 2, "flying", "dog", "may dog flies", "said",
          table_row="ruling 2, a consequence to keep in view: \"a dog could fly\" is among what the span \"the dog\" says")


# ----------------------------------------------------------------------------
# 9.3 Ruling 3: load and saying the same
# ----------------------------------------------------------------------------

T3 = "ruling 3 table"


def _loads_case(name, first, second):
    def compute(conventions):
        from l1.load import load_as_written
        b = body(name)
        one, two = load_as_written(b, first, conventions), load_as_written(b, second, conventions)
        if one.undecided or two.undecided:
            answer = "undecided"
        else:
            answer = "equal" if one.value == two.value else "not equal"
        return {"answer": answer, "engine": "count (W5)", "cross_checked": False, "space": "default",
                "first": one.as_json(), "second": two.as_json()}
    return compute


add(kind="load", id="9.3 rex_chillan: load as written of \"Rex bit m1\" and of \"dog bit man\"", section="9.3",
    ruling=3, body="rex_chillan", space="default",
    question="load as written of the span \"Rex bit m1\" and of the span \"dog bit man\"",
    expected="equal", compute=_loads_case("rex_chillan", "Rex bit m1", "dog bit man"),
    table_row=f"{T3}: \"Rex bit the man\" and \"the dog bit the man\" (same load)")
add(kind="load", id="9.3 rex_chillan: load as written of a span and of the same span written twice", section="9.3",
    ruling=3, body="rex_chillan", space="default",
    question="load as written of \"Rex bit m1 .\" and of \"Rex bit m1 . Rex bit m1 .\"",
    expected="equal", compute=_loads_case("rex_chillan", "Rex bit m1 .", "Rex bit m1 . Rex bit m1 ."),
    table_row=f"{T3}: A sentence said twice (the same as said once)")


def same_case(name, first, second, expected, *, add_lines=(), space=(), **more):
    """Whether two spans say the same in a body and a space (clause 3.4)."""
    add_lines, space = tuple(add_lines), tuple(space)

    def compute(conventions):
        from l1.load import say_the_same
        b = body(name, add_lines)
        space_ = Space(tuple(assumption_for(b, n) for n in space))
        return {"answer": say_the_same(b, first, second, space_, conventions), "engine": "S",
                "cross_checked": False, "space": space_label(space)}

    label = describe(name, add_lines)
    suffix = "" if not space else " under " + "+".join(space)
    return add(id=f"9.3 {label}: \"{first}\" and \"{second}\"{suffix}", section="9.3", ruling=3,
               body=label, space=space_label(space),
               question=f"do the spans \"{first}\" and \"{second}\" say the same?",
               expected=expected, compute=compute, kind="same", **more)


WIFE_RULES = ("if ?x wifeof ?y then ?y husbandof ?x .", "if ?y husbandof ?x then ?x wifeof ?y .")
same_case("rex_chillan", "Rex belongs to dog .", "Bill livesin Chillan .", "do not say the same",
          table_row=f"{T3}: \"Rex is a dog\" and \"Bill lives in Chillan\" (not by clause 3.4)")
same_case("wife", "Adaly wifeof I .", "I husbandof Adaly .", "do not say the same",
          table_row=f"{T3}: \"Adaly Arcia is my wife\" and \"I am Adaly Arcia's husband\" (default space)")
same_case("wife", "Adaly wifeof I .", "I husbandof Adaly .", "say the same", space=["wife_husband"],
          table_row=f"{T3}: \"Adaly Arcia is my wife\" and \"I am Adaly Arcia's husband\" (under a named assumption)")
same_case("wife", "Adaly wifeof I .", "I husbandof Adaly .", "say the same", add_lines=WIFE_RULES)

# Rows of the decided tables that L1 cannot express.  They are listed in the
# report as out of scope, as section 9 of SPEC.md asks.
OUT_OF_SCOPE = [
    (f"{T3}: \"There is no largest prime\" and \"the primes are infinite\", in a body that states arithmetic",
     "needs arithmetic, which L1 does not have"),
    ("ruling 3, text under the table: the six independent choices of \"Adaly Arcia is my wife and I love her very much\"",
     "needs English; L1 has no force, affect or modifiers"),
    ("ruling 6 table: 1 and -1 among the integers under addition",
     "a statement about a structure, not about a body"),
    ("ruling 4 table: \"Any learner that extracts structure from the same records arrives at the same structure\"",
     "a claim of the experimental programme (clause 4.3); nothing to compute from a body"),
    ("ruling 9 table: A fable inside a larger corpus (not a separate body; its title is a record like any other)",
     "about which records are given as the body (clause 9.2); nothing to compute once the body is given"),
]


# ----------------------------------------------------------------------------
# 9.6 Ruling 8: the threshold, on a small world on the pattern of E19
# ----------------------------------------------------------------------------

T8 = "ruling 8 table"
# Withheld entity -> the rc mark of the worked entity with the same combination.
MINI_WITHHELD = {"e5": "c0", "e6": "c1", "e7": "c1", "e8": "c0"}
MINI_WORKED = ("e1 has rc c0 .", "e2 has rc c1 .", "e3 has rc c1 .", "e4 has rc c0 .")
MINI_CLASS = tuple(f"{e} has rc {c}" for e in MINI_WITHHELD for c in ("c0", "c1"))

for entity, mark in MINI_WITHHELD.items():
    other = "c1" if mark == "c0" else "c0"
    status_case("9.6", 8, "mini_e19", f"{entity} has rc {mark}", "independent")
    status_case("9.6", 8, "mini_e19", f"{entity} has rc {other}", "independent")
    status_case("9.6", 8, "mini_e19", f"{entity} has rc {mark}", "derivable", space=["rule_family"],
                table_row="ruling 1, first table: The fresh entity's property in E19 (on the small world mini_e19)"
                if entity == "e5" else "")
    status_case("9.6", 8, "mini_e19", f"{entity} has rc {other}", None, space=["rule_family"],
                source="not given in SPEC section 9.6; reported only", supplementary=True)
status_case("9.6", 8, "mini_e19", "e5 has rc c0", "independent", remove_lines=["e1 has rc c0 ."],
            space=["rule_family"])
status_case("9.6", 8, "mini_e19", "e6 has rc c1", "derivable", remove_lines=["e1 has rc c0 ."],
            space=["rule_family"], source="SPEC section 9.6 (the other combinations are untouched)",
            supplementary=True)


def threshold_case(label, expected, *, pool_lines, space=(), given_without=None, items=MINI_CLASS,
                   name="mini_e19", **more):
    """A threshold of the class of withheld items, relative to a pool (clause 8.1)."""
    space = tuple(space)

    def compute(conventions):
        from l1.threshold import threshold
        b = body(name)
        pool = [b.record(l) for l in pool_lines]
        out_of_given = [b.record(l) for l in (given_without if given_without is not None else pool_lines)]
        given = [r for r in b.records if r not in out_of_given]
        space_ = Space(tuple(assumption_for(b, n) for n in space))
        result = threshold(pool, [b.item(i) for i in items], space_, given, b.relations, conventions)
        out = result.as_json()
        if result.undecided:
            out["answer"] = "undecided"
        elif result.settles:
            out["answer"] = sorted(line_ for line_ in out["subset"]["lines"])
        else:
            out["answer"] = "no subset of the pool settles the class"
        out.update(engine="S", cross_checked=False, space=space_label(space))
        return out

    suffix = "" if not space else " under " + "+".join(space)
    return add(id=f"9.6 {name}: threshold, {label}{suffix}", section="9.6", ruling=8, body=name,
               space=space_label(space),
               question=f"threshold of the class of withheld items; pool: {label}",
               expected=expected, compute=compute, kind="threshold", **more)


threshold_case("pool = the four worked rc records", sorted(MINI_WORKED), pool_lines=MINI_WORKED,
               space=["rule_family"],
               table_row=f"{T8}: The named assumption of E19 (four worked examples, one for each combination)")
for left_out in MINI_WORKED:
    threshold_case(f"pool = the worked rc records without [{left_out}]",
                   "no subset of the pool settles the class",
                   pool_lines=[l for l in MINI_WORKED if l != left_out], given_without=MINI_WORKED,
                   space=["rule_family"])
threshold_case("pool = the four worked rc records", "no subset of the pool settles the class",
               pool_lines=MINI_WORKED,
               table_row=f"{T8}: The default space (no law joins one entity's property to another's)")

MINI_OUTRIGHT = tuple(l for e, c in MINI_WITHHELD.items()
                      for l in (f"{e} has rc {c} .", f"not {e} has rc {'c1' if c == 'c0' else 'c0'} ."))


def _stated_outright(conventions):
    from l1.threshold import threshold
    b = body("mini_e19")
    pool = [b.record(l) for l in MINI_OUTRIGHT]
    result = threshold(pool, [b.item(i) for i in MINI_CLASS], DEFAULT, b.records, b.relations, conventions)
    out = result.as_json()
    out["answer"] = (sorted(out["subset"]["lines"]) if result.settles
                     else "no subset of the pool settles the class")
    out.update(engine="S", cross_checked=False, space="default")
    return out


add(kind="threshold", id="9.6 mini_e19: threshold in the default space, pool = every withheld item stated outright",
    section="9.6", ruling=8, body="mini_e19", space="default",
    question="threshold of the class of withheld items; pool: each withheld mark stated, and the other mark denied",
    expected=sorted(MINI_OUTRIGHT), compute=_stated_outright,
    source="decided table under ruling 8", supplementary=True,
    table_row=f"{T8}: The default space (every such item stated outright)")

FIFTH = ("e9 belongs to k9 .", "k9 has ra a0 .", "k9 has rb b0 .", "e9 has rc c1 .")


def _refuted(conventions):
    b = body("mini_e19", FIFTH)
    result = analysis(b, ("rule_family",), conventions).fits_space()
    out = result.as_json()
    out["answer"] = "assumption refuted" if result.assumption_refuted else result.text()
    in_default = analysis(b, (), conventions).fits_space()
    out["in_the_default_space"] = "no conflict" if in_default.value == "fits" else in_default.text()
    return out


add(id="9.6 mini_e19 with a fifth worked entity: rule_family", section="9.6", ruling=8,
    body=describe("mini_e19", FIFTH), space=["rule_family"],
    question="does some structure of the space under rule_family fit the body?",
    expected="assumption refuted", compute=_refuted)


# ----------------------------------------------------------------------------
# 9.4 Rulings 4, 5 and 6: symmetries, counterparts, anchors, grades
# ----------------------------------------------------------------------------

T4 = "ruling 4 table"
I_RECORDS = ("I livesin myhouse .", "myhouse haswell .", "myhouse colour white .")
RECODING_SEED = 20261221


@lru_cache(maxsize=None)
def symmetries(name: str, remove_lines: tuple = (), conventions: Conventions = CONVENTIONS):
    """The symmetries of a body, computed once (W7; clause 4.2)."""
    from l1.symmetry import Symmetries
    return Symmetries(body(name, (), remove_lines), DEFAULT, conventions)


def _ring_pairs(conventions):
    s = symmetries("ring", (), conventions)
    others = [t for t in s.tokens]
    missing = []
    for i in range(1, 9):
        for j in range(i + 1, 9):
            send = {f"n{i}": f"n{j}", f"n{j}": f"n{i}", f"h{i}": f"h{j}", f"h{j}": f"h{i}"}
            if s.find(send, [t for t in others if t not in send]) is None:
                missing.append((i, j))
    group = next((g for g in s.exchanged_groups() if "n1" in g), ())
    ok = not missing and set(RESIDENTS) <= set(group)
    return {"answer": "every exchange of two whole pairs is a symmetry, and n1..n8 are exchanged with one another"
            if ok else {"pairs_not_exchanged": missing, "group_of_n1": list(group)},
            "engine": "graph search (W7)", "cross_checked": False, "space": "default",
            "groups_exchanged": [list(g) for g in s.exchanged_groups()]}


add(kind="symmetry", id="9.4 ring: symmetries exchange whole pairs (nk, hk)", section="9.4", ruling=4, body="ring",
    space="default", question="which exchanges of tokens are symmetries of the body?",
    expected="every exchange of two whole pairs is a symmetry, and n1..n8 are exchanged with one another",
    compute=_ring_pairs)


def _ring_narrator_pair(conventions):
    s = symmetries("ring", (), conventions)
    with_i = all(s.exchanges("I", n) for n in RESIDENTS) and all(s.exchanges("myhouse", h) for h in HOUSES)
    return {"answer": "exchanged" if with_i else "not exchanged", "engine": "graph search (W7)",
            "cross_checked": False, "space": "default",
            "groups_exchanged": [list(g) for g in s.exchanged_groups()]}


add(kind="symmetry", id="9.4 ring: the pair (I, myhouse) is exchanged with the other pairs", section="9.4", ruling=5,
    body="ring", space="default", question="do symmetries exchange (I, myhouse) with each pair (nk, hk)?",
    expected="exchanged", compute=_ring_narrator_pair, source="SPEC section 9.4, prediction",
    predicted="in ring, the pair (I, myhouse) is exchanged with the pairs (nk, hk), since the body says "
              "of it exactly what it says of each other pair")


def _counterparts_case(name, tokens, expected_fixed):
    def compute(conventions):
        from l1.symmetry import counterparts, recode, recoding
        b = body(name)
        mapping = recoding(b, RECODING_SEED)
        images = counterparts(b, recode(b, mapping), conventions)
        chosen = tokens or sorted(images)
        fixed = [t for t in chosen if len(images[t]) == 1]
        if expected_fixed:
            answer = "fixed for every token" if len(fixed) == len(chosen) else {"not_fixed": sorted(set(chosen) - set(fixed))}
        else:
            answer = "not fixed for any of them" if not fixed else {"fixed": fixed}
        unmoved = set(symmetries(name, (), conventions).tokens) - set(symmetries(name, (), conventions).moved())
        return {"answer": answer, "engine": "graph search (W7)", "cross_checked": False,
                "space": "default", "seed": RECODING_SEED,
                "possible_counterparts": {t: len(images[t]) for t in sorted(images)},
                "fixed_exactly_for_tokens_no_symmetry_moves":
                    {t for t in images if len(images[t]) == 1} == unmoved}
    return compute


add(kind="symmetry", id="9.4 ring: counterparts under a random recoding", section="9.4", ruling=4, body="ring",
    space="default", question="is the counterpart of each nk and hk fixed across the two encodings?",
    expected="not fixed for any of them",
    compute=_counterparts_case("ring", RESIDENTS + HOUSES, False),
    table_row=f"{T4}: The eight positions of the symmetric world in E1, across two encodings")
add(kind="symmetry", id="9.4 ana_ben_uneven: counterparts under a random recoding", section="9.4", ruling=4,
    body="ana_ben_uneven", space="default",
    question="is the counterpart of every token fixed across the two encodings?",
    expected="fixed for every token", compute=_counterparts_case("ana_ben_uneven", (), True),
    source="decided table under ruling 4", supplementary=True,
    table_row=f"{T4}: An element its relations single out, across two encodings")


def _anchors_case(name, remove_lines=()):
    def compute(conventions):
        result = symmetries(name, tuple(remove_lines), conventions).anchors()
        out = result.as_json()
        out.update(answer=result.value, engine="graph search (W7)", cross_checked=False, space="default")
        return out
    return compute


add(kind="symmetry", id="9.4 ring without its three records about I and myhouse: anchors", section="9.4", ruling=4,
    body=describe("ring", (), I_RECORDS), space="default",
    question="the least number of tokens whose counterparts, once given, fix every other counterpart",
    expected=7, compute=_anchors_case("ring", I_RECORDS))
add(kind="symmetry", id="9.4 ring: anchors", section="9.4", ruling=4, body="ring", space="default",
    question="the least number of tokens whose counterparts, once given, fix every other counterpart",
    expected=8, compute=_anchors_case("ring"), source="SPEC section 9.4, prediction",
    predicted="anchors for the whole body ring: 8")


def _exchange_case(name, a, b):
    def compute(conventions):
        s = symmetries(name, (), conventions)
        found = s.exchanges(a, b)
        return {"answer": f"a symmetry exchanges {a} and {b}" if found else f"no symmetry exchanges {a} and {b}",
                "engine": "graph search (W7)", "cross_checked": False, "space": "default",
                "groups_exchanged": [list(g) for g in s.exchanged_groups()],
                "one_such_symmetry": {t: u for t, u in sorted((s.find({a: b}) or {}).items()) if t != u}}
    return compute


add(kind="symmetry", id="9.4 ana_ben_tea: the note \"no symmetry is involved\"", section="9.4", ruling=5,
    body="ana_ben_tea", space="default", question="does a symmetry of the body exchange Ana and Ben?",
    expected="no symmetry exchanges Ana and Ben", compute=_exchange_case("ana_ben_tea", "Ana", "Ben"),
    source="decided table under ruling 5 (\"No symmetry is involved\")",
    table_row=f"{T5}: \"Ana lives in house 1, which is red. Ben lives in house 2, which is white. I like tea.\" (the note that no symmetry is involved)",
    discrepancy="D5", fails=True)
add(kind="symmetry", id="9.4 ana_ben_tea: a symmetry exchanges Ana and Ben under W7", section="9.4", ruling=5,
    body="ana_ben_tea", space="default", question="does a symmetry of the body exchange Ana and Ben?",
    expected="a symmetry exchanges Ana and Ben", compute=_exchange_case("ana_ben_tea", "Ana", "Ben"),
    source="SPEC section 9.4, prediction",
    predicted="in ana_ben_tea the note \"no symmetry is involved\" does not hold under W7: exchanging "
              "Ana with Ben, h1 with h2 and red with white maps the records onto themselves")
add(kind="symmetry", id="9.4 ana_ben_uneven: no symmetry exchanges Ana and Ben", section="9.4", ruling=5,
    body="ana_ben_uneven", space="default", question="does a symmetry of the body exchange Ana and Ben?",
    expected="no symmetry exchanges Ana and Ben", compute=_exchange_case("ana_ben_uneven", "Ana", "Ben"))


def _grade_case(conventions):
    from l1.symmetry import grade
    b = body("two_gods")
    out = grade(b, "g1", "g2", DEFAULT, "both", conventions, analysis(b, (), conventions))
    out.update(answer=out["grade"], space="default")
    return out


add(kind="symmetry", id="9.4 two_gods: grade of the pair g1, g2", section="9.4", ruling=6, body="two_gods",
    space="default", question="the grade of the pair g1, g2",
    expected="told apart only as a pair", compute=_grade_case,
    table_row=f"{T6}: Two gods, each on a mountain the other is not on (grade of the pair)")


# ----------------------------------------------------------------------------
# 9.7 Ruling 9: join and apart
# ----------------------------------------------------------------------------

def _join_case(conventions):
    from l1.bodies import join
    b = join(body("rex_life_a"), body("rex_life_b"))
    a = Analysis(b, DEFAULT, "both", conventions)
    values = [a.status(b.item(i)).text() for i in ("Rex bornin Chillan", "Rex diedin Lima", "Rex belongs to dog")]
    return {"answer": "the shared token's records combine" if values == ["derivable"] * 3 else values,
            "engine": "S", "cross_checked": True, "space": "default", "records": len(b.records)}


def _apart_case(joined):
    def compute(conventions):
        from l1.bodies import apart, marked
        rex_a, rex_b = marked("Rex", "rex_life_a"), marked("Rex", "rex_life_b")
        joining = [f"{rex_a} is the same as {rex_b} ."] if joined else []
        b = apart(body("rex_life_a"), body("rex_life_b"), joining)
        item = f"{rex_a} {marked('diedin', 'rex_life_b')} {marked('Lima', 'rex_life_b')}"
        result = Analysis(b, DEFAULT, "both", conventions).status(b.item(item))
        out = result.as_json()
        out.update(answer=result.text(), item=item)
        return out
    return compute


add(id="9.7 join(rex_life_a, rex_life_b)", section="9.7", ruling=9, body="join(rex_life_a, rex_life_b)",
    space="default", question="are both of Rex's records derivable of the one element Rex?",
    expected="the shared token's records combine", compute=_join_case,
    table_row=f"{T9}: The novel, the astronomers and the anchor, taken as one body (what is written alike is shared)")
add(id="9.7 apart(rex_life_a, rex_life_b)", section="9.7", ruling=9,
    body="apart(rex_life_a, rex_life_b)", space="default",
    question="is the second body's record about Rex derivable of the first body's Rex?",
    expected="independent", compute=_apart_case(False))
add(id="9.7 apart(rex_life_a, rex_life_b) with a joining record", section="9.7", ruling=9,
    body="apart(rex_life_a, rex_life_b) with [Rex@rex_life_a is the same as Rex@rex_life_b .]",
    space="default", question="is the second body's record about Rex derivable of the first body's Rex?",
    expected="derivable", compute=_apart_case(True),
    table_row=f"{T9}: The novel, the astronomers and the anchor (what is written differently is one only by a record)")

# The planet called Genoveva after the woman (table under ruling 9).
NAMED = ("P1 belongs to planet .", "W1 belongs to woman .", "P1 called Genoveva .", "W1 called Genoveva .")


def _named_case(conventions):
    from l1.language import read_body_text
    b = read_body_text("#relations called/2\n" + "\n".join(NAMED) + "\n", "planet_and_woman")
    a = Analysis(b, DEFAULT, "both", conventions)
    same = a.status(b.item("P1 is the same as W1"))
    apart_ = Analysis(b, Space((distinct_names(b),)), "both", conventions).status(b.item("P1 is the same as W1"))
    answer = ("naming does not make them one" if same.value != "derivable" else "made one")
    return {"answer": answer, "engine": "S", "cross_checked": same.cross_checked, "space": "default",
            "P1 is the same as W1": same.text(),
            "P1 is the same as W1, under distinct_names": apart_.text()}


add(id="9.7 planet_and_woman: two elements called Genoveva", section="9.7", ruling=9,
    body="[" + " ".join(NAMED) + "]", space="default",
    question="does naming make the planet and the woman one?",
    expected="naming does not make them one", compute=_named_case,
    source="decided table under ruling 9 (clause 2.4)", supplementary=True,
    table_row=f"{T9}: The planet called Genoveva in the novel, after the woman (two elements)",
    discrepancy="D3 (the count \"two\" is settled only under distinct_names)")
