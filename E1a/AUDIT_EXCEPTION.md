# E1a post-freeze audit-only exception

**Authorization:** The owner explicitly authorized recording an exception rather than rerunning: “record the exception as it would be wasteful to run again.” This is a deviation from E1a's inherited freeze rule. It is **not** represented as an unqualified preregistered audit pass.

**Scope:** The frozen `analyze_e1a.py` evaluates `Counter(result IDs) == Counter(expected)` where `expected` maps each planned ID to its plan record. `Counter(expected)` retains those records as values rather than counting each planned ID once. The corrected audit comparison is `Counter(result IDs) == Counter(expected.keys())`. No model, book, plan, probe, seed, result, statistical test, or reading rule is changed. The frozen analyzer remains untouched; `postfreeze_audit_erratum.py` performs only the corrected completeness check, requires every other frozen audit check to pass, and calls the unchanged frozen statistics routine.

**Provenance and integrity:** Freeze digest `54ea554f31c8431b698f9361711b7e806f9fe5931f7127e05e7fad6769963ce9`. SHA-256 of `FREEZE_E1a.json`: `42bee38a2b57b3ccfef7c285244ef1b8faabe535e486d03a6c7d253cc9bb177c`; frozen `analyze_e1a.py`: `2a8cd5036556d7f40178ee71c06e63b2152ccf2548f1f1f87d2d7635565295f5`; original `results/results_e1a.jsonl`: `cfd7778a43f3cdea2fc84a8ac3f05a7e33d576e5de1f22cb0ff13f85bf4d6584`; original `results/smoke_e1a.jsonl`: `02bbe2e260fd77430488ebf841c147f5299940fa728ab073da002d13a88c5c2d`. The original failed-audit report is preserved as `report_e1a_original_audit_failed.md`.

**Blindness:** Before authorization, only run counts, IDs, freeze digests, errors, and audit outcomes were inspected. No narrator or held-out recovery rates were inspected or reported. The corrected audit must pass before producing any recovery rates.

**Interpretation:** The resulting report must explicitly label this post-freeze exception. Readers who require literal adherence to the original freeze rule should treat the E1a verdict as non-preregistered and request a new revision and rerun.
