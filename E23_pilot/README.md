# E2/E3 pilot with E4 diagnostics

**Status: complete — 32/32 runs, audit passed, no missing records.** See [`report.md`](report.md) and [`results/analysis.json`](results/analysis.json). Direct Neptune recovery was not established (50.635% consistent versus 50.439% scrambled). Stated facts were recovered almost perfectly; 100% stepwise recovery is externally scaffolded retrieval, not latent rule induction.

Freeze digest: `406a898e0d9907447560bc26ed7c8966b8041a36e98bfc8d158e31f90a9038c6`.
The original 32 per-run records are in [`results/runs/`](results/runs/). The runner was interrupted and resumed; completed records were validated and skipped. The final audit passed.

See `SPEC.md` for the operational design and preregistered decision rules proposed and approved in the originating chat. The full original E2/E3 charters were not supplied; this is explicitly an exploratory pilot.

- 16 independent worlds, paired consistent/scrambled books, 32 fresh models, 60,000 steps each.
- Prospective world-level power scenarios: `power_assessment.json` (not trained-model results).
- 14 CPU acceptance tests passed: `acceptance.json`, `results/acceptance.log`.
- Separate calibration-world smoke passed: `results/smoke.json`; no Neptune or independent recovery inspected.
- Existing E1/E1a/E1a-long freezes still verify unchanged.
- Owner authorized stopping Einstein/BOINC. At the final check, the compute process and BOINC client had already exited; remaining boinctray was stopped. GPU verified idle before calibration and launch.
- Local idle llama-huihui.service was stopped under earlier GPU-release authorization, not disabled. Do not restart it during training without checking memory/compute contention.
- Uncontended calibration estimated 23.35 hours (32 runs, 60,000 steps each); completed-run training time was 25.95 GPU hours. Timing-only prelaunch evidence: `runtime_assessment.json`.

Prelaunch acceptance, calibration (world -1 only), freeze, production, and final audit are complete. The commands below document the original sequence; do NOT rewrite the freeze or rerun into archived results:

```
../.venv/bin/python -m unittest discover -s tests -v
../.venv/bin/python freeze.py write
../.venv/bin/python freeze.py verify
../.venv/bin/python launch.py
```

The count-only [`results/console.log`](results/console.log) records progress and interruptions. Completed records were written atomically into `results/runs/`; the runner's final audit generated the report and analysis. Manual analysis with `../.venv/bin/python analyze.py` refuses incomplete or malformed plans without reporting rates.

Do not modify any frozen input once `FREEZE.json` exists. Do not rerun training into the committed result files or archived E1/E1a directories. The owner authorized committing and pushing this completed record.
