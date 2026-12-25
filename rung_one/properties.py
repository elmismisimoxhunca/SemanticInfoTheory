"""Section 9.8 of SPEC.md: properties checked on random small bodies.

At least 300 small bodies are generated with fixed seeds: at most 6 element
tokens, at most 8 records, relations with one or two participants.  The
seven properties are the first, third and fourth statements under
"Consequences awaiting proof" in the rulings sheet, with clause 4.2 and the
statement of section 4 of THEORY.md on order.

The tests in `tests/test_properties.py` and the script `run_part_a.py` both
call `run()`, so the checks are written down once.
"""
from __future__ import annotations

from functools import lru_cache
import random

from l1.bodies import reorder
from l1.engine_solver import NO
from l1.language import Atom, Number, Universal, line, read_body_text
from l1.status import (Analysis, Assumption, DERIVABLE, EXCLUDED, EngineDisagreement, Space,
                       distinct_names)
from l1.symmetry import recode, recode_record, recoding

SEED = 20261221
BODIES = 300
ITEMS_PER_BODY = 10
ADDED_RECORDS = 3            # random records tried, one at a time, for properties 2 and 3
TOKENS = ("a", "b", "c", "d", "k", "j")
RELATIONS = "#relations p/1 q/2"

PROPERTIES = {
    1: "Whenever some structure fits, exactly one of derivable, excluded, independent holds for each item",
    2: "While the records agree, what is settled stays settled",
    3: "Reopened, never reversed",
    4: "A narrower space settles more",
    5: "Recoding changes nothing",
    6: "Order plays no part",
    7: "Engines S and E agree wherever E applies",
}


def _pattern(rng, terms) -> str:
    """A random pattern of form R1, R2, R3 or R5 over the given terms."""
    kind = rng.choice(["belongs", "p", "q", "q", "same"])
    x, y = rng.choice(terms), rng.choice(terms)
    if kind == "same":
        return f"{x} is {'not ' if rng.random() < 0.4 else ''}the same as {y}"
    core = {"belongs": f"{x} belongs to {y}", "p": f"{x} p", "q": f"{x} q {y}"}[kind]
    return ("not " if rng.random() < 0.25 else "") + core


def random_record(rng, tokens) -> str:
    """One random record of form R1 to R7, as a line of L1."""
    form = rng.choices(["atom", "universal", "number", "rule"], weights=[60, 15, 10, 15])[0]
    if form == "atom":
        return _pattern(rng, tokens) + " ."
    if form == "universal":
        quantifier, k, o = rng.choice(["every", "no"]), rng.choice(tokens), rng.choice(tokens)
        tail = rng.choice([f"belongs to {o}", "p", f"q {o}"])
        return f"{quantifier} {k} {tail} ."
    if form == "number":
        return f"there are at {rng.choice(['least', 'most'])} {rng.randint(1, 2)} {rng.choice(tokens)} ."
    terms = ["?x", "?y"] + list(tokens[:2])
    conditions = [_pattern(rng, terms) for _ in range(rng.randint(1, 2))]
    if rng.random() < 0.2:
        conclusions = ["never"]
    else:
        conclusions = [_pattern(rng, terms) for _ in range(1 if rng.random() < 0.8 else 2)]
    return "if " + " and ".join(conditions) + " then " + " or ".join(conclusions) + " ."


@lru_cache(maxsize=None)
def random_body(index: int):
    """The index-th random body, with the lines it was made from."""
    rng = random.Random(SEED * 1000 + index)
    tokens = TOKENS[:rng.randint(2, 6)]
    lines = [random_record(rng, tokens) for _ in range(rng.randint(1, 8))]
    body = read_body_text(RELATIONS + "\n" + "\n".join(lines) + "\n", f"random_{index:03d}")
    return body, tokens


def sample_items(index: int) -> list:
    """A fixed sample of items of forms R1 to R6 over the body's tokens."""
    rng = random.Random(SEED * 1000 + index + 500_000)
    _, tokens = random_body(index)
    out = []
    while len(out) < ITEMS_PER_BODY:
        x, y = rng.choice(tokens), rng.choice(tokens)
        kind = rng.choice(["belongs", "p", "q", "same", "universal", "number"])
        if kind == "belongs":
            item = Atom("belongs", "", (x, y), rng.random() < 0.8)
        elif kind == "p":
            item = Atom("occurs", "p", (x,), rng.random() < 0.8)
        elif kind == "q":
            item = Atom("occurs", "q", (x, y), rng.random() < 0.8)
        elif kind == "same":
            item = Atom("same", "", tuple(sorted((x, y))), rng.random() < 0.7)
        elif kind == "universal":
            relation = rng.choice(["", "p", "q"])
            others = () if relation == "p" else (y,)
            item = Universal(rng.choice(["every", "no"]), x, relation, others)
        else:
            item = Number(rng.choice(["least", "most"]), rng.randint(1, 2), x)
        if item not in out:
            out.append(item)
    return out


def _assumptions(index: int, body, tokens):
    """Three named assumptions to narrow the space with (property 4)."""
    rng = random.Random(SEED * 1000 + index + 900_000)
    rel = dict(body.relations)
    symmetric = read_body_text(RELATIONS + "\nif ?x q ?y then ?y q ?x .\n").records
    extra = read_body_text(RELATIONS + "\n" + random_record(rng, tokens) + "\n").records
    return [distinct_names(body, tokens),
            Assumption("q_is_symmetric", "If x stands in q to y then y stands in q to x.", symmetric),
            Assumption("one_random_record", "One further random record holds.", extra)]


def check_body(index: int) -> dict:
    """Check the seven properties on one random body.  Returns, for each
    property, how many checks were made and the list of failures."""
    out = {n: {"checks": 0, "failures": []} for n in PROPERTIES}
    out["conflict"] = False
    out["cross_checked"] = 0
    body, tokens = random_body(index)
    items = sample_items(index)

    def fail(n, what):
        out[n]["failures"].append(f"{body.name}: {what}; body: " + " ".join(line(r) for r in body.records))

    # Property 7 (both engines), and the statuses everything else starts from.
    base = {}
    try:
        analysis = Analysis(body, engine="both")
        for item in items:
            result = analysis.status(item)
            base[item] = result
            out[7]["checks"] += 1
            out["cross_checked"] += result.cross_checked
    except EngineDisagreement as why:
        fail(7, str(why))
        analysis = Analysis(body, engine="S")
        base = {item: analysis.status(item) for item in items}
    in_conflict = analysis.conflict is not None
    out["conflict"] = in_conflict

    # Property 1: exactly one status, read straight off the two questions.
    if not in_conflict:
        session = analysis.worlds[0].s
        for item in items:
            out[1]["checks"] += 1
            can_hold, can_fail = session.can_hold(item), session.can_fail(item)
            if can_hold == NO and can_fail == NO:
                fail(1, f"{item.text()} neither holds nor fails anywhere")
            if base[item].value not in (DERIVABLE, EXCLUDED, "independent"):
                fail(1, f"{item.text()} is {base[item].text()}")

    # Properties 2 and 3: one more record, tried several times.  The last
    # tries state the opposite of a settled item, which is sure to conflict.
    if not in_conflict:
        rng = random.Random(SEED * 1000 + index + 700_000)
        added = [random_record(rng, tokens) for _ in range(ADDED_RECORDS)]
        settled = [i for i in items if isinstance(i, Atom) and base[i].value in (DERIVABLE, EXCLUDED)]
        for item in settled[:2]:
            opposite = item if base[item].value == EXCLUDED else item.denial()
            added.append(line(opposite))
        for extra in added:
            more = body.with_lines([extra])
            after = Analysis(more, engine="S")
            n = 2 if after.conflict is None else 3
            for item in items:
                if base[item].value not in (DERIVABLE, EXCLUDED):
                    continue
                out[n]["checks"] += 1
                now = after.status(item).value
                if n == 2 and now != base[item].value:
                    fail(2, f"{item.text()} was {base[item].text()}, is {now} after adding {extra}")
                if n == 3 and {now, base[item].value} == {DERIVABLE, EXCLUDED}:
                    fail(3, f"{item.text()} was {base[item].text()}, is {now} after adding {extra}")

        # Property 4: a narrower space.
        for assumption in _assumptions(index, body, tokens):
            narrow = Analysis(body, Space((assumption,)), "S")
            if narrow.fits_space().value != "fits":
                continue
            for item in items:
                if base[item].value in (DERIVABLE, EXCLUDED):
                    out[4]["checks"] += 1
                    if narrow.status(item).value != base[item].value:
                        fail(4, f"{item.text()} was {base[item].text()}, is {narrow.status(item).text()} "
                                f"under {assumption.name}")

    # Property 5: recoding.
    mapping = recoding(body, SEED + index, TOKENS)
    recoded = Analysis(recode(body, mapping), engine="S")
    for item in items:
        out[5]["checks"] += 1
        if recoded.status(recode_record(item, mapping)).text() != base[item].text():
            fail(5, f"{item.text()} is {base[item].text()}, recoded {recoded.status(recode_record(item, mapping)).text()}")

    # Property 6: order.
    shuffled = Analysis(reorder(body, SEED + index), engine="S")
    for item in items:
        out[6]["checks"] += 1
        if shuffled.status(item).text() != base[item].text():
            fail(6, f"{item.text()} is {base[item].text()}, reordered {shuffled.status(item).text()}")
    return out


def run(bodies: int = BODIES) -> dict:
    """Check every property on every random body and add the counts up."""
    total = {n: {"property": text, "checks": 0, "failures": []} for n, text in PROPERTIES.items()}
    conflicts = cross_checked = 0
    for index in range(bodies):
        one = check_body(index)
        conflicts += one["conflict"]
        cross_checked += one["cross_checked"]
        for n in PROPERTIES:
            total[n]["checks"] += one[n]["checks"]
            total[n]["failures"] += one[n]["failures"]
    return {"seed": SEED, "bodies": bodies, "items_per_body": ITEMS_PER_BODY,
            "bodies_in_conflict": conflicts,
            "statuses_cross_checked_by_engine_E": cross_checked,
            "properties": {str(n): total[n] for n in PROPERTIES}}
