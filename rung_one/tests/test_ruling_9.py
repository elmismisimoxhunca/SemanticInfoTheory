"""The decided cases of ruling 9 (section 9 of SPEC.md), from part_a.py."""
import pytest

from helpers import case_params, check_case


@pytest.mark.parametrize("case", case_params(ruling=9))
def test_case(case):
    check_case(case)


def test_order_of_records_plays_no_part():
    """Section 7.8: reordering a body changes no result."""
    import part_a
    from l1.bodies import reorder
    from l1.status import Analysis
    from helpers import items_over
    for name in ("fable", "bite_not", "rex_apart"):
        b = part_a.body(name)
        first, second = Analysis(b, engine="S"), Analysis(reorder(b, 3), engine="S")
        assert (first.conflict is None) == (second.conflict is None)
        for item in items_over(b)[:120]:
            assert first.status(item).text() == second.status(item).text()


def test_the_largest_agreeing_sets_of_the_fable():
    """Section 9.7: leaving out `d1 belongs to dog .` also restores agreement."""
    import part_a
    conflict = part_a.analysis(part_a.body("fable")).conflict
    left_out = sorted(o[0].text() for o in conflict.left_out)
    assert left_out == ["d1 belongs to dog", "d1 talks", "no dog talks"]


def test_join_and_apart_share_nothing_until_joined():
    import part_a
    from l1.bodies import apart, join
    a, b = part_a.body("rex_life_a"), part_a.body("rex_life_b")
    assert set(join(a, b).records) == set(a.records) | set(b.records)
    kept = apart(a, b)
    assert not set(kept.element_tokens()) & (set(a.element_tokens()) | set(b.element_tokens()))
    assert len(kept.records) == len(a.records) + len(b.records)
