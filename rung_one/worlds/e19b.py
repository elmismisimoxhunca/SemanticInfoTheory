"""Part B, section 11.2: E19 across two encodings (`E19b/`).

The same worlds in two encodings, `prose` and `emoji`.  A prose line is a
record of L1 as it stands.  An emoji line has five tokens, each a run of
glyphs with no space in it; `belongs`, `to`, `has` and `.` are written in
glyphs too, and a `has` line puts the role first.

`E19b/reference.py` is used only for two things, as section 11.2 allows: to
read the emoji books into L1 bodies (which glyph tokens stand for `belongs`,
`to`, `has` and `.`), and to pair each token with its counterpart in the
other encoding.  Statuses are then computed from each body on its own.

This is clause 4.2 on the experiment's own books: what records fix is
unchanged by recoding.
"""
from __future__ import annotations

import json

from l1.language import make_body, parse_record
from l1.results import sha256_of
from l1.status import DEFAULT, Space

from .common import REPO, SEED, book_counts, faster_path_check, import_readonly, statuses_in, tally
from .e19 import FAMILY, family_for, layout, read_book

FOLDER = "E19b"
WORLDS = list(range(16)) + [-1]
ARMS = ("R", "S", "U")
ENCODINGS = ("prose", "emoji")


def read_emoji_book(name: str, mapping: dict):
    """An emoji book as an L1 body.  `mapping` is the experiment's own table
    from prose labels to glyph tokens; only the four structural labels are
    looked up in it.  Every other glyph token is kept as it is written."""
    path = f"{FOLDER}/books/{name}.txt"
    text = (REPO / path).read_text(encoding="utf-8")
    belongs, to, has, stop = mapping["belongs"], mapping["to"], mapping["has"], mapping["."]
    relations = {has: 3}
    records = []
    for raw in text.splitlines():
        w = raw.split()
        if len(w) != 5 or w[4] != stop:
            raise ValueError(f"{path}: not a record of five tokens: {raw!r}")
        if w[1] == has:
            # role first in this encoding: ROLE has SUBJECT MARK .
            records.append(parse_record(f"{w[2]} {has} {w[0]} {w[3]} .", relations))
        elif w[1] == belongs and w[2] == to:
            records.append(parse_record(f"{w[0]} belongs to {w[3]} .", relations))
        else:
            raise ValueError(f"{path}: unknown record: {raw!r}")
    return make_body(name, relations, records, sha256_of(REPO / path)), path


def analyse_world(n: int) -> dict:
    """One world in both encodings and all three arms, compared item for item (section 11.2; clause 4.2)."""
    reference = import_readonly(FOLDER, "reference")
    world = json.loads((REPO / FOLDER / "oracle" / f"world_{n}.json").read_text())
    roles, marks = world["roles"], world["marks"]
    mapping = reference.label_map(world)          # prose label -> glyph token
    out = {"world": n, "books": {}, "the_two_encodings_compared": {}}
    for arm in ARMS:
        per_encoding = {}
        for encoding in ENCODINGS:
            name = f"w{n}_{encoding}_{arm}"
            if encoding == "prose":
                body, path, _ = read_book(FOLDER, name)
                say = lambda token: token
                has = "has"
            else:
                body, path = read_emoji_book(name, mapping)
                say = mapping.__getitem__
                has = mapping["has"]
            here_roles = [say(r) for r in roles]
            here_marks = [[say(m) for m in pair] for pair in marks]
            kind_of, mark, withheld, worked, combination = layout(body, here_roles, has)
            items = [body.item(f"{e} {has} {here_roles[2]} {m}") for e in withheld for m in here_marks[2]]
            family = family_for(here_roles, here_marks, has)
            block = book_counts(body, path)
            block.update(world=n, arm=arm, encoding=encoding, withheld_entities=len(withheld))
            block["default"] = statuses_in(body, DEFAULT, items)
            block[FAMILY] = statuses_in(body, Space((family,)), items)
            for space_name in ("default", FAMILY):
                if "statuses" in block[space_name]:
                    block[space_name]["tally"] = tally(block[space_name]["statuses"])
            pool = list(items)
            pool += [body.item(f"{e} {has} {here_roles[2]} {m}") for e in worked for m in here_marks[2]]
            pool += [body.item(f"{e} belongs to {kind_of[e]}") for e in kind_of]
            block["faster_path_against_engine_S"] = faster_path_check(
                body, DEFAULT, pool, SEED + 1000 * (n + 1) + 10 * ARMS.index(arm) + ENCODINGS.index(encoding))
            per_encoding[encoding] = block
            out["books"][f"{encoding}_{arm}"] = block

        # Item for item, once tokens are paired.
        compared = {}
        prose, emoji = per_encoding["prose"], per_encoding["emoji"]
        for space_name in ("default", FAMILY):
            a, b = prose[space_name], emoji[space_name]
            if "statuses" not in a or "statuses" not in b:
                compared[space_name] = {"both_refuted": a.get("fits") is False and b.get("fits") is False,
                                        "prose_fits": a.get("fits"), "emoji_fits": b.get("fits")}
                continue
            same, differ = 0, []
            for text, status in a["statuses"].items():
                tokens = text.split()
                paired = " ".join(mapping[t] for t in tokens)
                if b["statuses"].get(paired) == status:
                    same += 1
                else:
                    differ.append({"item": text, "prose": status, "emoji": b["statuses"].get(paired)})
            compared[space_name] = {"items": len(a["statuses"]), "coincide": same, "differ": differ,
                                    "same_number_of_items": len(a["statuses"]) == len(b["statuses"])}
        compared["records"] = [prose["records"], emoji["records"]]
        compared["element_tokens"] = [prose["element_tokens"], emoji["element_tokens"]]
        out["the_two_encodings_compared"][arm] = compared
    return out
