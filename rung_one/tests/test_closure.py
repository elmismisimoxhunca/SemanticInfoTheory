"""The faster path of section 6.5 (closure.py), checked against engine S."""
import random

import pytest

import part_a
import properties
from l1.closure import (ExhibitThenSolve, FasterPath, LeastStructure,
                        in_the_class_of_the_faster_path)
from l1.engine_solver import SolverSession
from l1.language import Atom, read_body_text
from l1.status import load_assumption, status_among

from helpers import body, items_over


def _definite_bodies(count=60):
    """Random small bodies in the class of the faster path: positive closed
    patterns and rules with positive conditions and a single conclusion."""
    out = []
    rng = random.Random(properties.SEED + 77)
    while len(out) < count:
        tokens = properties.TOKENS[:rng.randint(2, 5)]
        lines = []
        for _ in range(rng.randint(2, 8)):
            x, y = rng.choice(tokens), rng.choice(tokens)
            lines.append(rng.choice([
                f"{x} belongs to {y} .", f"{x} p .", f"{x} q {y} .", f"{x} is the same as {y} .",
                "if ?x q ?y then ?y q ?x .", "if ?x q ?y and ?y q ?z then ?x q ?z .",
                f"if ?x belongs to {y} then ?x p .", "if ?x q ?y and ?x q ?z then ?y is the same as ?z .",
                f"if ?x p then ?x belongs to {y} .",
            ]))
        b = read_body_text(properties.RELATIONS + "\n" + "\n".join(lines) + "\n", f"definite_{len(out)}")
        assert in_the_class_of_the_faster_path(b.records)
        out.append((b, tokens))
    return out


def test_the_class_of_the_faster_path():
    assert in_the_class_of_the_faster_path(body("rex_chillan").records)
    assert not in_the_class_of_the_faster_path(body("two_gods").records)       # has denials
    assert not in_the_class_of_the_faster_path(body("fable").records)          # has a universal
    family = load_assumption("rule_family")
    assert not in_the_class_of_the_faster_path(family.records)                 # has "is not the same as"


def test_the_faster_path_agrees_with_engine_s_on_random_bodies():
    checked = 0
    for b, tokens in _definite_bodies():
        fast, solver = FasterPath(b.records), SolverSession(b.records)
        assert fast.applies and solver.can_fit() == "yes" and fast.least.fits()
        for item in items_over(b, tokens, numbers=()):
            if isinstance(item, Atom):
                assert fast.status(item) == status_among(solver, item), (b.text(), item.text())
                checked += 1
    assert checked > 3000


@pytest.mark.parametrize("name", ["luna", "two_gods", "bite_not", "rex_apart", "fable", "flying"])
def test_showing_a_structure_changes_no_answer(name):
    """`ExhibitThenSolve` against engine S alone, on every item."""
    b = body(name)
    records = b.records if name != "fable" else b.records[:2]
    shown, solver = ExhibitThenSolve(records), SolverSession(records)
    assert shown.can_fit() == solver.can_fit() == "yes"
    for item in items_over(b):
        assert status_among(shown, item) == status_among(solver, item), item.text()


def test_showing_a_structure_under_the_rule_family():
    b = body("mini_e19")
    family = load_assumption("rule_family")
    shown, solver = ExhibitThenSolve(b.records + family.records), SolverSession(b.records + family.records)
    assert shown.can_fit() == solver.can_fit() == "yes"
    for text in part_a.MINI_CLASS:
        item = b.item(text)
        assert status_among(shown, item) == status_among(solver, item)
    # A fifth worked entity that breaks the rule: no structure can be shown,
    # and engine S finds that none exists.
    broken = part_a.body("mini_e19", part_a.FIFTH)
    assert not LeastStructure(broken.records + family.records).fits()
    assert ExhibitThenSolve(broken.records + family.records).can_fit() == "no"


def test_a_token_the_records_do_not_use():
    """An item about a new token is answered for a member of its own."""
    b = read_body_text("#relations p/1\nif ?x is the same as ?x then ?x p .\na p .\n")
    fast = FasterPath(b.records)
    assert fast.status(b.item("zed p")) == "derivable"
    assert status_among(SolverSession(b.records), b.item("zed p")) == "derivable"
    assert status_among(ExhibitThenSolve(b.records), b.item("zed p")) == "derivable"
    plain = FasterPath(body("luna").records[:6])
    assert plain.status(body("luna").item("Zed barks")) == "independent"
