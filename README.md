# SemanticInfoTheory

## E1 — Self-location (completed)

The complete E1 experiment, **original books and per-run data**, frozen inputs, smoke output, audit, and report are collected in **[`E1/`](E1/)**. All 300 planned runs completed without errors and passed the freeze/audit checks. Both learners met the prespecified E1 verdict, **PREDICTION HOLDS; apparatus validated**; neither recovered the derivable C2 control. See [`E1/report.md`](E1/report.md) for the statistics and limitations.

Both shards ran sequentially on one RTX 4060 Ti 8 GB with the owner's authorization, rather than on the two machines in the original spec. The original E1 files also remain at the repository root to preserve verification of the frozen working tree.

## E1a — Rule-learning follow-up (completed; audit exception)

The complete E1a follow-up—original books, all 90 raw runs, smoke output, frozen inputs, and reports—is in **[`E1a/`](E1a/)**. Its direct identity control recovered 15/15, but worked rule examples did not produce held-out or narrator recovery at this scale. The prescribed reading is a capacity limit, **subject to the explicitly documented owner-authorized post-freeze audit-only exception**. Read [`E1a/AUDIT_EXCEPTION.md`](E1a/AUDIT_EXCEPTION.md) alongside [`E1a/report_e1a.md`](E1a/report_e1a.md); the original failed-audit report is retained.

## E1a-long — Extended-training follow-up (completed)

The [complete nine-run E1a-long record](E1a_long/) includes the original 60,000-step runs, smoke output, frozen books and probes, audit, and [final report](E1a_long/report.md). The audit passed. Individual facts were recovered, but the prespecified held-out contrast narrowly missed α = 0.01 (p = 0.01206), and narrator recovery was 0/3 in the consistent condition. The prespecified reading is **premises stored but not chained at 60,000 steps**.

## E2/E3 exploratory pilot with E4 diagnostics (completed)

The [complete, audited pilot record](E23_pilot/) contains all 32 original runs, 16 paired worlds, frozen inputs, calibration smoke output, and the [final report](E23_pilot/report.md). Stated facts were recovered, but **direct recovery of derivable Neptune marks was not established** (50.635% consistent versus 50.439% scrambled). External stepwise scaffolding recovered the marks; it does not demonstrate unprompted rule induction. This pilot is not a substitute for the unavailable full E2/E3 charters.

## E19 — Body-dependent rule extraction (completed)

The [complete E19 record](E19/) contains 48 original R/S/U runs across 16 matched triplets, frozen inputs, reference checks, the [final report](E19/report.md), and world-level analysis. The audit passed, as did all four fixed tests and all stated capability gates. Context-assisted recovery was **89.844% for R**, **87.256% for the opposing S rule**, and approximately **50% for unstructured U**. This supports body-dependent extraction **within the declared four-input finite family**, not a general theory of meaning. The owner authorized an early correctness preview at 5/48 runs; [the exception is documented](E19/EARLY_UNBLINDING_EXCEPTION.md), and E19 was not fully blinded through completion.

## Block 01 — The Availability Surface

This repository contains a preregistered experiment for measuring where predictive information becomes available in a symbol sequence as two reader budgets increase:

\[
A(k,n)=\frac{L_0(n)-L_k(n)}{n},
\]

where `k` is context length, `n` is sample exposure, and each reader is a fixed online Krichevsky–Trofimov predictor. The experiment tests whether the resulting surface is determined by corpus structure or mainly by the reader.

## Scientific status

The experiment is **incomplete**. No Go/No-Go verdict has been reached.

- Track A: **27/90** frozen synthetic surfaces complete.
- Track B: **0/25** natural-corpus surfaces complete; all 25 input draws are locally preserved and hash-verified.
- Independent implementation audit: **219/219 checks passed**, with no core-engine bug found.
- Partial G3 results expose the preregistered phase-confound risk: the largest measured increment occurs at `k=1`, not consistently at the planted distance. This is a frozen experimental result, not permission to redesign the generator mid-run.

See `MIGRATION.md`, `REVB_PROTOCOL.md`, `REVB_FREEZE.json`, and `REVB_AUDIT.md` for the exact state and integrity boundaries.

## Repository layout

- `src/`, `include/`, `tests/` — exact C++ KT engine, CLI, generators, and tests.
- `block01.py` — Python availability entry point.
- `scripts/` — frozen execution, analysis, cost, separability, and throttled-resume scripts.
- `audit/`, `design/` — independent references, audit scripts, and design evidence.
- `trackb/` — deterministic Track B acquisition and transformation code.
- `revb_run/track_a/surfaces/` — the 27 completed production surfaces.
- `artifacts/` — published audit evidence, status logs, provenance, and handoff material.
- `data/` — machine-local corpora; intentionally ignored by Git.

## Build and focused verification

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

## Resume the frozen run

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

## Data policy

Raw/generated corpora and multi-gigabyte exact-count stores are not committed. They are machine-local because they are reproducible or redistribution-sensitive, and because stores are disposable execution state. Hashes, manifests, source provenance, sidecars, completed surfaces, and all analysis code are committed.

No cross-track numerical comparison is valid: Track A uses alphabet 32 and Track B uses byte alphabet 256.

## Licence

Copyright © 2026 Sebastián Enrique Rodrigo. The software is under the GNU General Public License, version 3. Everything else is under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). See [`LICENSE`](LICENSE) and [`NOTICE.md`](NOTICE.md). Everything here is open, and what is built from it must be released on the same terms.
