# E19 — body-dependent rule extraction

**Status: complete — 48/48 runs, final audit passed.** The [report](report.md) and [world-level analysis](results/analysis.json) contain the fixed results. R recovered 89.844% and S 87.256% of context-assisted withheld continuations, versus approximately 50% in U; all four fixed tests and all stated capability gates passed. The prespecified reading is body-dependent rule extraction **within the declared finite family**.

Freeze digest: `51d8dc853593e0e3a3fbc30f0fea1cdafe89b81447937857c8045f9d5de79ff3`.
**Provenance:** The owner explicitly authorized an early correctness preview after 5/48 runs; see [`EARLY_UNBLINDING_EXCEPTION.md`](EARLY_UNBLINDING_EXCEPTION.md). Training inputs, settings and frozen tests were not changed, but the study was **not fully blinded through completion**. The local freeze is not an external preregistration.

## Design and limits

- 16 matched world triplets, R/S/U; 48 separately initialized models, 60,000 steps each.
- Context-assisted recovery is primary; direct recovery and curves are descriptive.
- Four final world-level superiority tests must all pass at .01, plus each stated-family >=90% capability gate in every arm.
- No external actuality is used for scoring. Success would support body-dependent extraction within a specified finite family, not a complete theory of meaning or a Shannon-like law.
- Transfer is to new entity/kind identities; every input cell was exemplified, so a learned four-entry table suffices. U reference scores are complementary by construction, not evidence of independence.
- `SPEC.md` records the complete design and outcome interpretation.

## Verified preparation

- Six reference and eight pipeline tests passed (14 total); `acceptance.json` binds source hashes.
- `reference_checks.json` checks all proposed worlds, including matched input counterfactuals.
- `power_assessment.json`: 20,000 simulations per scenario for the full four-test conjunction. At structured-world SD .10 and U SD .05, a 10-point effect has about 65–67% conditional joint-test power; a 15-point effect about 99%. Gates are assumed passed; unconditional success can be lower.
- Separate calibration world -1 smoke passed for R/S/U; no recovery rates examined.
- `runtime_assessment.json` estimated approximately 39.1 GPU-hours on the RTX 4060 Ti; the completed runs used 39.92 GPU-hours.
- E1, E1a, E1a-long and E23_pilot freeze verification passed unchanged before launch. The owner authorized committing and pushing the completed E19 record.

## Original data and verification

[`results/runs/`](results/runs/) contains all 48 original per-run records; [`results/smoke.json`](results/smoke.json) holds the separate calibration-world smoke output. [`books/`](books/), [`queries/`](queries/), [`oracle/`](oracle/), [`vocab.json`](vocab.json), [`plan.json`](plan.json) and [`FREEZE.json`](FREEZE.json) preserve the exact inputs and scoring references. [`results/analysis.json`](results/analysis.json) has all final world rates and curves. The count-only [`results/console.log`](results/console.log) records execution progress.

Run `../.venv/bin/python freeze.py verify` from this directory with the E1 Python dependencies installed. Do not rerun training into the committed records.

The detached child has its own OS session; BB terminal only tails the log. Lifetime lock prevents concurrent writers. Interrupted runs restart from the same seed, completed runs are verified and skipped. No model weights are saved. Windows sleep pauses WSL; keep the machine awake.

After 48 runs the runner audited and wrote `report.md` and `results/analysis.json`. Manual analysis: `../.venv/bin/python analyze.py`, which refuses incomplete/invalid plans.

For an interruption, inspect process state and logs first. Verify `../.venv/bin/python freeze.py verify`, then use `../.venv/bin/python launch.py` only if no runner is alive. Do not rewrite the freeze or modify frozen code in response to outcomes.

Einstein/BOINC and the idle local llama service were stopped under the owner's authorization, not disabled. Do not restart competing workloads during the run without checking resource contention. No unrelated active workload was stopped.
