# E1 — Self-location: complete experimental record

**Status:** 300/300 planned runs completed; freeze and audit passed; no run errors. The complete report is [`report.md`](report.md). The preregistered instructions are [`E1_IMPLEMENTATION_SPEC.md`](E1_IMPLEMENTATION_SPEC.md).

| Learner | Symmetric hits | Primary p-value | C1 hits | C2 hits | Prespecified verdict |
| --- | ---: | ---: | ---: | ---: | --- |
| N-gram | 15/120 | 0.54125584 | 15/15 | 2/15 | PREDICTION HOLDS; apparatus validated |
| Transformer | 12/120 | 0.83276642 | 15/15 | 3/15 | PREDICTION HOLDS; apparatus validated |

Both shards ran **sequentially on one RTX 4060 Ti 8 GB**, with the owner's authorization, instead of on the two specified machines. Model, data, seeds, plan, and scoring rules were not changed. C2 was not recovered; the verdict supports only the specific E1 prediction and its direct-identity C1 control, not a general impossibility claim.

## Original data and verification

- [`books/`](books/) — every original generated book, including all eight symmetric owners per size and both controls.
- [`results/results_shard0.jsonl`](results/results_shard0.jsonl), [`results/results_shard1.jsonl`](results/results_shard1.jsonl) — original per-run records (200 + 100 lines, including log-probabilities and transformer hidden vectors).
- [`results/results_all.jsonl`](results/results_all.jsonl) — merged 300-run dataset.
- [`results/smoke.jsonl`](results/smoke.jsonl) — original pre-freeze smoke output (4 runs; excluded from analysis).
- [`FREEZE.json`](FREEZE.json), [`audit_build.json`](audit_build.json), [`plan.json`](plan.json), [`vocab.json`](vocab.json), [`probes.json`](probes.json), [`config.json`](config.json) — integrity record and exact inputs.
- [`report.md`](report.md) — full audit, statistics, hardware, token counts, and verdicts.
- `*.py`, [`tests/`](tests/) — frozen implementation and tests. Two pre-existing repository test files are included because they were present in the frozen `tests/` inventory.

From this directory, install the four packages listed in the spec and run `python freeze.py verify` to validate the snapshot against the original SHA-256 digest. To rerun E1-specific acceptance tests, run `python -m unittest discover -s tests -p test_e1.py`. The top-level E1 working files remain in place as well, so their original freeze verification continues to work. Do not rerun training into these committed result files.
