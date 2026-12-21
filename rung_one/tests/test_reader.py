"""Step 2: the reader on every body of section 9, and what holds in a structure."""
import pytest

from l1 import BODIES
from l1.language import (Atom, May, NotAnItem, Number, ReadError, Rule, Universal, form,
                         is_element_token, is_numeral, is_variable, parse_item, parse_record,
                         read_body, read_body_text, span, span_records)
from l1.structures import Structure, fits, holds

# name -> (records, element tokens that stand for members)
EXPECTED = {
    "luna": (7, 5), "genoveva": (5, 5), "rex_chillan": (6, 7), "flying": (4, 4),
    "wife": (1, 2), "ring": (27, 19), "ring_red": (27, 20), "ana_ben_stated": (3, 5),
    "ana_ben_tea": (5, 8), "ana_ben_uneven": (4, 7), "two_gods": (7, 6), "bite": (5, 6),
    "pairing_1": (6, 8), "pairing_2": (6, 8), "mother": (3, 3), "mini_e19": (28, 25),
    "fable": (3, 2), "bite_not": (6, 6), "rex_merged": (3, 4), "rex_apart": (5, 5),
    "rex_life_a": (2, 3), "rex_life_b": (1, 2),
}


def test_every_body_file_is_listed():
    assert sorted(p.stem for p in BODIES.glob("*.txt")) == sorted(EXPECTED)


@pytest.mark.parametrize("name", sorted(EXPECTED))
def test_body_reads(name):
    body = read_body(BODIES / f"{name}.txt")
    records, tokens = EXPECTED[name]
    assert len(body.records) == records
    assert len(body.member_tokens()) == tokens
    assert len(body.sha256) == 64
    # Writing the body out and reading it back gives the same records.
    again = read_body_text(body.text(), name)
    assert set(again.records) == set(body.records)


def test_token_sorts():
    assert is_variable("?x") and not is_element_token("?x")
    assert is_numeral("12") and not is_element_token("12")
    assert not is_element_token("belongs") and not is_element_token("*")
    assert is_element_token("Rex") and is_element_token("bit") and is_element_token("y1697")


def test_forms():
    rel = {"bit": 2, "barks": 1, "has": 3}
    assert form(parse_record("Rex belongs to dog .", rel)) == "R1"
    assert form(parse_record("Rex bit Bill .", rel)) == "R2"
    assert form(parse_record("Rex barks .", rel)) == "R2"
    assert form(parse_record("k1 has ra a0 .", rel)) == "R2"
    assert form(parse_record("not Rex belongs to dog .", rel)) == "R3"
    assert form(parse_record("not Rex bit Bill .", rel)) == "R3"
    assert form(parse_record("every dog barks .", rel)) == "R4"
    assert form(parse_record("no dog bit Bill .", rel)) == "R4"
    assert form(parse_record("every dog belongs to animal .", rel)) == "R4"
    assert form(parse_record("Rex is the same as Fido .", rel)) == "R5"
    assert form(parse_record("Rex is not the same as Fido .", rel)) == "R5"
    assert form(parse_record("there are at least 2 dog .", rel)) == "R6"
    assert form(parse_record("there are at most 2 dog .", rel)) == "R6"
    rule = parse_record("if ?x bit ?y and ?x belongs to dog then ?y barks or ?y is the same as ?x .", rel)
    assert form(rule) == "R7" and rule.variables() == ("?x", "?y")
    never = parse_record("if ?x bit ?x then never .", rel)
    assert isinstance(never, Rule) and never.conclusions == ()


def test_records_write_back_as_read():
    rel = {"bit": 2, "barks": 1, "has": 3}
    for text in ["Rex belongs to dog .", "not Rex bit Bill .", "no dog bit Bill .",
                 "Rex is not the same as Fido .", "there are at most 2 dog .",
                 "if ?x bit ?y then ?y barks or ?y is the same as ?x .",
                 "if ?x bit ?x then never ."]:
        assert parse_record(text, rel).text() + " ." == text


def test_a_rule_is_a_record_and_not_an_item():
    """Section 9.5: a rule of form R7 is accepted as a record and refused as an item."""
    rel = {"bit": 2}
    assert isinstance(parse_record("if ?x bit ?y then ?y bit ?x .", rel), Rule)
    with pytest.raises(NotAnItem):
        parse_item("if ?x bit ?y then ?y bit ?x .", rel)


def test_a_may_item_is_an_item_and_not_a_record():
    rel = {"bit": 2, "barks": 1}
    assert parse_item("may dog bit *", rel) == May("bit", ("dog", "*"))
    assert parse_item("may Luna barks .", rel) == May("barks", ("Luna",))
    with pytest.raises(ReadError):
        parse_record("may dog bit man .", rel)


@pytest.mark.parametrize("bad", [
    "Rex belongs to dog",              # no final "."
    "Rex bit .",                       # too few participants
    "Rex bit Bill Tom .",              # too many participants
    "Rex chased Bill .",               # relation word not declared
    "?x bit Bill .",                   # variable outside a rule
    "Rex belongs to 2 .",              # numeral outside a number record
    "there are at least two dog .",    # not a numeral
    "not Rex is the same as Fido .",   # sameness is denied in its own words
    "if then Rex bit Bill .",          # rule without conditions
    "Rex bit Bill . Rex bit Tom .",    # two records on one line
])
def test_reader_refuses(bad):
    with pytest.raises(ReadError):
        parse_record(bad, {"bit": 2})


def test_same_record_written_twice_is_one_record():
    body = read_body_text("#relations bit/2\nRex bit Bill .\nRex bit Bill .\n"
                          "Rex is the same as Rx .\nRx is the same as Rex .\n")
    assert len(body.records) == 2


def test_span_elements_and_records():
    sp = span("dog bit man")
    assert sp.elements == ("dog", "bit", "man")
    assert span_records(sp, {"bit": 2}) == (Atom("occurs", "bit", ("dog", "man")),)
    two = span("Rex belongs to dog . Rex bit m1 .")
    assert len(span_records(two, {"bit": 2})) == 2


def _small_structure():
    # Members 0..3.  Rex=0, Fido=1, dog=2, Bill=3.  Rex and Fido belong to dog.
    return Structure(
        members=frozenset(range(4)),
        stands_for={"Rex": 0, "Fido": 1, "dog": 2, "Bill": 3, "Rx": 0},
        belongs={(0, 2), (1, 2)},
        relations={"bit": {(0, 3)}, "barks": {(0,), (1,)}},
    )


def test_what_holds_in_a_structure():
    rel = {"bit": 2, "barks": 1}
    s = _small_structure()
    yes = ["Rex belongs to dog .", "Rex bit Bill .", "not Fido bit Bill .", "every dog barks .",
           "no dog bit Rex .", "Rex is the same as Rx .", "Rex is not the same as Fido .",
           "there are at least 2 dog .", "there are at most 2 dog .", "every dog belongs to dog .",
           "no dog belongs to Bill .",
           "if ?x bit ?y then ?x belongs to dog .", "if ?x bit ?y and ?y bit ?x then never ."]
    no = ["Bill belongs to dog .", "Fido bit Bill .", "not Rex bit Bill .", "every dog bit Bill .",
          "no dog barks .", "Rex is the same as Fido .", "there are at least 3 dog .",
          "there are at most 1 dog .", "no dog belongs to dog .", "every dog belongs to Bill .",
          "if ?x barks then ?x bit Bill .", "if ?x belongs to dog then never ."]
    for text in yes:
        assert holds(parse_record(text, rel), s), text
    for text in no:
        assert not holds(parse_record(text, rel), s), text
    assert fits(s, [parse_record(t, rel) for t in yes])


def test_a_structure_has_members():
    with pytest.raises(ValueError):
        Structure(members=frozenset(), stands_for={})
