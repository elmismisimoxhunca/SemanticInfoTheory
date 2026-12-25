"""Part B, section 11.1: the worlds of E19 (`E19/`).

Sixteen worlds, numbered 0 to 15, and a calibration world -1; three arms R, S
and U.  A book line has five tokens: `E belongs to K .`, `K has ROLE MARK .`
or `E has ROLE MARK .`, with `has` read as a relation with three participants.
The lines are already records of L1.

`E19/oracle/world_{n}.json` is used only to learn which tokens are roles and
marks.  The stored targets and the experiment's own solver `compatible` are
used only afterwards, for comparison.
"""
from __future__ import annotations

from itertools import combinations
import json

from l1.language import read_body_text
from l1.load import load_as_written
from l1.status import DEFAULT, Space, load_assumption
from l1.threshold import threshold

from .common import REPO, SEED, book_counts, faster_path_check, import_readonly, statuses_in, tally

FOLDER = "E19"
WORLDS = list(range(16)) + [-1]
ARMS = ("R", "S", "U")
FAMILY = "e19_rule_family"


def roles_and_marks(folder: str, n: int):
    """The world's roles and marks, read from the oracle file only to learn which tokens they are (section 11.1)."""
    world = json.loads((REPO / folder / "oracle" / f"world_{n}.json").read_text())
    return world, world["roles"], world["marks"]


def read_book(folder: str, name: str):
    """A book as an L1 body: its lines are records of L1 as they stand (section 11.1)."""
    path = f"{folder}/books/{name}.txt"
    text = (REPO / path).read_text(encoding="utf-8")
    return read_body_text("#relations has/3\n" + text, name), path, text


def family_for(roles, marks, has: str = "has"):
    """The named assumption e19_rule_family, written for one world's roles
    and marks on the pattern of rule_family (section 9.6)."""
    return load_assumption(FAMILY, has=has, ra=roles[0], rb=roles[1], rc=roles[2],
                           c0=marks[2][0], c1=marks[2][1])


def layout(body, roles, has: str = "has"):
    """Read off the text: each entity's kind, each stated mark, and which
    entities are withheld (no stated mark for the third role)."""
    kind_of, mark = {}, {}
    for r in body.records:
        if r.kind == "belongs":
            kind_of[r.args[0]] = r.args[1]
        elif r.kind == "occurs" and r.relation == has:
            mark[(r.args[0], r.args[1])] = r.args[2]
    entities = list(kind_of)
    withheld = [e for e in entities if (e, roles[2]) not in mark]
    worked = [e for e in entities if (e, roles[2]) in mark]
    combination = {e: (mark[(kind_of[e], roles[0])], mark[(kind_of[e], roles[1])]) for e in entities}
    return kind_of, mark, withheld, worked, combination


def the_derivable_mark(statuses: dict, entity: str, role: str, marks, has: str = "has"):
    """The one mark of the role that is derivable for an entity, or None (clause 1.3)."""
    found = [m for m in marks if statuses.get(f"{entity} {has} {role} {m}") == "derivable"]
    return found[0] if len(found) == 1 else None


def analyse_book(n: int, arm: str) -> dict:
    """One book of E19: statuses in the default space and under the rule family, with the comparisons (section 11.1)."""
    world, roles, marks = roles_and_marks(FOLDER, n)
    name = f"w{n}_{arm}"
    body, path, text = read_book(FOLDER, name)
    kind_of, mark, withheld, worked, combination = layout(body, roles)
    items = [body.item(f"{e} has {roles[2]} {m}") for e in withheld for m in marks[2]]
    family = family_for(roles, marks)

    out = book_counts(body, path)
    out.update(world=n, arm=arm, withheld_entities=len(withheld), worked_entities=len(worked))
    in_default = statuses_in(body, DEFAULT, items)
    assumed = statuses_in(body, Space((family,)), items)
    for block in (in_default, assumed):
        if "statuses" in block:
            block["tally"] = tally(block["statuses"])
    out["default"] = in_default
    out[FAMILY] = assumed

    # The faster path against engine S, in the default space.
    pool = list(items)
    pool += [body.item(f"{e} has {roles[2]} {m}") for e in worked for m in marks[2]]
    pool += [body.item(f"{kind_of[e]} has {roles[i]} {m}") for e in kind_of for i in (0, 1) for m in marks[i]]
    pool += [body.item(f"{e} belongs to {kind_of[e]}") for e in kind_of]
    out["faster_path_against_engine_S"] = faster_path_check(body, DEFAULT, pool, SEED + 1000 * (n + 1) + ARMS.index(arm))

    # Comparison with what the experiment stored and with its own solver.
    reference = import_readonly(FOLDER, "reference")
    queries = json.loads((REPO / FOLDER / "queries" / f"{name}.json").read_text())
    stored = json.loads((REPO / FOLDER / "oracle" / f"{name}_targets.json").read_text())["targets"]
    compatible = reference.compatible(text, world)
    comparison = {"functions_the_experiment_solver_finds_compatible": len(compatible)}
    if assumed["fits"] is True:
        mine = {e: the_derivable_mark(assumed["statuses"], e, roles[2], marks[2]) for e in withheld}
        agree, differ = 0, []
        for i, q in enumerate(queries):
            if q["family"] != "direct":
                continue
            entity = q["prefix"][0]
            target = q["candidates"][stored[arm][i]] if arm in stored else None
            if mine.get(entity) == target:
                agree += 1
            else:
                differ.append({"entity": entity, "program": mine.get(entity), "stored": target})
        comparison["stored_targets"] = {"items": agree + len(differ), "agree": agree, "differ": differ}
        agree, differ = 0, []
        for e in withheld:
            cell = 2 * marks[0].index(combination[e][0]) + marks[1].index(combination[e][1])
            theirs = marks[2][compatible[0][cell]] if len(compatible) == 1 else None
            if mine[e] == theirs:
                agree += 1
            else:
                differ.append({"entity": e, "program": mine[e], "experiment_solver": theirs})
        comparison["experiment_solver"] = {"items": agree + len(differ), "agree": agree, "differ": differ}
    else:
        comparison["stored_targets"] = ("not compared: the assumption is refuted in this arm; the stored "
                                        "file lists targets under rules R and S, neither of which is this body's")
        comparison["experiment_solver"] = {
            "agree": len(compatible) == 0,
            "note": "the experiment's solver finds no compatible function; the program finds the assumption refuted"}
    out["comparison"] = comparison
    return out


def analyse_world(n: int) -> dict:
    """The three arms of one world (section 11.1)."""
    return {"world": n, "books": {arm: analyse_book(n, arm) for arm in ARMS}}


def threshold_study(n: int = 0, arm: str = "R") -> dict:
    """Section 11.1, last paragraph: the threshold of the class of withheld
    items under e19_rule_family, for one world of arm R."""
    world, roles, marks = roles_and_marks(FOLDER, n)
    name = f"w{n}_{arm}"
    body, path, _ = read_book(FOLDER, name)
    kind_of, mark, withheld, worked, combination = layout(body, roles)
    family = Space((family_for(roles, marks),))
    items = [body.item(f"{e} has {roles[2]} {m}") for e in withheld for m in marks[2]]
    pool = [r for r in body.records if r.kind == "occurs" and r.args[1] == roles[2]]
    given = [r for r in body.records if r not in pool]

    out = {"book": path, "world": n, "arm": arm, "class": f"{len(items)} items: each withheld entity's "
           "third-role mark, for each of the two marks", "pool_records": len(pool), "given_records": len(given)}
    found = threshold(pool, items, family, given, body.relations, engine="shown")
    out["under_" + FAMILY] = found.as_json()

    # Direct check: a subset with no worked record for one combination.
    direct = {}
    for a in marks[0]:
        for b in marks[1]:
            rest = [r for r in pool if combination[r.args[0]] != (a, b)]
            result = threshold(rest, items, family, given, body.relations, engine="shown")
            direct[f"{a} {b}"] = {"pool_records_left": len(rest), "settles": result.settles,
                                  "why_not": result.why_not, "method": result.method}
    out["without_any_worked_record_for_one_combination"] = direct

    # No three of the four records found settle the class.
    if found.settles:
        chosen = list(found.subset)
        threes = {}
        for trio in combinations(chosen, len(chosen) - 1):
            result = threshold(list(trio), items, family, given, body.relations, engine="shown")
            left_out = next(r for r in chosen if r not in trio)
            threes["without " + left_out.text()] = {"settles": result.settles, "why_not": result.why_not}
        out["each_three_of_the_records_found"] = threes
        entities = [r.args[0] for r in chosen]
        premises = [r for r in given if (r.kind == "belongs" and r.args[0] in entities)
                    or (r.kind == "occurs" and r.args[0] in [kind_of[e] for e in entities])]
        out["premises_of_the_entities_concerned"] = {
            "records": len(premises), "load_as_written": load_as_written(body, premises).as_json()}
        out["combinations_of_the_records_found"] = sorted(" ".join(combination[e]) for e in entities)

    in_default = threshold(pool, items, DEFAULT, given, body.relations, engine="shown")
    out["in_the_default_space"] = in_default.as_json()
    return out
