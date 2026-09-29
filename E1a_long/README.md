# E1a-long — complete extended-training record

**Status:** 9/9 runs complete, frozen-input verification and audit passed, no recorded run errors. See the [full report](report.md) and [experiment spec](E1a_long_SPEC.md).

At 60,000 training steps, direct identity recovery was 3/3, while narrator recovery was 0/3 in both `k128` and `s128`. In `k128`, the model recovered all tested lane colours and residents (144/144 each); held-out speaker recovery was 31/48 versus 19/48 in `s128`. The one-sided contrast p-value was 0.01206, **above** the prespecified 0.01 threshold. The prespecified reading is **premises stored but not chained at 60,000 steps**. The narrator sample is descriptive only.

## Original data and provenance

- [`results/results.jsonl`](results/results.jsonl) — all nine original per-run records, including the in-memory probe outcomes stored at every 2,000-step checkpoint.
- [`results/smoke.jsonl`](results/smoke.jsonl) — two original pre-freeze smoke runs, excluded from analysis.
- [`results/run_console.log`](results/run_console.log), [`results/analysis_status.log`](results/analysis_status.log) — count-only progress and audit status. The ninth run was resumed after an interruption; the eight completed records were skipped, and the final audit found each planned ID exactly once.
- [`books/`](books/), [`vocab.json`](vocab.json), [`probes.json`](probes.json), [`plan.json`](plan.json), [`config.json`](config.json) — frozen inputs and probe definitions.
- [`FREEZE_E1a_long.json`](FREEZE_E1a_long.json), [`audit_inputs.json`](audit_inputs.json), [`report.md`](report.md) — freeze, input checks, and final audit/statistics.
- [`inputs.py`](inputs.py), [`learners.py`](learners.py), [`run.py`](run.py), [`analyze.py`](analyze.py), [`tests/`](tests/) — frozen generation, training, analysis, and tests.

With the E1 Python dependencies installed, run `python freeze.py verify` from this directory. The original E1a books and vocabulary are also verified against the frozen E1a snapshot by `inputs.py`. Do not rerun into the committed result file.
