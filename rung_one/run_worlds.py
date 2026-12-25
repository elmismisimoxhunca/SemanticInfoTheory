"""Runs Part B (section 11 of SPEC.md) and writes one result file for each
experiment into `results/`:

    python run_worlds.py                 all four experiments
    python run_worlds.py e19 pilot       only those named

The experiments are E19 (`e19`), E19b (`e19b`), the E2/E3 pilot (`pilot`) and
E1 (`e1`).  Their folders are only read.  The work is spread over the
processor's cores; the result files do not depend on how it was spread, and
they carry no clock time, so two runs give identical files.
"""
from __future__ import annotations

import multiprocessing
import os
import sys
import time

sys.dont_write_bytecode = True

from l1 import ASSUMPTIONS, RESULTS
from l1.results import header, write_json


def _task(task):
    """One unit of work, run in a worker process."""
    kind = task[0]
    if kind == "e19":
        from worlds import e19
        return task, e19.analyse_world(task[1])
    if kind == "e19-threshold":
        from worlds import e19
        return task, e19.threshold_study(task[1], task[2])
    if kind == "e19b":
        from worlds import e19b
        return task, e19b.analyse_world(task[1])
    if kind == "pilot":
        from worlds import pilot
        return task, pilot.analyse_world(task[1])
    if kind == "e1":
        from worlds import e1
        return task, e1.analyse_book(*task[1:])
    if kind == "e1-orders":
        from worlds import e1
        return task, e1.orders_check(*task[1:])
    raise ValueError(task)


def tasks_for(experiment: str) -> list:
    """The units of work of one experiment (section 11)."""
    if experiment == "e19":
        from worlds import e19
        return [("e19", n) for n in e19.WORLDS] + [("e19-threshold", 0, "R")]
    if experiment == "e19b":
        from worlds import e19b
        return [("e19b", n) for n in e19b.WORLDS]
    if experiment == "pilot":
        from worlds import pilot
        return [("pilot", n) for n in pilot.WORLDS]
    if experiment == "e1":
        from worlds import e1
        out = []
        for size in e1.SIZES:
            for condition in e1.CONDITIONS:
                out += [("e1", condition, size, k) for k in e1.owners_of(condition, size)]
                out.append(("e1-orders", condition, size))
        return out
    raise ValueError(f"no experiment called {experiment}")


def statement_of(name: str) -> str:
    """The one-line statement of a named assumption, from its file (section 6.3)."""
    for raw in (ASSUMPTIONS / f"{name}.txt").read_text().splitlines():
        if raw.startswith("#statement"):
            return raw[len("#statement"):].strip()
    return ""


def world_key(n: int) -> str:
    """How a world is named in a result file."""
    return f"world_{n}"


# ----------------------------------------------------------------------------
# Putting each experiment's results together, with the counts the report uses
# ----------------------------------------------------------------------------

def assemble_e19(done: dict) -> dict:
    """Put the results of E19 together, with the counts the report uses (section 11.1)."""
    from worlds import e19
    worlds = {world_key(n): done[("e19", n)] for n in e19.WORLDS}
    summary = {}
    for arm in e19.ARMS:
        books = [worlds[world_key(n)]["books"][arm] for n in e19.WORLDS]
        assumed = [b[e19.FAMILY] for b in books]
        one = {
            "books": len(books),
            "records": sorted({b["records"] for b in books}),
            "element_tokens": sorted({b["element_tokens"] for b in books}),
            "books_in_conflict": sum(b["in_conflict"] for b in books),
            "default_space": _sum_tallies(b["default"].get("tally", {}) for b in books),
            "under_e19_rule_family": _sum_tallies(a.get("tally", {}) for a in assumed),
            "books_where_the_assumption_is_refuted": sum(a["fits"] is False for a in assumed),
            "faster_path_against_engine_S": _sum_checks(b["faster_path_against_engine_S"] for b in books),
        }
        stored = [b["comparison"]["stored_targets"] for b in books]
        solver = [b["comparison"]["experiment_solver"] for b in books]
        if all(isinstance(s, dict) for s in stored):
            one["stored_targets"] = {"items": sum(s["items"] for s in stored), "agree": sum(s["agree"] for s in stored)}
            one["experiment_solver"] = {"items": sum(s["items"] for s in solver), "agree": sum(s["agree"] for s in solver)}
        else:
            one["stored_targets"] = "not compared: the assumption is refuted"
            one["experiment_solver"] = {"books": len(solver), "agree": sum(bool(s["agree"]) for s in solver)}
        summary[arm] = one
    content = header("Part B, section 11.1: the worlds of E19")
    content.update({
        "experiment": "E19",
        "items": "for each withheld entity E and each of the two marks M of the third role: E has ROLE3 M",
        "named_assumptions": {e19.FAMILY: statement_of(e19.FAMILY)},
        "working_conventions": "none for the statuses; W5 and W6 for the loads in the threshold study",
        "summary_by_arm": summary,
        "threshold_study": done[("e19-threshold", 0, "R")],
        "worlds": worlds,
    })
    return content


def assemble_e19b(done: dict) -> dict:
    """Put the results of E19b together, with the counts the report uses (section 11.2)."""
    from worlds import e19b
    worlds = {world_key(n): done[("e19b", n)] for n in e19b.WORLDS}
    summary = {}
    for arm in e19b.ARMS:
        compared = [worlds[world_key(n)]["the_two_encodings_compared"][arm] for n in e19b.WORLDS]
        one = {"worlds": len(compared)}
        for space_name in ("default", e19b.FAMILY):
            blocks = [c[space_name] for c in compared]
            if all("items" in b for b in blocks):
                one[space_name] = {"items": sum(b["items"] for b in blocks),
                                   "coincide": sum(b["coincide"] for b in blocks),
                                   "differ": sum(len(b["differ"]) for b in blocks)}
            else:
                one[space_name] = {"worlds_refuted_in_both_encodings": sum(bool(b.get("both_refuted")) for b in blocks),
                                   "worlds_where_the_encodings_differ": sum(not b.get("both_refuted") and "items" not in b for b in blocks)}
        for encoding in e19b.ENCODINGS:
            books = [worlds[world_key(n)]["books"][f"{encoding}_{arm}"] for n in e19b.WORLDS]
            one[encoding] = {
                "books": len(books),
                "books_in_conflict": sum(b["in_conflict"] for b in books),
                "default_space": _sum_tallies(b["default"].get("tally", {}) for b in books),
                "under_e19_rule_family": _sum_tallies(b[e19b.FAMILY].get("tally", {}) for b in books),
                "books_where_the_assumption_is_refuted": sum(b[e19b.FAMILY]["fits"] is False for b in books),
                "faster_path_against_engine_S": _sum_checks(b["faster_path_against_engine_S"] for b in books),
            }
        summary[arm] = one
    content = header("Part B, section 11.2: E19 across two encodings (E19b)")
    content.update({
        "experiment": "E19b",
        "items": "as for E19, in each encoding; the two encodings are compared item for item once tokens are paired",
        "named_assumptions": {e19b.FAMILY: statement_of(e19b.FAMILY)},
        "working_conventions": "none",
        "summary_by_arm": summary,
        "worlds": worlds,
    })
    return content


def assemble_pilot(done: dict) -> dict:
    """Put the results of the pilot together, with the counts the report uses (section 11.4)."""
    from worlds import pilot
    worlds = {world_key(n): done[("pilot", n)] for n in pilot.WORLDS}
    spaces = ("default", "pilot_inheritance", "pilot_inheritance+one_mark_each+distinct_names")
    summary = {}
    for condition in pilot.CONDITIONS:
        books = [worlds[world_key(n)]["books"][condition] for n in pilot.WORLDS]
        one = {"books": len(books), "records": sorted({b["records"] for b in books}),
               "element_tokens": sorted({b["element_tokens"] for b in books}),
               "books_in_conflict": sum(b["in_conflict"] for b in books)}
        for label in spaces:
            blocks = [b[label] for b in books]
            one[label] = {
                "books_where_the_assumption_is_refuted": sum(b["fits"] is False for b in blocks),
                "neptune": _sum_tallies(b.get("tally_by_family", {}).get("neptune", {}) for b in blocks),
                "independent": _sum_tallies(b.get("tally_by_family", {}).get("independent", {}) for b in blocks),
            }
        one["pilot_inheritance+one_mark_each"] = {
            "books_where_the_assumption_is_refuted":
                sum(b["pilot_inheritance+one_mark_each"]["fits"] is False for b in books)}
        one["comparison"] = {}
        for key in books[0]["comparison"]:
            one["comparison"][key] = {k: sum(b["comparison"][key][k] for b in books)
                                      for k in books[0]["comparison"][key]}
        one["faster_path_against_engine_S"] = {
            "default": _sum_checks(b["faster_path_against_engine_S"]["default"] for b in books),
            "pilot_inheritance": _sum_checks(b["faster_path_against_engine_S"]["pilot_inheritance"] for b in books)}
        summary[condition] = one
    content = header("Part B, section 11.4: the E2/E3 pilot")
    content.update({
        "experiment": "E23_pilot",
        "items": "for every entity E of the neptune and independent families and each colour C: E has mark C",
        "named_assumptions": {n: statement_of(n) for n in ("pilot_inheritance", "one_mark_each", "distinct_names")},
        "working_conventions": "none",
        "summary_by_condition": summary,
        "worlds": worlds,
    })
    return content


def assemble_e1(done: dict) -> dict:
    """Put the results of E1 together, with the counts the report uses (section 11.3)."""
    from worlds import e1
    books = {f"{t[1]}_{t[2]}_o{t[3]}": r for t, r in done.items() if t[0] == "e1"}
    orders = {f"{t[1]}_{t[2]}": r for t, r in done.items() if t[0] == "e1-orders"}
    summary = {}
    for condition in e1.CONDITIONS:
        for size in e1.SIZES:
            mine = [b for name, b in sorted(books.items()) if b["condition"] == condition and b["size"] == size]
            ring_b = [b["reading_B"]["ring_part"] for b in mine]
            ring_a = [b["reading_A"]["ring_part"] for b in mine]
            one = {
                "books": len(mine),
                "ring_part_shares_no_element_token_with_the_rest": all(
                    b[f"reading_{r}"]["ring_part_shares_no_element_token_with_the_rest"]
                    for b in mine for r in ("A", "B")),
                "books_in_conflict": sum(b[f"reading_{r}"]["in_conflict"] for b in mine for r in ("A", "B")),
                "reading_B": {
                    "the_books_give_one_ring_part": len({str(r) for r in ring_b}) == 1,
                    "whom_I_names": ring_b[0]["whom_I_names"],
                    "tokens_exchanged_by_symmetries": ring_b[0]["tokens_exchanged_by_symmetries"],
                    "a_symmetry_exchanges_I_with_a_resident": ring_b[0]["a_symmetry_exchanges_I_with_a_resident"],
                },
                "reading_A": {
                    "relations_in_the_whole_book": sorted({b["reading_A"]["relations"] for b in mine}),
                    "relations_in_the_ring_part": sorted({r["relations"] for r in ring_a}),
                    "derivable_about_whom_i_names": sorted({t for r in ring_a for t in r["derivable_about_whom_i_names"]}),
                },
                "orders": orders[f"{condition}_{size}"],
            }
            if condition == "c2":
                for key in ("item", "the_six_candidate_assumptions", "with_two_further_assumptions"):
                    one["reading_B"][key] = ring_b[0][key]
            summary[f"{condition}_{size}"] = one
    content = header("Part B, section 11.3: the self-location experiment (E1)")
    content.update({
        "experiment": "E1",
        "items": "for each resident N: I is the same as N (reading B); i is the same as X (reading A)",
        "named_assumptions": {n: statement_of(n) for n in (
            "e1_templates", "distinct_names", "i_lives_in_one_house", "one_resident_each",
            "one_colour_each", "i_is_a_resident", "myhouse_is_a_house",
            "distinct_names_except_first_person", "i_live_in_my_house")},
        "working_conventions": "W7 for the symmetries",
        "summary_by_condition_and_size": summary,
        "books": dict(sorted(books.items())),
    })
    return content


def _sum_tallies(tallies) -> dict:
    out = {}
    for t in tallies:
        for k, v in t.items():
            out[k] = out.get(k, 0) + v
    return dict(sorted(out.items()))


def _sum_checks(checks) -> dict:
    out = {}
    for c in checks:
        for k, v in c.items():
            if isinstance(v, bool) or k == "seed":
                continue
            if isinstance(v, int):
                out[k] = out.get(k, 0) + v
            elif isinstance(v, list):
                out[k] = out.get(k, 0) + len(v)
    return dict(sorted(out.items()))


ASSEMBLE = {"e19": assemble_e19, "e19b": assemble_e19b, "pilot": assemble_pilot, "e1": assemble_e1}
ORDER = ("e19", "e19b", "pilot", "e1")          # the order of section 12


def main(argv) -> None:
    """Run the experiments named on the command line, or all four (section 11)."""
    chosen = [a for a in argv if not a.startswith("-")] or list(ORDER)
    workers = min(8, os.cpu_count() or 1)
    started = time.time()
    for experiment in ORDER:
        if experiment not in chosen:
            continue
        t0 = time.time()
        tasks = tasks_for(experiment)
        done = {}
        with multiprocessing.get_context("fork").Pool(workers) as pool:
            for task, result in pool.imap_unordered(_task, tasks):
                done[task] = result
                print(f"  {experiment}: {len(done)}/{len(tasks)} {task}", flush=True)
        write_json(RESULTS / f"{experiment}.json", ASSEMBLE[experiment](done))
        print(f"wrote results/{experiment}.json ({time.time() - t0:.0f} s)", flush=True)
    print(f"done in {time.time() - started:.0f} s (times are not written into the files)")


if __name__ == "__main__":
    main(sys.argv[1:])
