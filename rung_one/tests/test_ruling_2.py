"""The decided cases of ruling 2 (section 9.2 of SPEC.md), from part_a.py."""
import pytest

import part_a
from l1.span import candidates, what_span_says
from l1.language import span

from helpers import case_params, check_case


@pytest.mark.parametrize("case", case_params(ruling=2))
def test_case(case):
    check_case(case)


def test_every_listed_item_has_an_element_of_the_span_taking_part():
    """Clause 2.2: a single relation one of the span's own elements takes part in."""
    result = part_a.says("rex_chillan", "dog bit man")
    assert result.items
    for item in result.items:
        assert {"dog", "bit", "man"} & set(item.text().split())


def test_no_closed_occurrence_is_listed():
    """W9: the output is modal, not episodic."""
    result = part_a.says("rex_chillan", "dog bit man")
    assert not any(getattr(i, "kind", "") == "occurs" for i in result.items)
    assert not result.contains("Rex bit m1")


def test_a_span_with_bill_reaches_chillan():
    """The other side of clause 2.3: Chillan is absent only from what the
    first span says.  A span that contains Bill does say something of it."""
    result = what_span_says(part_a.body("rex_chillan"), "Bill", engine="S")
    assert any("Chillan" in t.split() for t in result.texts)


def test_large_bodies_are_not_listed():
    """Section 7.4: required only for bodies with at most 30 element tokens."""
    lines = [f"x{i} belongs to k{i} ." for i in range(16)]
    big = part_a.body("flying").with_lines(lines)
    assert what_span_says(big, "dog").undecided == "too large"


def test_candidates_use_the_tokens_of_the_body_and_the_star():
    b = part_a.body("flying")
    texts = {c.text() for c in candidates(b, span("dog"))}
    assert "may dog flies" in texts and "may * flies" not in texts
    assert "Rex belongs to dog" in texts and "Tweety belongs to animal" not in texts
