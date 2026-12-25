"""The decided cases of ruling 3 (section 9.3 of SPEC.md), from part_a.py."""
import pytest

import part_a
from l1.load import load_as_written, load_in_its_world, say_the_same
from l1.status import Conventions

from helpers import case_params, check_case


@pytest.mark.parametrize("case", case_params(ruling=3))
def test_case(case):
    check_case(case)


def test_load_counts_the_parts_w5_names():
    b = part_a.body("rex_chillan")
    load = load_as_written(b, "Rex bit m1")
    assert load.value == 3
    assert load.elements == ("Rex", "m1") and load.relations == (("bit", 2),)
    # Every record of this body is plain, so the mark is not a choice.
    assert load.marks == () and "mark plain" in load.not_counted


def test_a_mark_counts_when_the_body_has_another():
    b = part_a.body("bite_not")
    assert load_as_written(b, "Rex bit Bill .").marks == ("plain",)
    assert load_as_written(b, "not Rex bit Bill .").marks == ("not",)
    assert load_as_written(b, "Rex bit Bill .").value == 4


def test_a_relation_counts_only_if_the_body_has_another_of_its_size():
    b = part_a.body("mini_e19")
    load = load_as_written(b, "e1 has rc c0 .")
    assert load.relations == () and "relation has/3" in load.not_counted
    assert load.value == 3


def test_without_w5_every_part_counts():
    b = part_a.body("mini_e19")
    loose = Conventions(w5_count_only_what_could_differ=False)
    assert load_as_written(b, "e1 has rc c0 .", loose).value == 5


def test_load_is_undecided_where_w5_is_silent():
    b = part_a.body("luna")
    assert load_as_written(b, "there are at least 2 dog .").undecided
    assert load_as_written(b, "Rex somewhere").undecided


def test_a_span_says_the_same_as_itself():
    b = part_a.body("rex_chillan")
    assert say_the_same(b, "Rex bit m1 .", "Rex bit m1 . Rex bit m1 .") == "say the same"


def test_load_in_its_world_is_never_larger():
    """Clause 3.5: the smallest load as written among spans that say the same."""
    b = part_a.body("wife", part_a.WIFE_RULES)
    both = "Adaly wifeof I . I husbandof Adaly ."
    result = load_in_its_world(b, both)
    assert result.as_written == 4 and result.upper_bound == 3
    assert say_the_same(b, both, list(result.reached_by)) == "say the same"
    alone = load_in_its_world(part_a.body("wife"), both)
    assert alone.upper_bound == alone.as_written
