"""Step 3: engine E, engine S, and their agreement on small bodies (section 6.5)."""
import pytest

from l1.engine_exhaustive import ExhaustiveSession, TOO_LARGE, groupings
from l1.engine_solver import SolverSession
from l1.language import all_member_tokens
from l1.status import Analysis, EngineDisagreement, World, status_among
from l1.structures import fits

from helpers import body, items_over

SMALL = ["luna", "flying", "wife", "ana_ben_stated", "two_gods", "bite", "bite_not",
         "mother", "fable", "rex_merged", "rex_apart", "genoveva", "rex_life_a"]


def test_groupings_are_counted_by_the_bell_numbers():
    assert [sum(1 for _ in groupings(range(n))) for n in range(7)] == [1, 1, 2, 5, 15, 52, 203]


@pytest.mark.parametrize("name", SMALL)
def test_engines_agree_on_small_bodies(name):
    """Every item is run on both engines; a disagreement raises."""
    b = body(name)
    analysis = Analysis(b, engine="both")
    checked = 0
    for item in items_over(b):
        result = analysis.status(item)
        assert result.value in ("derivable", "excluded", "independent")
        checked += result.cross_checked
    assert checked > 0


@pytest.mark.parametrize("name", ["luna", "two_gods", "bite_not", "rex_apart", "mother"])
def test_every_structure_engine_e_lists_fits(name):
    """Engine E's own bookkeeping against the plain reading of structures.py."""
    b = body(name)
    session = ExhaustiveSession(b.records)
    assert session.can_fit() == "yes"
    seen = 0
    for layout in session._layouts_for(all_member_tokens(b.records)):
        for x in layout.fitting()[:3]:
            assert fits(layout.structure(x, [w for w, _ in b.relations]), b.records)
            seen += 1
    assert seen > 0


def test_engine_e_declines_large_bodies():
    b = body("ring")
    assert ExhaustiveSession(b.records).can_fit() == TOO_LARGE
    result = Analysis(b, engine="both").status(b.item("I is the same as n1"))
    assert result.value == "independent" and not result.cross_checked


@pytest.mark.parametrize("name", ["luna", "two_gods", "bite_not", "rex_apart"])
def test_reusing_found_structures_changes_no_answer(name):
    """Engine S may answer from a structure it has already found.  The answers
    must be the same as when it asks the solver every time."""
    b = body(name)
    with_reuse = SolverSession(b.records, reuse_structures=True)
    without = SolverSession(b.records, reuse_structures=False)
    assert with_reuse.can_fit() == without.can_fit() == "yes"
    for item in items_over(b):
        assert status_among(with_reuse, item) == status_among(without, item)
    assert with_reuse.calls < without.calls


def test_a_disagreement_would_be_raised():
    """The cross-check is live: a world whose engine E is made to lie raises."""
    b = body("luna")
    world = World(b.records, engine="both")
    world.e.can_fail = lambda statement: "no"
    world.e.can_hold = lambda statement: "yes"
    with pytest.raises(EngineDisagreement):
        world.value(b.item("Luna barks"))
