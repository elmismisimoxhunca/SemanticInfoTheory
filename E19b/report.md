# E19b final report

All 96 planned runs completed; whole-grid audit passed on 2026-10-11 at
18:57:30 UTC. Frozen analysis: `results/analysis.json`.

## Prespecified result

**The full conjunction was not established.** All eight structured-recovery
component tests and all 18 stated-retrieval capability gates met their thresholds,
but both cross-encoding equivalence tests and both agreement requirements failed.
Components are descriptive, not separate discoveries under the fixed conjunction.

Final60000 context accuracy, equally weighted over 16 independent worlds:

| Condition / reference | Prose | Emoji |
|---|---:|---:|
| R / R | 91.064% | 67.432% |
| S / S | 91.211% | 58.398% |
| U / R | 51.074% | 50.928% |

Stated A/B/C world-mean accuracies across all encoding/arm cells were
99.927–100%. Emoji-minus-prose own-reference differences were:

- R: -23.633 percentage points; 98% CI [-30.589, -16.677].
- S: -32.813 percentage points; 98% CI [-38.804, -26.821].

Neither interval lies inside the prespecified ±10-point equivalence margin.
Aligned context-item agreement was 64.355% for R (98% CI [58.593%, 70.118%])
and 57.129% for S ([53.149%, 61.109%]); neither met the >75% requirement.

## Interpretation

Equivalent decoded relational records did not produce equivalent extraction in
this learner and budget, despite excellent stated retrieval. This constrains the
proposed cross-encoding extraction invariance; it does not demonstrate absent
content or universal inability. Emoji changes both symbols and property-role
ordering. Shared training seeds do not align corresponding token embeddings.
Neither factor's causal contribution is isolated here. All four input cells were
worked; results concern fresh-identity transfer, not unseen-cell generalization.

## Early unblinding and interruptions

The owner explicitly authorized a read-only partial scientific inspection before
completion. It inspected 49 saved records, summarized the eight complete worlds,
and was logged at `../audit/E19b_read_only_inspection_20261010T040017Z.json`.
Read files were hash-identical afterward. Thus this experiment was **not fully
blinded through completion**. The original SPEC/README blinding provisions are
retained unchanged as prospective documents, not retrospectively rewritten.

Execution was resumed after interruptions, preserving completed records and
restarting unfinished runs from their fixed seeds. Resume console logs are in
`results/`. Frozen code, inputs, workloads and decision rules were not changed.
The local GPU-consuming llama service was stopped with owner authorization.

## Post-experiment diagnostic

`../audit/e19b_renaming_check.py` checked all 48 paired main bodies, queries and
targets for mechanical equivalence. A three-update CPU FP32 diagnostic using the
same architecture and vocabulary, batch 2, mapped input/output parameters and
paired dropout found exact initial renaming symmetry and subsequent mapped-logit
differences below 0.000002. It is not a CUDA BF16 or long-run replication and does
not isolate E19b's ordering effect. Results and unchanged-file hash check are in
`../audit/E19b_renaming_check_result.json`.
