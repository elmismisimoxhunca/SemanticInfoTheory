# E1a-long — Is E1a's null a training-budget limit?

Exploratory follow-up to E1a (revision 1, freeze `54ea554f…`). It reuses the E1 hard rules (E1 spec, section 2) and the E1a implementation unchanged unless stated here. The frozen E1 and E1a snapshots MUST NOT be modified.

## 1. Question

E1a found no held-out or narrator recovery after 500 training steps on the size-S books, although those books carry the colour rule completely (`k128`) or break it completely (`s128`). E1a-long changes **one variable, training length**, and asks:

1. Does recovery appear with long training (the grokking regime)?
2. If not, did the learner at least store the premises the derivation needs?

## 2. Inputs (reused, not regenerated)

- Books `k128_S`, `s128_S`, `c1a_S` and `vocab.json` are byte-identical copies of the E1a frozen files. `inputs.py` MUST verify each against `../E1a/FREEZE_E1a.json` and refuse on mismatch.
- The narrator probe and the 16 held-out probes per book are the E1a probes, unchanged.

## 3. Added probes (fact storage)

Derived mechanically from each book, prefix always begins with `.`:

| Family | Prefix | Candidates | Chance |
| --- | --- | --- | --- |
| `lane_colour` (16 held-out lanes × 3 houses) | `. in lane {j} house {h} is` | the 6 scene colours | 1/6 |
| `lane_resident` (16 × 3) | `. {name} lives in lane {j} house` | `1 2 3` | 1/3 |
| `speaker_colour` (16) | `. the {r} says : my house is` | the 6 scene colours | 1/6 |
| `ring_colour` (8) | `. in the ring house {k} is` | `red white` | 1/2 (descriptive) |
| `ring_resident` (8) | `. {n} lives in the ring house` | `1`–`8` | 1/8 |
| `narrator_colour` (1) | `. the narrator says : my house is` | `red white` | 1/2 (descriptive) |

Build checks: every probe token is in the vocabulary; every candidate is a single token; every target is the value stated in the book; every stated fact is unique in the book.

## 4. Training

Identical to E1a (same architecture, optimiser, learning rate, weight decay 0.1, dropout, batch, context, warm-up, fp32), except that **steps = 60,000 exactly** for every run (E1a: 500 on size S). Every 2,000 steps (30 checkpoints), all probes are scored in memory with the model in eval mode, then training resumes. No checkpoints or per-step logs are written to disk; each run appends one JSON line containing the per-checkpoint probe outcomes.

## 5. Plan

`k128`, `s128`, `c1a` × size S × reps 0, 1, 2 = **9 runs**. Seeds: `derive_seed("run", "E1a_long", condition, "S", rep)`. Order: rep-major (`k128, s128, c1a` for rep 0, then rep 1, then rep 2), so that an early stop leaves balanced conditions.

## 6. Analysis (`analyze.py`; α = 0.01; final checkpoint unless marked descriptive)

**Audit first**, as in E1a, with the completeness check written as `Counter(ids) == Counter(planned ids)`. If any item fails: "AUDIT FAILED — do not interpret".

1. **Probe validity:** `c1a` narrator hits over 3 runs; exact binomial against 1/8.
2. **Primary:** pooled held-out hits (3 runs × 16) in `k128` against `s128`; one-sided Fisher exact test. Also `k128` held-out against 1/3; exact binomial.
3. **Storage:** in `k128`, pooled `lane_colour` hits against 1/6 and pooled `lane_resident` hits against 1/3 (exact binomial). "Stored" means both significant.
4. **Descriptive:** narrator hits per condition; every family's recovery per condition at every checkpoint; the first checkpoint at which `k128` held-out recovery reaches 40/48; loss trace summary.

**Reading.**

| `c1a` | Held-out `k128` > `s128` and > chance | Storage (`k128`) | Reading | Consequence |
| --- | --- | --- | --- | --- |
| Not significant | Any | Any | Probe insensitive. Inconclusive. | Review before E3 |
| Significant | Yes | Any | The rule is recovered with long training: E1a's null was a training-budget limit | E3 in the grokking regime is viable; size it by the checkpoint curve |
| Significant | No | Stored | Premises stored but not chained at 60k steps | E3 needs E4's stepwise probe as central and a further lever (weight decay, depth, scale) |
| Significant | No | Not stored | The learner did not store the premises | E1a's null does not bear on derivation; fix storage before E3 |

The narrator is descriptive only: 3 runs per condition cannot reach α = 0.01 in a two-sample test.

## 7. Freeze, smoke, blinding

As in E1a. Smoke: `c1a` and `k128`, rep 0, capped at 300 steps with checkpoints every 100; pass if loss falls ≥ 30% and every probe is finite at every checkpoint; may report `c1a` only. `FREEZE_E1a_long.json` is written after the smoke test and verified by every run. Progress shows counts only.
