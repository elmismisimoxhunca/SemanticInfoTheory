# SemanticInfoTheory

A theory of what a text says, by Sebastián Enrique Rodrigo, with the experiments that test it and the record of how it was decided.

Its postulate, in the words of the theory file:

> Glyphs and words have no meaning in themselves. Meaning resides in the structure of relations among them. Every learner, whether infant, castaway or language model, does the same thing: it extracts that structure.

The theory states what a body of records fixes: which items are derivable from it, which are excluded and which are independent; what a span says; how much load it carries; and how much text settles a class of items. It also states what no reader can obtain from the records. That readers do extract what the records fix is not a claim of the theory. It is the claim of the experimental programme, and each experiment says in advance what would count against it.

## Where things stand (25 December 2026)

- **The theory** is in [`THEORY.md`](THEORY.md). It is the authoritative summary.
- **Eleven rulings** fix its definitions. They were adopted by the author between 17 and 25 December 2026 and are in [`meaning_theory/RULINGS.md`](meaning_theory/RULINGS.md), each with the cases it decides and how it was reached. The terms are in [`meaning_theory/GLOSSARY.md`](meaning_theory/GLOSSARY.md).
- **The proofs, first stage**, are in [`lean/`](lean/): the statuses, conflict, the limit, recoding, symmetry and counting, checked by machine. Their report is [`lean/REPORT.md`](lean/REPORT.md).
- **Rung one**, a program that computes what the rulings define for a small controlled language and re-examines the finished experiments, is in [`rung_one/`](rung_one/). Its report is [`rung_one/REPORT.md`](rung_one/REPORT.md).
- **Known to be wrong or unsettled in both**, as of 25 December 2026. The program and the proofs were written to instructions drafted by an assistant on 21 December, before rulings 10 and 11 and the corollaries. Neither has been corrected yet.
  1. *A relation is tied to its word, not to the element the word stands for.* Corollary 2 in the rulings sheet says the opposite. This is in the program and in the proofs. No book of the experiments states that two relation words are the same, so no result on them turns on it.
  2. *A name in a possibility is read as if it could be a kind.* So "Fido does not bite Tom" does not exclude "Fido could bite Tom" in the program. This changes one decided case and is in the program only.
  3. *The load figures are not settled.* They rest on a way of counting that the author has not decided. This includes the load of 7 reported for the four worked examples of E19. That four worked examples settle a world of E19, and that no three do, does not depend on the count.
- **Not affected by those three points:** the statuses the program reports for the books of E1, E19, E19b and the pilot.
- **Experiments** completed so far are listed below. Two more are proposed and will be chartered after rung one: E20, on merged elements and hallucination, and E21, on the least number of worked examples a learner needs. Both are described in the programme table of the theory file.

## How the work is made public

- **A book** will state the theory.
- **Contests** test the power of the theory, on what each contest scores.
- **This repository** carries the documentation and what is needed to reproduce. It is also the dated record of what was decided and when.

Everything is open, including any learner built on the theory and any recipe for building training text. See the licence at the end.

## Where to look

| To find | Read |
|---|---|
| The theory | `THEORY.md` |
| The rulings, the decided cases, the consequences awaiting proof, the hypothesis on hallucination | `meaning_theory/RULINGS.md` |
| The terms | `meaning_theory/GLOSSARY.md` |
| Rung one: the program, its instructions, its report | `rung_one/`, `rung_one/SPEC.md`, `rung_one/REPORT.md` |
| The proofs, first stage: the Lean files, their instructions, their report | `lean/`, `lean/SPEC.md`, `lean/REPORT.md` |
| The notes on the literature | `research_notes/`, `reports/` |
| Each experiment, with its frozen inputs, runs and report | `E1/`, `E1a/`, `E1a_long/`, `E23_pilot/`, `E19/`, `E19b/` |
| The first experiment, Block 01 | the `REVB_*` files, `PROTOCOL.md`, `DESIGN.md`, `revb_run/`, and the last section of this file |

## Experiments so far

Every measurement is mechanical, and every experiment was frozen before it ran. Exceptions are documented where they occurred.

- **E1, self-location (completed).** The complete record is in [`E1/`](E1/): original books and per-run data, frozen inputs, audit and report. All 300 planned runs completed without errors and passed the freeze and audit checks. Both learners met the prespecified verdict; neither recovered the derivable control. Both shards ran in sequence on one RTX 4060 Ti 8 GB with the author's authorization. The original E1 files also remain at the repository root to preserve verification of the frozen working tree. See [`E1/report.md`](E1/report.md).
- **E1a, rule-learning follow-up (completed; audit exception).** In [`E1a/`](E1a/). The direct identity control recovered 15 of 15, but worked rule examples did not produce held-out or narrator recovery at this scale. Read [`E1a/AUDIT_EXCEPTION.md`](E1a/AUDIT_EXCEPTION.md) alongside [`E1a/report_e1a.md`](E1a/report_e1a.md); the original failed-audit report is retained.
- **E1a-long, extended training (completed).** In [`E1a_long/`](E1a_long/). Individual items were recovered, but the prespecified held-out contrast narrowly missed α = 0.01 (p = 0.01206), and narrator recovery was 0 of 3 in the consistent condition. The prespecified reading is premises stored but not chained at 60,000 steps.
- **E2/E3 exploratory pilot (completed).** In [`E23_pilot/`](E23_pilot/). Stated items were recovered, but direct recovery of derivable items was not established (50.635% consistent against 50.439% scrambled). Stepwise scaffolding with the rule supplied recovered them; that does not show unprompted rule induction. The pilot is not a substitute for the full charters.
- **E19, body-dependent rule extraction (completed).** In [`E19/`](E19/). Recovery with premises in context was 89.844% under one rule, 87.256% under the opposing rule, and about 50% in the unstructured control. This supports body-dependent extraction within the declared four-input finite family. An early preview at 5 of 48 runs was authorized and is [documented](E19/EARLY_UNBLINDING_EXCEPTION.md).
- **E19b, E19 across two encodings (completed).** In [`E19b/`](E19b/). The full conjunction was not established: recovery was about 91% in prose against 67% and 58% in the second encoding, with stated items recovered almost perfectly in both. See [`E19b/report.md`](E19b/report.md).

Rung one has re-examined these against what the rulings say the books fix. Its report finds that the pilot's derivable items are derivable only under an assumption no record states, and that the narrator of E1's red-house condition is not derivable from the books as written.

## Working in this repository

- The experiment folders and the `REVB_*` files are frozen and bound by recorded hashes. Do not change them.
- The theory and every ruling are the author's. Wording drafted by an assistant is marked as such where it occurs.
- The theory uses no truth terms. Its documents speak of what is derivable, excluded or independent, and of what holds or fails in a structure.
- Agents working unattended follow the instructions in `rung_one/SPEC.md` or `lean/SPEC.md`, each in its own folder and on its own branch. `.bb/AGENTS.md` concerns Block 01 only.

## The first experiment: Block 01, the availability surface

The project began from a different hypothesis: that the shape of learnable symbol-level predictive information might found a theory of semantic information. Block 01 was a preregistered experiment measuring where predictive information becomes available in a symbol sequence as two reader budgets increase:

\[
A(k,n)=\frac{L_0(n)-L_k(n)}{n},
\]

where `k` is context length, `n` is sample exposure, and each reader is a fixed online Krichevsky–Trofimov predictor.

**Status.** The repository holds 90 of 90 Track A surfaces and 18 of 25 Track B surfaces. The theory file records the outcome as void: three correctness checks failed and the usefulness check failed. Its diagnosis is that the experiment measured expectedness over a short window of bytes, which is the wrong quantity on the wrong axis. No analysis report for Block 01 is in this repository. The independent implementation audit passed 219 of 219 checks, with no core-engine defect found.

What follows is kept for reproducibility. See also `MIGRATION.md`, `REVB_PROTOCOL.md`, `REVB_FREEZE.json` and `REVB_AUDIT.md`.

### Layout of the Block 01 files

- `src/`, `include/`, `tests/` — exact C++ KT engine, CLI, generators, and tests.
- `block01.py` — Python availability entry point.
- `scripts/` — frozen execution, analysis, cost, separability, and throttled-resume scripts.
- `audit/`, `design/` — independent references, audit scripts, and design evidence.
- `trackb/` — deterministic Track B acquisition and transformation code.
- `revb_run/track_a/surfaces/` — the 27 completed production surfaces.
- `artifacts/` — published audit evidence, status logs, provenance, and handoff material.
- `data/` — machine-local corpora; intentionally ignored by Git.

### Build and focused verification

A fresh source build is useful for portability checks, but it is **not** the binary frozen by the V3 execution supplement. Build it outside `build/`:

```bash
cmake -S . -B /tmp/SemanticInfoTheory-build -DCMAKE_BUILD_TYPE=Release
cmake --build /tmp/SemanticInfoTheory-build -j2
ctest --test-dir /tmp/SemanticInfoTheory-build --output-on-failure
```

Restore the exact frozen production binaries before running audits or continuing production:

```bash
rm -rf build
tar -xzf artifacts/origin-thread/block01-revb-core-release.tar.gz \
  build/kt_stream build/generate_corpus build/core_tests build/libblock01_kt.a
python3 - <<'PY'
import hashlib, json, pathlib
expected = json.load(open("REVB_EXECUTION_SUPPLEMENT_V3.json"))["release_binary_sha256"]
for name, digest in expected.items():
    assert hashlib.sha256(pathlib.Path(name).read_bytes()).hexdigest() == digest, name
print("frozen release hashes verified")
PY
./build/core_tests
python3 audit/run_engine_audit.py
python3 audit/run_generator_audit.py
python3 audit/run_trackb_audit.py
```

The audit commands expect the local Track B corpus snapshot described in `data/README.md`. Do not substitute a locally rebuilt executable for a V3-bound production run.

### Resume the frozen run

Run exactly one scoring pipeline at a time using the verified frozen binaries. The detached launcher places the orchestrator in its own session while the BB terminal tails its file-backed output; this prevents a BB host-daemon/PTY disconnect from killing the active scorer:

```bash
python3 scripts/start_revb_detached.py \
  --workspace . \
  --track-a-output-root revb_run/track_a \
  --track-b-corpus-root data/trackb_corpora \
  --track-b-output-root revb_run/track_b \
  --resource-log revb_run/reports/revb-resource-log.txt \
  --pid-file revb_run/reports/revb-orchestrator.pid \
  --console-log revb_run/reports/revb-orchestrator-console.log

pid=$(cat revb_run/reports/revb-orchestrator.pid)
tail --pid="$pid" -n 60 -F revb_run/reports/revb-orchestrator-console.log
```

The launcher refuses to start if this workspace already has a live orchestrator. The orchestrator validates and reuses complete surfaces, requires at least 32 GiB free for Track A and 128 GiB for Track B, validates each newly completed surface before removing any remaining scratch store, and resumes in frozen order. Long execution should run and remain inspectable in a persistent BB terminal.

### Data policy

Raw/generated corpora and multi-gigabyte exact-count stores are not committed. They are machine-local because they are reproducible or redistribution-sensitive, and because stores are disposable execution state. Hashes, manifests, source provenance, sidecars, completed surfaces, and all analysis code are committed.

No cross-track numerical comparison is valid: Track A uses alphabet 32 and Track B uses byte alphabet 256.

## Licence

Copyright © 2026 Sebastián Enrique Rodrigo. The software is under the GNU General Public License, version 3. Everything else is under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). See [`LICENSE`](LICENSE) and [`NOTICE.md`](NOTICE.md). Everything here is open, and what is built from it must be released on the same terms.
