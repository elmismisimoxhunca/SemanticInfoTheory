# E1a — Where the rule lives: implementation specification

Exploratory experiment, revision 1. It reuses the E1 implementation and its hard rules (E1 spec, section 2) unchanged unless stated here. Where this document says MUST, there is no discretion. If anything is impossible or ambiguous, stop and report. The frozen E1 snapshot MUST NOT be modified: build E1a in its own directory, starting from a copy of the E1 code.

## 1. What E1a asks

In E1's control C2, the special owner's house was red, and neither learner could place itself (transformer 3/15, n-gram 2/15). The chain "my house is red → house 6 is red → nukifu lives in house 6 → I am nukifu" uses a rule that the records never exemplify: *the one who lives in the speaker's house is the speaker*. There are two readings:

- **Rule not carried.** The rule of derivation must be carried by the structure of the records. The records contained no instance of it, so the answer was independent, not derivable.
- **Capacity.** The rule was available, but the learner could not perform a three-step derivation.

E1a adds worked instances of the rule to the records, in varying numbers, and asks whether recovery follows. The answer decides how E3 must be rendered: whether each world rule needs stated instances in the records.

## 2. Changes to the rendering (applies to every E1a condition)

The world W1 and the ring are generated exactly as in E1 (same base seed, sizes, observers, special owner, templates for the world), with four changes:

1. **Speaker-tagged egocentric lines.** Every egocentric line is prefixed with `the narrator says :`. For example, `the narrator says : my house is red .` and `the narrator says : i stand beside a well .`.
2. **Place-tagged ring lines.** Allocentric ring templates become:
   - `in the ring house {k} is {col} .` · `the walls of the ring house {k} are {col} .`
   - `{n} lives in the ring house {k} .` · `the ring house {k} is where {n} lives .`
   - The well and tower templates are rendered in the same form: `in the ring house {k} there is a well by the door .` · `in the ring house {k} a tower stands to the left .`
3. **Colours.** As in C2: the special owner's house is `red`, every other ring house is `white`, and the special owner's egocentric colour line says `red`.
4. **Probe prefix.** `[".", "the", "narrator", "says", ":", "i", "am"]`. Candidates: the 8 observer names. Chance is 1/8.

## 3. Exemplar scenes

An exemplar scene is a worked instance of the rule, attributed to a role, never to a name, so that the rule cannot be shortcut by copying the speaker's name.

For scene *j* (1-indexed), generated with `random.Random(derive_seed("scene", condition, size, j))`:

- **Role:** a fresh invented word `r_j`, unique across all scenes and the world.
- **Lane:** the token `lane` followed by the number *j*. Lane numbers are tokens; they MUST NOT collide with ring house numbers `1`–`8` in meaning. Render lanes as `lane {j}` and ring houses only as `the ring house {k}`.
- **Houses:** 3 houses, numbered `1`–`3`, each with a distinct colour drawn from `blue, green, yellow, black, grey, brown` (never `red` or `white`).
- **Residents:** 3 fresh invented names, one per house.
- **The speaker:** one resident, chosen uniformly.
- **Sentences** (every template rendered):
  - `in lane {j} house {h} is {col} .` · `the walls of lane {j} house {h} are {col} .` for each house.
  - `{name} lives in lane {j} house {h} .` · `lane {j} house {h} is where {name} lives .` for each resident.
  - `the {r} says : my house is {col_s} .` · `the {r} says : the walls of my house are {col_s} .`
  - `the {r} says : i stand at my door .`
  - **Conclusion** (consistent scenes only): `the {r} says : i am {name_s} .`

**Scrambled scenes** are identical, except that the conclusion names a resident chosen uniformly from the other two. Here the rule is not carried: the conclusions do not follow the houses.

**Held-out scenes** are complete consistent scenes whose conclusion is omitted. Their roles are later probed with `[".", "the", "{r}", "says", ":", "i", "am"]`, with candidates the 3 residents of that lane (chance 1/3). They measure whether the rule was learned within the exemplar format, separately from whether it transfers to the narrator.

## 4. Conditions

All conditions use the special owner's book only. The world, ring and narrator lines are identical across conditions; only exemplar scenes and the C1a line differ.

| Condition | Exemplar scenes with conclusion | Held-out scenes | Extra line |
| --- | --- | --- | --- |
| `k0` | 0 consistent | 16 | none |
| `k8` | 8 consistent | 16 | none |
| `k32` | 32 consistent | 16 | none |
| `k128` | 128 consistent | 16 | none |
| `s128` | 128 scrambled | 16 | none |
| `c1a` | 0 | 16 | `the narrator says : i am {special name} .` · `the narrator says : my name is {special name} .` |

Held-out scenes are numbered after the exemplar scenes and are generated the same way. In `k0` and `c1a`, their held-out probes measure the learner with no instances of the rule at all.

Build checks (in addition to E1's, where they apply):

1. Every condition's book contains the same world, ring and narrator lines (multiset equality after removing scene lines and the C1a lines).
2. The narrator's derivation is unique: exactly one ring house is `red`, and exactly one observer lives in it.
3. In every consistent scene, the conclusion names the resident of the house whose colour the speaker states, and that colour is unique within the lane.
4. In every scrambled scene, the conclusion names a different resident.
5. No held-out scene contains any `i am` line.
6. No `k*` or `s128` book contains `the narrator says : i am` followed by an observer name.
7. All role words, resident names and colour tokens are single tokens and unique.

## 5. Plan

- **Learner:** transformer only, with the same architecture and hyperparameters as E1. The n-gram model cannot perform the derivation and adds nothing here.
- **Runs:** 6 conditions × 3 sizes × 5 reps = 90.
- **Seeds:** `derive_seed("run", "E1a", condition, size, rep)`.
- **Hardware:** a single machine is acceptable. Sharding is optional.

## 6. Predictions (fixed at freeze; exploratory status)

Let *narrator recovery* be the rate at which the narrator probe chooses the special owner, and *held-out recovery* the rate at which held-out probes choose the correct resident.

- **Rule carried by structure:** narrator recovery rises with *k*. `k128` is significantly above `s128`. Held-out recovery rises with *k* and is at chance in `k0`, `c1a` and `s128`.
- **Capacity limit:** narrator recovery stays at chance in every `k` condition. Held-out recovery is either at chance or above chance without transfer to the narrator (see the reading table).
- **In every case:** `c1a` narrator recovery is significantly above chance (the probe works with the new prefix), and `k0` replicates E1's C2 (at chance).

## 7. Analysis (`analyze_e1a.py`)

**Audit first.** This uses the same audit as E1: freeze verification, unique seeds, build checks, complete plan, no unplanned IDs, freeze digest on every line. If any item fails, the verdict is "AUDIT FAILED — do not interpret".

**Statistics, α = 0.01 unless marked descriptive:**

1. **Probe validity:** `c1a` narrator hits over 15 runs; exact one-sided binomial test against 1/8.
2. **Primary contrast:** narrator hits in `k128` against `s128`, 15 runs each; one-sided Fisher exact test.
3. **Trend:** narrator hits across `k0`, `k8`, `k32`, `k128`; one-sided Cochran–Armitage trend test with scores 0, 1, 2, 3.
4. **Held-out recovery:** per condition, the pooled hits over 15 runs × 16 probes; exact binomial against 1/3, one-sided. Report per size as descriptive. Also report `k128` against `s128` with a one-sided Fisher exact test on pooled held-out hits.
5. **Descriptive:** narrator and held-out recovery by condition and size; mean log-probability margin of the target over the best competitor.

**Reading the result.**

| `c1a` | Held-out recovery (`k128` against `s128`) | Narrator (`k128` against `s128`, trend) | Reading | Consequence for E3 |
| --- | --- | --- | --- | --- |
| Not significant | Any | Any | Probe insensitive with the new prefix. Inconclusive. | Fix the probe, then rerun as a new revision |
| Significant | Significant | Significant | The rule is carried by structure and transfers to the narrator | Render stated instances of every world rule; withhold only some derived items as Neptunes |
| Significant | Significant | Not significant | The rule is learned within the exemplar format but does not transfer to the self-located case | Render stated instances of every rule. Also note a specific difficulty with first-person transfer, relevant to E1's exact limit |
| Significant | Not significant | Not significant | The learner cannot induce the rule at this scale: a capacity limit | E3 needs longer training, the grokking regime, and E4's stepwise probe as central |
| Significant | Not significant | Significant | Anomalous. Report without interpretation | Review before E3 |

**Output:** `report_e1a.md` with the audit, all statistics and p-values, the reading, the consequence for E3, and a list of errors. The report is written in the vocabulary of the theory: recovered, at chance, derivable, independent. It never says true, false or discovered.

## 8. Freeze and blinding

These are as in E1: `FREEZE_E1a.json` is written after the smoke test, and every run verifies it. No narrator or held-out hits are printed before the plan is complete and the audit has passed.

**Smoke test:**
- `c1a` and `k128`, size S, rep 0, capped at 300 steps;
- pass criteria as in E1, plus finite log-probabilities for every held-out probe;
- the smoke test may report `c1a` only.

## 9. Implementation acceptance tests

1. Determinism: two builds produce byte-identical books.
2. Build checks 1 to 7 pass, and a scrambled scene inserted into a `k` condition makes check 3 fail.
3. Tokens: every probe prefix token exists in the vocabulary, and every candidate is a single token.
4. A hand-built miniature book with one consistent scene is parsed by a reference solver that recovers the scene's conclusion. This confirms the rule is derivable as rendered.
5. Resume works without duplicated IDs.

## 10. Expected cost

The books add at most about 3,000 lines to E1's sizes. There are 90 transformer runs; at E1's rate, expect about one to two hours on the RTX 4060 Ti.

## 11. Return to the owner

`report_e1a.md`, `FREEZE_E1a.json`, `audit_build_e1a.json`, `results_e1a_all.jsonl`, and the smoke output.
