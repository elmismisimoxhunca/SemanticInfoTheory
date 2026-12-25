"""Runs the cases of Part A (section 9 of SPEC.md) and writes
`results/part_a.json`.

    python run_part_a.py

The same cases are run by the tests (`python -m pytest`).  This script adds,
for each case, which working conventions its answer depends on: the case is
run again with each convention switched off, and the conventions whose
absence changes the answer are listed.
"""
from __future__ import annotations

from dataclasses import replace
import re
import sys
import time

sys.dont_write_bytecode = True

import part_a
import properties
from l1 import BODIES, RESULTS
from l1.results import header, sha256_of, write_json
from l1.status import CONVENTIONS

# switch -> (the convention's name, the kinds of case it can bear on)
SWITCHES = {
    "w1_witness_may_be_derived": ("W1", ("may", "says")),
    "w2_kinds_may_be_derived": ("W2", ("may", "says")),
    "w3_place_may_be_left_out": ("W3", ("may", "says")),
    "w4_place_may_keep_its_element": ("W4", ("may", "says")),
    "w5_count_only_what_could_differ": ("W5 (only what the body shows could be otherwise)", ("load", "threshold")),
    "w5_relation_word_counts_once": ("W5 (a relation word counts once)", ("load", "threshold")),
    "w7_relation_words_exchanged": ("W7 (relation words exchanged)", ("symmetry",)),
    "w8_kind_through_members": ("W8", ("may", "says")),
    "w9_no_closed_occurrences": ("W9", ("says",)),
    "w10_rules_only": ("W10", ("same",)),
}
APPLIED = {
    "may": ["W1", "W2", "W3", "W4", "W8"], "says": ["W1", "W2", "W3", "W4", "W8", "W9"],
    "load": ["W5", "W6"], "threshold": ["W5", "W6"], "same": ["W10"], "symmetry": ["W7"],
    "status": [], "conflict": [], "reader": [],
}
BODY_NAMES = sorted(p.stem for p in BODIES.glob("*.txt"))


def plain(value):
    """A value as JSON can hold it."""
    if isinstance(value, dict):
        return {str(k): plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple, set, frozenset)):
        items = [plain(v) for v in value]
        return sorted(items, key=repr) if isinstance(value, (set, frozenset)) else items
    return value


def main() -> None:
    """Run every case, find which answers depend on which convention, check the properties of section 9.8, and write the file."""
    started = time.time()
    entries, answers = [], {}
    for case in part_a.CASES:
        out = case.run()
        answers[case.id] = out["answer"]
        files = {n: sha256_of(BODIES / f"{n}.txt") for n in BODY_NAMES
                 if re.search(rf"(?<![A-Za-z0-9_]){re.escape(n)}(?![A-Za-z0-9_])", case.body)}
        entry = {
            "id": case.id, "section": case.section, "ruling": case.ruling, "kind": case.kind,
            "body": case.body, "body_files_sha256": files, "space": case.space,
            "question": case.question, "expected": case.expected,
            "source_of_expected": case.source, "row_of_decided_table": case.table_row,
            "prediction_tested": case.predicted, "pointer_into_DISCREPANCIES": case.discrepancy,
            "supplementary": case.supplementary,
            "program": plain(out),
            "working_conventions_applied": APPLIED[case.kind],
            "answer_changes_without": [],
        }
        entries.append(entry)
        print(("  " if out["agrees"] in (True, None) else "X ") + case.id, flush=True)

    # Which answers depend on which convention.
    depends = {}
    by_id = {e["id"]: e for e in entries}
    for switch, (name, kinds) in SWITCHES.items():
        without = replace(CONVENTIONS, **{switch: False})
        changed = []
        for case in part_a.CASES:
            if case.kind in kinds:
                answer = case.run(without)["answer"]
                if plain(answer) != plain(answers[case.id]):
                    changed.append({"case": case.id, "with": plain(answers[case.id]), "without": plain(answer)})
                    by_id[case.id]["answer_changes_without"].append(name)
        depends[name] = {"switch": switch, "cases_tried": sum(c.kind in kinds for c in part_a.CASES),
                         "answers_that_change_without_it": changed}
        print(f"without {name}: {len(changed)} answers change", flush=True)

    summary = properties.run()
    for number, found in summary["properties"].items():
        print(f"property {number}: {found['checks']} checks, {len(found['failures'])} failures", flush=True)

    decided = [e for e in entries if e["expected"] is not None]
    content = header("Part A: the cases of section 9 of SPEC.md")
    content.update({
        "cases": entries,
        "counts": {
            "cases": len(entries),
            "with_an_expected_answer": len(decided),
            "program_agrees": sum(e["program"]["agrees"] is True for e in decided),
            "program_differs": [e["id"] for e in decided if e["program"]["agrees"] is False],
        },
        "out_of_scope": [{"row": row, "why": why} for row, why in part_a.OUT_OF_SCOPE],
        "working_conventions": depends,
        "properties_of_section_9_8": summary,
        "recoding_seed": part_a.RECODING_SEED,
    })
    write_json(RESULTS / "part_a.json", content)
    print(f"wrote results/part_a.json in {time.time() - started:.0f} s "
          f"(the time is not written into the file)")


if __name__ == "__main__":
    main()
