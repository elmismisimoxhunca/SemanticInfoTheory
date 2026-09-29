# E1a — Where the rule lives: complete experimental record

**Status:** 90/90 transformer runs completed with no run errors. The owner authorized an **audit-only post-freeze exception** for a bug in the frozen ID-count check. This is **not** an unqualified preregistered audit pass. Read [`AUDIT_EXCEPTION.md`](AUDIT_EXCEPTION.md) and the preserved [`original failed-audit report`](report_e1a_original_audit_failed.md) before interpreting the [corrected report](report_e1a.md).

The direct narrator control was recovered in 15/15 runs. With 128 consistent examples, narrator recovery was 1/15 (scrambled: 1/15); held-out recovery was 76/240 (scrambled: 80/240). The prespecified reading, after the authorized completeness correction, is a **capacity limit at this scale**, not demonstrated narrator transfer.

## Complete original data and code

- [`E1a_IMPLEMENTATION_SPEC.md`](E1a_IMPLEMENTATION_SPEC.md) — exact experimental instructions (also at the repository root).
- [`books/`](books/) — all 18 original generated books.
- [`results/results_e1a.jsonl`](results/results_e1a.jsonl) — original 90 raw per-run records, including narrator and all held-out probe outputs.
- [`results/smoke_e1a.jsonl`](results/smoke_e1a.jsonl) — original two-run pre-freeze smoke output, excluded from the analysis.
- [`results/progress_e1a.log`](results/progress_e1a.log), [`results/analysis_status.log`](results/analysis_status.log) — count-only run log and original frozen analyzer status.
- [`results_e1a_all.jsonl`](results_e1a_all.jsonl) — merged original records, sorted by ID (no reruns).
- [`FREEZE_E1a.json`](FREEZE_E1a.json), [`audit_build_e1a.json`](audit_build_e1a.json), [`config.json`](config.json), [`plan.json`](plan.json), [`vocab.json`](vocab.json), [`probes.json`](probes.json) — frozen inputs and audit evidence.
- [`analyze_e1a.py`](analyze_e1a.py) — **unchanged** frozen analyzer; [`postfreeze_audit_erratum.py`](postfreeze_audit_erratum.py) — separate owner-authorized audit correction, preserving the same frozen statistical tests and reading rules.
- [`report_e1a.md`](report_e1a.md), [`AUDIT_EXCEPTION.md`](AUDIT_EXCEPTION.md), [`report_e1a_original_audit_failed.md`](report_e1a_original_audit_failed.md) — result, provenance, and original audit outcome.

From this directory, with the E1 Python dependencies installed, run `python freeze.py verify` to check the original frozen inputs. `python postfreeze_audit_erratum.py` verifies the immutable hashes and corrected audit before reproducing the labeled report; it does not train any models. Do not modify or rerun into the committed original results.
