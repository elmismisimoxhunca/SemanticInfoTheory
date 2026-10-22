# E19b local execution interface

Prepared only in this directory on Adaluuu from repository HEAD `a76e797`.
E19 and all prior tracked/untracked archives are untouched. No cloud, dependency
upgrades, service changes or pushes are part of this pipeline.

## Design / files

- `config.json` fixes 16 fresh worlds × prose/emoji × R/S/U = 96 runs,
  60,000 steps, checkpoint interval 2,000. Architecture and AdamW settings are
  E19's (ctx64/batch64). Six runs per world share training seed, scene order,
  one joint 17,787-token vocabulary and parameter count. Calibration world -1
  contributes vocabulary but never main observations.
- `reference.py`/`build.py` implement E19 prose templates and a reversible
  arbitrary emoji-sequence label mapping **plus role-first property ordering**.
  Every whitespace-separated emoji sequence is one symbol; records have five
  tokens and context queries eighteen in both encodings. This is a
  glyph+ordering contrast, **not a segmentation experiment**.
- Mechanical decoders compare full membership/assignment dictionaries; each
  encoding has matched R/S/U histograms. Withheld conclusions are omitted.
  World-namespaced identities are fresh, distinct across worlds and from E19.
  All four input cells are worked: this is not unseen-cell transfer.
- `learner.py` receives only books, the common vocabulary and target-free
  queries. Identical queries across R/S/U within encoding. Query indices,
  family/item identifiers and binary candidate meanings align across encodings.
  `model.py` is copied unchanged from E19.
- `statistics_plan.py`, `SPEC.md`, `power.py` and statistics tests have a separate
  owner. Analyzer calls `decide(world_rows, agreement_rows)` at fixed final60k.
  It also records every checkpoint's per-item scores/choices and cross-encoding
  agreement/mismatch query+item IDs for all families and all four input cells,
  including descriptive direct and U results.

## Precision chosen before calibration

CUDA BF16 autocast for training forward/loss, FP32 model parameters, gradients
and AdamW state. Scoring is outside autocast in FP32. TF32 and reduced-precision
GEMM reductions are disabled; matmul precision highest; cuDNN benchmarking off;
four CPU threads. Both encodings use identical settings, including the full
training warmup. No settings/threshold changes based on calibration outcomes.
GPU UUID, driver, compute capability, Python binary hash, installed package versions,
PyTorch build, CUDA/cuDNN, device name/memory and precision flags are sealed in
`runtime.json` and compared to the live runtime on every entry/resume and run.
The parent queries native BF16 support through NVIDIA-SMI compute capability,
not a CUDA initialization API; its own PID must have no competing compute context.

## Parent-only execution

Build and CPU tests are permitted now; **calibration and main launch remain the
parent's responsibility**. Use an inspectable persistent BB terminal, e.g.:

```
cd /home/adaly/projects/SemanticInfoTheory/E19b
../.venv/bin/python launch.py auto
```

`auto` obtains CPU acceptance if absent, checks local device/resources, writes
`runtime.json` and `PRECALIBRATION.json`, runs six world--1/300-step smokes, checks
all prospective operational gates, creates `FREEZE.json`, then automatically
starts the sequential fixed96 main grid. Missing SPEC/power inputs, stale tests,
any failed operational gate or any hash/runtime drift fail closed. It never
modifies thresholds, existing records or workloads. `launch.py prepare` seals
only; `run.py smoke` performs only calibration after that seal.

Operational gates: finite loss/scoring/parameters/optimizer, at least 30% loss
reduction (first20 mean versus final EMA) in **all six** smoke runs; slowest-run
training/evaluation extrapolation for all96 ≤120h; measured peak reserved VRAM
≤ initially available VRAM; no competing compute at start/end and each100 steps;
fixed GPU/software/precision metadata. Polling cannot establish absence of a
process that starts and exits entirely between resource checks. Time estimate is
an operational projection, not a guarantee. No recovery statistic is calculated
or retained from calibration (only finite/loss/timing/provenance).

`archive_baseline.json` binds five original archive manifest hashes and their
425 original file hashes. `integrity.py` verifies them, recorded root RevB
protocol/freeze/supplement-V3 hashes and .sha256 files, and clean tracked archive
worktree/index diffs before calibration, main and resume. It never writes to
archives. `generation.json` attests exact regeneration of every book, query,
target, world, plan, vocabulary and audit; it explicitly binds generator sources,
config, empty scientific argument set, Python binary and generation dependencies.
All generation-affecting settings are in frozen config/source; the CLI accepts
only build/attest modes, not scientific overrides.

`PRECALIBRATION.json` binds every scientific source, test, input, SPEC and power
assessment plus CPU acceptance, runtime, archive baseline and generation
attestation. Scientific Markdown is explicitly SPEC.md/README.md; analysis-generated
report.md is excluded and regression-tested so post-audit output cannot invalidate
the scientific seal. `FREEZE.json` additionally binds
smoke and runtime assessment. Both are write-once and validated on use. Input
build and atomic record creation refuse overwrite. Resume validates completed
records against the plan/seals/runtime and starts an interrupted unsaved run
anew from its paired seed; it does not reuse partially trained model state.
Temporary crash files remain untouched and are never interpreted as results.

Main terminal logs expose no run identity/count/step/rate. At the parent's
explicit follow-up request, `results/blindedprogress.json` reports operational
phase, completed counts, current steps and timing only; it contains no run identity,
encoding, arm, loss, choice, target, score or recovery statistic. This operational
telemetry replaces the initial all-progress-hidden request; scientific outcomes
remain blinded. Run records are private-by-protocol, not encrypted; do not browse
them before whole-grid completion.
`analyze.py` releases nothing until all96 records and regenerated inputs audit.
No post-calibration threshold changes, checkpoint selection or partial verdicts.

## Verification commands

```
../.venv/bin/python -m unittest discover -s tests -v
../.venv/bin/python launch.py test  # writes immutable acceptance.json
../.venv/bin/python freeze.py preverify
../.venv/bin/python freeze.py verify
```

The last two commands require parent-created seals. No GPU calibration or main
outcomes have been used to construct this implementation.
