"""The decided cases of ruling 4 (section 9.4 of SPEC.md), from part_a.py,
with checks of the symmetry module."""
import pytest

import part_a
from l1.status import Analysis
from l1.symmetry import Symmetries, counterparts, recode, recode_record, recoding

from helpers import case_params, check_case, items_over


@pytest.mark.parametrize("case", case_params(ruling=4))
def test_case(case):
    check_case(case)


@pytest.mark.parametrize("name", ["two_gods", "ana_ben_tea", "ana_ben_uneven", "luna", "bite", "ring"])
def test_counterparts_are_fixed_exactly_for_tokens_no_symmetry_moves(name):
    """Clause 4.2, by two computations that must agree (section 7.7)."""
    b = part_a.body(name)
    images = counterparts(b, recode(b, recoding(b, 11)))
    fixed = {t for t, found in images.items() if len(found) == 1}
    s = Symmetries(b)
    assert fixed == set(s.tokens) - set(s.moved())
    assert all(found for found in images.values())


@pytest.mark.parametrize("name", ["two_gods", "ana_ben_tea", "luna", "bite_not", "rex_apart"])
def test_statuses_are_unchanged_by_recoding(name):
    """Clause 4.2: what records fix is unchanged by recoding."""
    b = part_a.body(name)
    mapping = recoding(b, 5)
    before, after = Analysis(b, engine="S"), Analysis(recode(b, mapping), engine="S")
    for item in items_over(b):
        assert before.status(item).text() == after.status(recode_record(item, mapping)).text()


def test_every_symmetry_maps_the_records_onto_themselves():
    b = part_a.body("two_gods")
    found, complete = Symmetries(b).all()
    assert complete and len(found) == 2
    for mapping in found:
        assert {recode_record(r, mapping) for r in b.records} == set(b.records)


def test_relation_words_keep_their_number_of_participants():
    """W7: a relation word is mapped to one with the same number of participants."""
    b = part_a.body("ring")
    s = Symmetries(b)
    assert not s.exchanges("haswell", "livesin")
    assert not s.exchanges("livesin", "colour")      # the records do not map onto themselves


def test_a_symmetry_under_an_assumption_keeps_the_assumption():
    """W7: under a named assumption its records are mapped onto themselves too."""
    from l1.status import Assumption, Space
    b = part_a.body("two_gods")
    assert Symmetries(b).exchanges("g1", "g2")
    named = Assumption("i_am_the_first_god", "`I` is the same as g1.", (b.record("I is the same as g1 ."),))
    assert not Symmetries(b, Space((named,))).exchanges("g1", "g2")
