"""Part B, section 11.4: the E2/E3 pilot (`E23_pilot/`).

Book lines take six forms:

    E belongs to K .          K includes E .
    K has mark C .            the mark of K is C .
    E has mark C .            the mark of E is C .

They are read literally.  `has mark` is the relation `has` with three
participants, the second being the element `mark`.  `the mark of X is C` is a
relation of its own, written `X themarkofis C .` in L1.  `includes` is a
relation of its own, and not the reverse of belonging.

The three families are read off the text: an entity is *stated* if the book
states its own mark, *neptune* if the book states its kind's mark and not its
own, and *independent* if it states neither.  The generator's metadata is not
used.  The stored targets and the experiment's own solver `reference` are
used only afterwards, for comparison.
"""
from __future__ import annotations

import json

from l1.language import read_body_text
from l1.results import sha256_of
from l1.status import DEFAULT, Space, distinct_names, load_assumption

from .common import REPO, SEED, book_counts, faster_path_check, import_readonly, statuses_in, tally

FOLDER = "E23_pilot"
WORLDS = list(range(16)) + [-1]
CONDITIONS = ("consistent", "scrambled")
RELATIONS = "#relations has/3 includes/2 themarkofis/2"


def to_l1(text: str, where: str) -> str:
    """The book, line by line, as records of L1."""
    out = [RELATIONS]
    for raw in text.splitlines():
        w = raw.split()
        if len(w) == 5 and w[1:3] == ["belongs", "to"] and w[4] == ".":
            out.append(raw)
        elif len(w) == 4 and w[1] == "includes" and w[3] == ".":
            out.append(raw)
        elif len(w) == 5 and w[1:3] == ["has", "mark"] and w[4] == ".":
            out.append(raw)
        elif len(w) == 7 and w[:3] == ["the", "mark", "of"] and w[4] == "is" and w[6] == ".":
            out.append(f"{w[3]} themarkofis {w[5]} .")
        else:
            raise ValueError(f"{where}: a line of a form section 11.4 does not describe: {raw!r}")
    return "\n".join(out) + "\n"


def families(body):
    """Read off the text: each entity's kind and the three families."""
    kind_of, has_mark = {}, {}
    for r in body.records:
        if r.kind == "belongs":
            kind_of[r.args[0]] = r.args[1]
        elif r.kind == "occurs" and r.relation == "has" and r.args[1] == "mark":
            has_mark.setdefault(r.args[0], []).append(r.args[2])
    stated = [e for e in kind_of if e in has_mark]
    neptune = [e for e in kind_of if e not in has_mark and kind_of[e] in has_mark]
    independent = [e for e in kind_of if e not in has_mark and kind_of[e] not in has_mark]
    colours = sorted({c for marks in has_mark.values() for c in marks})
    return kind_of, has_mark, stated, neptune, independent, colours


def analyse_book(n: int, condition: str) -> dict:
    """One book of the pilot: statuses in three spaces, with the comparisons (section 11.4)."""
    name = f"w{n}_{condition}"
    path = f"{FOLDER}/books/{name}.txt"
    text = (REPO / path).read_text(encoding="utf-8")
    body = read_body_text(to_l1(text, path), name, sha256_of(REPO / path))
    kind_of, has_mark, stated, neptune, independent, colours = families(body)
    family_of = {e: "neptune" for e in neptune}
    family_of.update({e: "independent" for e in independent})
    items = [body.item(f"{e} has mark {c}") for e in neptune + independent for c in colours]

    inheritance = load_assumption("pilot_inheritance")
    one_mark = load_assumption("one_mark_each")
    distinct = distinct_names(body)
    spaces = {
        "default": DEFAULT,
        "pilot_inheritance": Space((inheritance,)),
        "pilot_inheritance+one_mark_each+distinct_names": Space((inheritance, one_mark, distinct)),
    }
    out = book_counts(body, path)
    out.update(world=n, condition=condition, colours=colours,
               entities={"stated": len(stated), "neptune": len(neptune), "independent": len(independent)})
    for label, space_ in spaces.items():
        block = statuses_in(body, space_, items)
        if "statuses" in block:
            by_family = {"neptune": {}, "independent": {}}
            for item, value in block["statuses"].items():
                family = family_of[item.split()[0]]
                by_family[family][value] = by_family[family].get(value, 0) + 1
            block["tally_by_family"] = {f: dict(sorted(t.items())) for f, t in by_family.items()}
        out[label] = block
    # Which of the three assumptions it takes to refute, where they are refuted.
    out["pilot_inheritance+one_mark_each"] = {
        "fits": statuses_in(body, Space((inheritance, one_mark)), [])["fits"]}

    # The faster path against engine S: in the default space and under the rule.
    pool = list(items) + [body.item(f"{e} has mark {c}") for e in stated for c in colours]
    pool += [body.item(f"{e} belongs to {kind_of[e]}") for e in kind_of]
    out["faster_path_against_engine_S"] = {
        "default": faster_path_check(body, DEFAULT, pool, SEED + 100 * (n + 1) + CONDITIONS.index(condition)),
        "pilot_inheritance": faster_path_check(body, spaces["pilot_inheritance"], pool,
                                               SEED + 100 * (n + 1) + 10 + CONDITIONS.index(condition),
                                               whole=False),
    }

    # Comparison with what the experiment stored and with its own solver.
    generate = import_readonly(FOLDER, "generate")
    queries = json.loads((REPO / FOLDER / "queries" / f"{name}.json").read_text())
    targets = json.loads((REPO / FOLDER / "oracle" / f"{name}_targets.json").read_text())
    _, _, inferred = generate.reference(text)
    under_rule = out["pilot_inheritance"]["statuses"]

    def derivable_colour(entity):
        found = [c for c in colours if under_rule[f"{entity} has mark {c}"] == "derivable"]
        return found[0] if len(found) == 1 else None

    comparison = {}
    for family in ("neptune", "independent"):
        agree, differ = 0, []
        for q, target in zip(queries, targets):
            if q["family"] != family:
                continue
            entity, stored = q["prefix"][1], q["candidates"][target]
            mine = derivable_colour(entity)
            if mine == stored:
                agree += 1
            else:
                differ.append(entity)
        comparison[f"stored_targets_{family}"] = {
            "items": agree + len(differ),
            "the_stored_colour_is_the_one_derivable_under_pilot_inheritance": agree,
            "no_colour_is_derivable_for": len(differ)}
        entities = neptune if family == "neptune" else independent
        same = sum(1 for e in entities if derivable_colour(e) == inferred.get(e))
        comparison[f"experiment_solver_{family}"] = {"entities": len(entities), "agree": same}
    out["comparison"] = comparison
    return out


def analyse_world(n: int) -> dict:
    """The two conditions of one world (section 11.4)."""
    return {"world": n, "books": {c: analyse_book(n, c) for c in CONDITIONS}}
