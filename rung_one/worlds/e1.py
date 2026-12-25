"""Part B, section 11.3: the self-location experiment (`E1/`).

A book describes an invented world and a ring of eight houses with eight
residents, and has sentences in the first person.  Every sentence is made
from a template of `E1/world.py`.  Two readings of each book are built.

Reading A, literal.  Every template is its own relation.  Its participants
are the words that vary: the fillers of its slots and the first-person words
`i`, `me` and `my`, in the order they stand in the sentence.  Tokens written
differently are different tokens.  A house number is written `k1` .. `k8`,
because a numeral is not an element token in L1.

Reading B, under the named assumption `e1_templates`
(`assumptions/e1_templates.txt`): the wordings of one relation state that
relation; `i`, `me` and `my` are one element `I`; `house k` is one element
`hk`; `my house` is one element `myhouse`.

The templates are taken from `E1/world.py` by importing it; nothing else of
the experiment's code is run, and no stored answer is read.
"""
from __future__ import annotations

from functools import lru_cache
from itertools import combinations
import re

from l1.language import Atom, make_body, parse_record
from l1.results import sha256_of
from l1.status import DEFAULT, Analysis, Space, distinct_names, load_assumption
from l1.symmetry import Symmetries

from .common import REPO, book_counts, import_readonly

FOLDER = "E1"
CONDITIONS = ("sym", "c1", "c2")
SIZES = ("S", "M", "L")
FIRST_PERSON = ("i", "me", "my")
RING_LISTS = ("LIVES", "WELL", "TOWER", "COLOUR", "EGO", "EGO_COLOUR", "C1")

# Reading B: what each list of templates states, as a record of L1.
READING_B = {
    "subclass": "every {a} belongs to {b} .",
    "classattr": "every {a} has {v} {attr} .",
    "member": "{x} belongs to {c} .",
    "attr": "{x} has {v} {attr} .",
    "near": "{x} near {y} .",
    "part_of": "{x} partof {y} .",
    "parent_of": "{x} parentof {y} .",
    "owns": "{x} owns {y} .",
    "trades_with": "{x} tradeswith {y} .",
    "above": "{x} above {y} .",
    "LIVES": "{n} livesin h{k} .",
    "WELL": "h{k} haswell .",
    "TOWER": "h{k} hastower .",
    "COLOUR": "h{k} colour {col} .",
    "EGO_COLOUR": "myhouse colour {col} .",
    "C1": "I is the same as {n} .",
}
READING_B_EGO = ["I besidewell .", "I besidewell .", "I towerleft .", "I towerleft .",
                 "I atdoor .", "I doorfacesring ."]
RELATIONS_B = {"has": 3, "near": 2, "partof": 2, "parentof": 2, "owns": 2, "tradeswith": 2,
               "above": 2, "livesin": 2, "haswell": 1, "hastower": 1, "colour": 2,
               "besidewell": 1, "towerleft": 1, "atdoor": 1, "doorfacesring": 1}

CANDIDATES = ("distinct_names", "i_lives_in_one_house", "one_resident_each", "one_colour_each",
              "i_is_a_resident", "myhouse_is_a_house")
FURTHER = ("distinct_names_except_first_person", "i_live_in_my_house")


@lru_cache(maxsize=None)
def templates():
    """Every template of `E1/world.py`: (list name, index, pattern, words)."""
    world = import_readonly(FOLDER, "world")
    lists = dict(world.TEMPLATES)
    for name in RING_LISTS:
        lists[name] = getattr(world, name)
    out = []
    for name, texts in lists.items():
        for index, text in enumerate(texts):
            words = text.split()
            parts = [f"(?P<{w[1:-1]}>\\S+)" if w.startswith("{") else re.escape(w) for w in words]
            out.append((name, index, re.compile(" ".join(parts)), words))
    return out


def read_line(raw: str):
    """The template a line is made from, with the fillers of its slots.

    One wording is made by two templates: `{x} trades with {y}` and
    `{y} trades with {x}` are the same words with the two fillers exchanged,
    so the text of a line does not say which of the two made it.  Such a line
    is read by the first template.  The body then holds that relation both
    ways round, which is what the book's lines say.
    """
    found = [(name, index, m.groupdict(), words)
             for name, index, pattern, words in templates()
             for m in [pattern.fullmatch(raw)] if m]
    if not found or len({name for name, _, _, _ in found}) != 1:
        raise ValueError(f"line made from {len(found)} templates of different relations: {raw!r}")
    return found[0]


def literal_record(name, index, slots, words):
    """Reading A: the template is its own relation."""
    relation = f"{name.lower()}{index}"
    parts = []
    for w in words:
        if w.startswith("{"):
            value = slots[w[1:-1]]
            parts.append(f"k{value}" if value.isdigit() else value)
        elif w in FIRST_PERSON:
            parts.append(w)
    return relation, parts


def templates_record(name, index, slots) -> str:
    """Reading B: the relation the template's list states."""
    if name == "EGO":
        return READING_B_EGO[index]
    return READING_B[name].format(**slots)


@lru_cache(maxsize=None)
def read_book(name: str):
    """Both readings of a book, each split into the ring part (the ring and
    the first-person sentences) and the part on the invented world."""
    path = f"{FOLDER}/books/{name}.txt"
    lines = (REPO / path).read_text(encoding="utf-8").splitlines()
    sha = sha256_of(REPO / path)
    a_relations, a_ring, a_world, b_ring, b_world = {}, [], [], [], []
    for raw in lines:
        list_name, index, slots, words = read_line(raw)
        ring = list_name in RING_LISTS
        relation, parts = literal_record(list_name, index, slots, words)
        a_relations[relation] = len(parts)
        (a_ring if ring else a_world).append((relation, parts))
        (b_ring if ring else b_world).append(templates_record(list_name, index, slots))
    a = {}
    for label, rows in (("ring", a_ring), ("world", a_world)):
        a[label] = [Atom("occurs", relation, tuple(parts)) for relation, parts in rows]
    b = {label: [parse_record(l, RELATIONS_B) for l in rows] for label, rows in (("ring", b_ring), ("world", b_world))}
    return {
        "path": path, "sha256": sha, "lines": len(lines),
        "A": {"relations": a_relations,
              "ring": make_body(f"{name} (reading A, ring part)", {w: n for w, n in a_relations.items()
                                                                   if any(w == r.relation for r in a["ring"])},
                                a["ring"], sha),
              "whole": make_body(f"{name} (reading A)", a_relations, a["ring"] + a["world"], sha),
              "world_tokens": _tokens(a["world"])},
        "B": {"ring": make_body(f"{name} (reading B, ring part)", RELATIONS_B, b["ring"], sha),
              "whole": make_body(f"{name} (reading B)", RELATIONS_B, b["ring"] + b["world"], sha),
              "world_tokens": _tokens(b["world"])},
    }


def _tokens(records) -> frozenset:
    out = set()
    for r in records:
        from l1.language import element_tokens
        out |= element_tokens(r)
    return frozenset(out)


def assumption_for(ring, name: str, residents, houses):
    """The named assumption `name`, written for the tokens of a book's ring part (section 6.3)."""
    if name == "distinct_names":
        return distinct_names(ring)
    if name == "distinct_names_except_first_person":
        return load_assumption(name, tokens=tuple(t for t in ring.member_tokens() if t not in ("I", "myhouse")))
    if name == "i_is_a_resident":
        return load_assumption(name, subject="I", candidates=residents)
    if name == "myhouse_is_a_house":
        return load_assumption(name, subject="myhouse", candidates=houses)
    return load_assumption(name)


@lru_cache(maxsize=None)
def ring_analysis_b(ring, condition: str) -> dict:
    """Reading B, ring part: whom `I` names, the symmetries, and for the
    red-house condition the search over combinations of assumptions."""
    residents = tuple(sorted({r.args[0] for r in ring.records if getattr(r, "relation", "") == "livesin"}))
    houses = tuple(sorted({r.args[1] for r in ring.records if getattr(r, "relation", "") == "livesin"}))
    out = {"records": len(ring.records), "element_tokens": len(ring.element_tokens()),
           "residents": list(residents), "houses": list(houses)}
    analysis = Analysis(ring, DEFAULT, "S")
    out["in_conflict"] = analysis.conflict is not None

    def whom(space_):
        a = Analysis(ring, space_, "S")
        return {n: a.status(Atom("same", "", tuple(sorted(("I", n))))).text() for n in residents}

    out["whom_I_names"] = {
        "default": whom(DEFAULT),
        "distinct_names": whom(Space((distinct_names(ring),))),
        "distinct_names_except_first_person": whom(Space((assumption_for(
            ring, "distinct_names_except_first_person", residents, houses),))),
    }
    symmetries = Symmetries(ring)
    out["tokens_exchanged_by_symmetries"] = [list(g) for g in symmetries.exchanged_groups()]
    out["a_symmetry_exchanges_I_with_a_resident"] = any(symmetries.exchanges("I", n) for n in residents)

    if condition == "c2":
        red_house = [r.args[0] for r in ring.records
                     if getattr(r, "relation", "") == "colour" and r.args[1] == "red" and r.args[0] != "myhouse"]
        owner = [r.args[0] for r in ring.records
                 if getattr(r, "relation", "") == "livesin" and r.args[1] in red_house]
        item = Atom("same", "", tuple(sorted(("I", owner[0]))))
        out["red_house"], out["its_resident"] = red_house, owner
        out["item"] = item.text()

        def search(names):
            outcome = {}
            for size in range(len(names) + 1):
                for combo in combinations(names, size):
                    space_ = Space(tuple(assumption_for(ring, n, residents, houses) for n in combo))
                    outcome[combo] = Analysis(ring, space_, "S").status(item).text()
            derivable = [c for c, v in outcome.items() if v == "derivable"]
            smallest = sorted((c for c in derivable if not any(set(d) < set(c) for d in derivable)),
                              key=lambda c: (len(c), c))
            refuted = [c for c, v in outcome.items() if "assumption refuted" in v]
            return {"combinations_tried": len(outcome),
                    "smallest_combinations_under_which_it_is_derivable": [list(c) for c in smallest],
                    "combinations_under_which_it_is_derivable": len(derivable),
                    "combinations_under_which_it_is_excluded": sum(v == "excluded" for v in outcome.values()),
                    "combinations_refuted": len(refuted),
                    "smallest_refuted_combinations": [list(c) for c in sorted(
                        (c for c in refuted if not any(set(d) < set(c) for d in refuted)),
                        key=lambda c: (len(c), c))]}

        out["the_six_candidate_assumptions"] = search(CANDIDATES)
        out["with_two_further_assumptions"] = dict(
            candidates=list(CANDIDATES + FURTHER), **search(CANDIDATES + FURTHER))
    return out


@lru_cache(maxsize=None)
def ring_analysis_a(ring) -> dict:
    """Reading A, ring part: whether anything about whom `i` names is derivable."""
    analysis = Analysis(ring, DEFAULT, "S")
    others = [t for t in ring.member_tokens() if t != "i"]
    statuses = {t: analysis.status(Atom("same", "", tuple(sorted(("i", t))))).text() for t in others}
    return {"records": len(ring.records), "element_tokens": len(ring.element_tokens()),
            "relations": len(ring.relations), "in_conflict": analysis.conflict is not None,
            "i_is_the_same_as": statuses,
            "derivable_about_whom_i_names": sorted(t for t, v in statuses.items() if v == "derivable")}


def analyse_book(condition: str, size: str, owner: int) -> dict:
    """Both readings of one book of E1, with the analysis of its ring part (section 11.3; clause 5.2)."""
    name = f"{condition}_{size}_o{owner}"
    book = read_book(name)
    out = {"book": book["path"], "sha256": book["sha256"], "condition": condition, "size": size,
           "owner": owner, "lines": book["lines"]}
    for reading in ("A", "B"):
        whole, ring = book[reading]["whole"], book[reading]["ring"]
        counts = book_counts(whole, book["path"])
        block = {"records": counts["records"], "element_tokens": counts["element_tokens"],
                 "in_conflict": counts["in_conflict"],
                 "ring_part_shares_no_element_token_with_the_rest":
                     not (set(ring.element_tokens()) & book[reading]["world_tokens"])}
        if reading == "A":
            block["relations"] = len(book["A"]["relations"])
            block["ring_part"] = ring_analysis_a(ring)
        else:
            block["space"] = ["e1_templates"]
            block["ring_part"] = ring_analysis_b(ring, condition)
        out[f"reading_{reading}"] = block
    return out


def owners_of(condition: str, size: str) -> list:
    """The numbers k of the books `o{k}` that exist for a condition and a size (section 11.3)."""
    books = sorted((REPO / FOLDER / "books").glob(f"{condition}_{size}_o*.txt"))
    return sorted(int(p.stem.rsplit("_o", 1)[1]) for p in books)


def orders_check(condition: str, size: str) -> dict:
    """Section 11.3, point 4: whether the books of one condition and size
    give the same body as a set of records."""
    owners = owners_of(condition, size)
    out = {"books": [f"{condition}_{size}_o{k}" for k in owners]}
    for reading in ("A", "B"):
        sets = [frozenset(read_book(f"{condition}_{size}_o{k}")[reading]["whole"].records) for k in owners]
        out[f"reading_{reading}_same_set_of_records"] = len(set(sets)) == 1
        out[f"reading_{reading}_records"] = sorted({len(s) for s in sets})
    texts = {(REPO / FOLDER / "books" / f"{condition}_{size}_o{k}.txt").read_text() for k in owners}
    out["different_orders_of_lines"] = len(texts)
    return out


def analyse_size(size: str) -> dict:
    """Every book of one size (section 11.3)."""
    out = {"size": size, "books": {}, "orders": {}}
    for condition in CONDITIONS:
        for owner in owners_of(condition, size):
            out["books"][f"{condition}_{size}_o{owner}"] = analyse_book(condition, size, owner)
        out["orders"][condition] = orders_check(condition, size)
    return out
