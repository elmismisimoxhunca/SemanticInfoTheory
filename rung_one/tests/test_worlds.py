"""Part B: the adapters of section 11, on one book of each experiment.

The whole of Part B is run by `run_worlds.py`.  These tests only check that
each adapter reads its books as section 11 describes and gives the statuses
that section predicts for one book.
"""
import subprocess

import pytest

from l1 import ROOT
from worlds import e1, e19, e19b, pilot
from worlds.common import REPO


def test_e19_arm_r():
    out = e19.analyse_book(0, "R")
    assert out["records"] == 896 and not out["in_conflict"]
    assert out["default"]["tally"] == {"independent": 256}
    assert out[e19.FAMILY]["tally"] == {"derivable": 128, "excluded": 128}
    assert out["comparison"]["stored_targets"] == {"items": 128, "agree": 128, "differ": []}
    assert out["comparison"]["experiment_solver"]["agree"] == 128
    assert out["faster_path_against_engine_S"]["agree"] == 200


def test_e19_arm_u_refutes_the_assumption():
    out = e19.analyse_book(0, "U")
    assert out["default"]["tally"] == {"independent": 256}
    assert out[e19.FAMILY]["fits"] is False and out[e19.FAMILY]["assumption_refuted"] == [e19.FAMILY]
    assert out["comparison"]["functions_the_experiment_solver_finds_compatible"] == 0


def test_e19b_the_emoji_book_is_the_prose_book_recoded():
    """Clause 4.2 on the experiment's own books: same records once tokens are paired."""
    reference = e19b.import_readonly(e19b.FOLDER, "reference")
    import json
    world = json.loads((REPO / e19b.FOLDER / "oracle" / "world_3.json").read_text())
    mapping = reference.label_map(world)
    prose, _, _ = e19b.read_book(e19b.FOLDER, "w3_prose_S")
    emoji, _ = e19b.read_emoji_book("w3_emoji_S", mapping)
    paired = {" ".join(mapping[t] for t in r.text().split()) for r in prose.records}
    assert paired == {r.text().replace(" belongs to ", f" {mapping['belongs']} {mapping['to']} ")
                      for r in emoji.records}


def test_pilot_lines_are_read_literally():
    text = pilot.to_l1("a belongs to k .\nk includes a .\nk has mark blue .\nthe mark of k is blue .\n", "test")
    assert text.splitlines()[1:] == ["a belongs to k .", "k includes a .", "k has mark blue .",
                                     "k themarkofis blue ."]
    with pytest.raises(ValueError):
        pilot.to_l1("k is marked blue .\n", "test")


def test_pilot_scrambled_book():
    out = pilot.analyse_book(1, "scrambled")
    assert out["entities"] == {"stated": 128, "neptune": 128, "independent": 128}
    assert out["default"]["tally_by_family"]["neptune"] == {"independent": 256}
    assert out["pilot_inheritance"]["tally_by_family"]["neptune"] == {"derivable": 128, "independent": 128}
    assert out["pilot_inheritance+one_mark_each+distinct_names"]["fits"] is False
    assert out["pilot_inheritance+one_mark_each"]["fits"] is True


def test_e1_every_line_is_made_from_a_template():
    name, index, slots, _ = e1.read_line("house 3 has a well by the door .")
    assert (name, slots) == ("WELL", {"k": "3"})
    assert e1.templates_record("EGO_COLOUR", 0, {"col": "red"}) == "myhouse colour red ."
    assert e1.literal_record("C1", 1, {"n": "nukifu"}, "my name is {n} .".split()) == ("c11", ["my", "nukifu"])
    with pytest.raises(ValueError):
        e1.read_line("this is no sentence of the book .")


def test_e1_red_house_book():
    out = e1.analyse_book("c2", "S", 5)
    b = out["reading_B"]["ring_part"]
    assert set(b["whom_I_names"]["default"].values()) == {"independent"}
    assert b["the_six_candidate_assumptions"]["smallest_combinations_under_which_it_is_derivable"] == []
    assert len(b["with_two_further_assumptions"]["smallest_combinations_under_which_it_is_derivable"]) == 2
    assert out["reading_A"]["ring_part"]["derivable_about_whom_i_names"] == []
    assert out["reading_B"]["ring_part_shares_no_element_token_with_the_rest"]


def test_nothing_outside_rung_one_is_changed():
    """Hard rule 1: the experiment folders are only read."""
    changed = subprocess.run(["git", "status", "--porcelain", "--", ".", ":!rung_one"],
                             cwd=ROOT.parent, capture_output=True, text=True).stdout
    assert changed == ""
