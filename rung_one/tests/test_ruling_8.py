"""The decided cases of ruling 8 (section 9.6 of SPEC.md), from part_a.py."""
import pytest

import part_a
from l1.status import DEFAULT
from l1.threshold import threshold

from helpers import case_params, check_case


@pytest.mark.parametrize("case", case_params(ruling=8))
def test_case(case):
    check_case(case)


def test_the_threshold_reports_load_and_number_of_records():
    case = next(c for c in part_a.cases(section="9.6") if c.id.endswith("four worked rc records under rule_family"))
    out = case.run()
    assert out["subset"]["records"] == 4
    assert out["subset"]["load_as_written"]["load_as_written"] == 7
    assert out["exact"] and out["given"]["records"] == 24


def test_a_refuted_assumption_is_not_a_conflict():
    case = next(c for c in part_a.cases(section="9.6") if "fifth worked entity" in c.id)
    out = case.run()
    assert out["answer"] == "assumption refuted" and out["in_the_default_space"] == "no conflict"


def test_the_subset_of_least_load_is_returned():
    """Of the subsets that settle the item, the one of least load as written."""
    b = part_a.body("flying")
    pool = [b.record(l) for l in ("Tweety belongs to dog .", "Rex flies .", "Tweety flies .")]
    items = [b.item("Rex flies")]
    result = threshold(pool, items, DEFAULT, b.records, b.relations)
    assert [r.text() for r in result.subset] == ["Rex flies"]
    # One choice: the element Rex.  The body has no other relation with one
    # participant, so `flies` is not counted (W5).
    assert result.exact and result.load.value == 1
