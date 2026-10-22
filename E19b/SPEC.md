# E19b — bounded cross-encoding body-dependent extraction

## Status and scope

Prospective **local freeze**, not external registration. Quantitative criteria are fixed before main outcomes. This is a new 16-world experiment, not a reanalysis, extension, or selective subset of E19. E19/SPEC.md and E19/report.md are historical context: E19 passed its four-test conjunction, but had an owner-authorized early preview. E19b does not inherit that exception. Preserve all archives unchanged. Cloud execution is cancelled. The llama unit was stopped with owner permission, not disabled; no other workload changes are authorized here.

The object is relations expressed within a body, not correspondence to external actuality. No human interpretation or semantic annotation enters scoring. Success would support bounded extraction/stability in this apparatus, not exact identity, language universality, semantic load, or a definition of meaning. Neither failure nor success establishes independence of U.

## Design and fixed budget

16 fresh independently generated worlds (IDs 0–15), each a sextuplet: prose/emoji × R/S/U = **96 separately initialized runs**, 60,000 steps each. A paired initialization seed per world is shared across all six; no weights transfer. Equal joint vocabulary, token lengths, parameter count, training settings, omission masks, underlying items and candidate-index meaning across encodings. World is the independent unit; no model/question pooling. No sample-size adaptation or checkpoint selection based on main results.

Retain the E19 finite reference class of all 16 binary-input binary-output functions: R is XOR, S its complement, and U is balanced within each of the four cells. Per world/body: 128 worked identities and 128 fresh withheld identities, 32 each per cell; fresh kinds; A/B premises, disjoint C marks; C omitted for withheld identities. All four input cells occur in training. Transfer is to new identities, **not unseen input cells**; learning a four-entry table suffices. No claim of abstract algebraic discovery or identifiability beyond this hypothesis class.

Prose follows E19's block rendering. Emoji uses a deterministic invertible symbol mapping **and reversible role-order change in actual token inputs**. It is not a display-only relabeling or resegmentation experiment. Both representations use the same joint whitespace-token vocabulary and lengths. The implementation's frozen mapping/inverse and input audit certify identical underlying relational records and aligned query/candidate identities despite different rendered inputs. Hold all six parameter counts/settings fixed. Freeze exact generator, mapping, seeds and run order before main launch.

Architecture/optimizer retain E19: 384 dimensions, 6 layers, 6 heads, context64, batch64, dropout .1, AdamW lr .0003, weight decay .1, warmup200, clip1. CUDA **BF16 autocast**, FP32 parameters/optimizer/scoring, TF32 disabled; identical settings both encodings. Existing repository `.venv` (from E19b: `../.venv`) software is fixed; no upgrades. Checkpoints every 2,000, final60,000 only primary. Numeric settings differ from E19's all-FP32 historical setup; do not conflate experiments.

## Measurement and interface

Main primary: context-assisted next-token forced choice between the two C marks, supplying only the item's recorded premises, **no supplied rule**, target, arm indicator, or worked conclusion. Direct queries with no premises are secondary descriptive measurements. Stated A/B retrieval uses kind prefixes (256 each); stated C retrieval uses worked-entity prefixes (128). Context/direct each have 128 items. Predictor interface has no targets; reference labels remain separate.

Agreed directly with implementation owner `thr_ry74a93h9k`:

`decide(world_rows, agreement_rows)` takes all final-checkpoint rows:
- 96 world rows: `{world: 0..15, encoding: "prose"|"emoji", condition: "R"|"S"|"U", rates: {"R": {context,direct,stated_A,stated_B,stated_C}, "S": {same families}}}`. Values are fractions. Context/direct reference accuracies complement exactly. Stated scores are independent of R/S reference.
- 32 agreement rows: `{world, condition: "R"|"S", agreement}`. Agreement is the fraction of **aligned individual context-item choices** identical across encodings, not agreement of aggregate accuracies.
- Per-run checkpoints: `{step,choices:[0|1]*896,logprobs:[[float,float]]*896,loss_ema}`. Shared family/item ordering and candidate indices preserve underlying mark meaning across encodings. Ties use one fixed candidate convention across all runs. Upstream audit verifies this and all 96 completions before invoking analysis.

Report every world rate, paired differences and intervals, per-world agreement/mismatch fractions, and item mismatch counts/IDs from aligned choices. Report checkpoint/cell/direct/U agreements descriptively, not as additional discoveries. Probability/margin records supplement forced choices. Statistical row validation cannot substitute for provenance and raw-choice alignment audit.

## ONE prespecified conjunction

Use equally weighted world means and one-sample Student t tests on 16 independent world values (paired contrasts within world), one-sided alpha **.01**; no query-level significance. Independent worlds and a workable t mean approximation are assumptions; bounded/skewed rates and small n limit robustness. Two-sided **98%** t intervals use t(.99,15). Zero-variance samples use limiting tests: strict superiority only when mean exceeds null; exact null does not pass.

All components must pass:

1. In **each encoding**, R/R context > .5, S/S context > .5, R/R minus U/R > 0, S/S minus U/S > 0: **eight** one-sided tests total, each p < .01.
2. Stated A, B and C world-mean accuracy **>= .90 in every encoding and arm**: 18 capability gates, not significance tests.
3. For each structured arm R and S, paired **emoji minus prose** own-reference context accuracy is equivalent within **±.10**. Two one-sided tests (TOST), each alpha .01; corresponding **98% CI strictly inside (-.10,.10)**. Both arms must pass. Non-significance of a difference is not equivalence.
4. For each structured arm R and S, aligned per-item context agreement has world mean **> .75**, one-sided world-level t test p < .01. Both must pass. Matching aggregate accuracy is not enough.

This is an intersection-union requirement for **one** inferential claim. No selection among components, no partial discoveries; no multiplicity correction is needed for this sole all-components claim. Components/failed conjunctions are fully reported descriptively. U/R + U/S = 1 by binary construction, not evidence of independence. An all-pass result is bounded approximate stability within two deliberately related renderings, not exact semantic identity, universality, or load. A gate/audit failure limits interpretation; incomplete execution has no scientific verdict.

## Prospective power assumptions, not outcomes

`power.py` simulates the **entire conjunction**, including all18 gates, both TOSTs and both agreement tests, not just conditional superiority. Fixed 16 worlds, 20,000 replicates/scenario, seed2026101902. Eight declared plausible/stress scenarios vary structured accuracies .50/.65/.80/.85/.90, world SD .07–.18, encoding SD .03–.10, encoding bias 0 or -.09, error overlap 0/.5/.8, capability .905 or .98. These are hypothetical choices, not fitted main effects or guarantees.

R/S world difficulties share correlation .5 before clipping. Emoji accuracy propensity is prose propensity plus bias and independent normal variation, clipped [0,1]. Paired binary correctness is sampled with P(both correct)=pq+overlap(min(p,q)-pq), so agreement is generated consistently with accuracy rather than independently invented. 128 items/world. U has mean .5, world SD .05, encoding SD .04 and exactly complementary reference scores. Capability uses shared world SD .015 and independent cell SD .01, binomial 256/256/128 items, independent of context difficulty. Conditional item independence is a simulation assumption, **not** the inferential unit. Clipping changes nominal means/SDs. Monte Carlo uncertainty and component probabilities accompany full-conjunction power. Low power is a limitation, never grounds for outcome-dependent redesign or additional worlds.

### CPU simulation evidence (not neural outcomes)

20,000 replicates per scenario in the unchanged existing `.venv` produced full-conjunction probabilities: modest/shared .86930; moderate/shared 1.00000; strong/shared 1.00000; moderate/independent errors .00000; encoding bias .00495; heterogeneous .26520; borderline capability .12295; chance negative control .00005. The reproducible JSON includes Monte Carlo SE and Wilson95 intervals (zero/one estimates are not certainty). These results sharply depend on error overlap: good accuracies alone need not meet item agreement. Eight scenarios are illustrative, not an exhaustive robustness study or calibrated prediction of the learner. Fixed16 worlds remains the plan regardless.

Eleven focused synthetic CPU tests passed, covering strict TOST boundaries, exact-null superiority, inclusive capability gates, all-eight-test conjunction, same-accuracy/low-agreement rejection, incomplete/duplicate/invalid inputs, binary compatibility, t formula, input immutability, and reproducible power/choice bounds. This does not certify GPU calibration, archive integrity, actual item alignment, or all96 completion; those remain upstream obligations.

## Operational calibration gates — not scientific outcomes

Current owner approval: benchmark, then automatically launch only if satisfactory; otherwise stop without outcome-dependent redesign. This statistics work does not itself launch training or change workloads.

Before launch require:
1. CPU tests in existing `.venv`, deterministic/reference/input/label-isolation/resume tests, and archive integrity verification. Frozen RevB protocol/freeze/supplement bindings and earlier experiment archive bindings remain unchanged.
2. Separate calibration world **-1**, all six encoding×arm runs, **300 steps each**: finite losses/scores and **>=30% loss drop for every run** using the same predeclared loss summary throughout. No recovery inspection.
3. Projected total 96-run cost **<=120 hours on RTX4060Ti8GB**, including evaluation overhead, and peak memory fits with no competing compute. Record exact GPU identity, driver/CUDA/PyTorch/dependency versions, numeric flags, measured timing/memory and extrapolation method. Short-run extrapolation is not a completion guarantee.
4. Freeze source/config/plan/tests/mapping/provenance/power/calibration hashes before main execution. Fixed 96-run plan, deterministic run order, atomic completed outputs, exclusive lock and audited same-seed interruption recovery. No software/numeric changes after acceptance.

No recovery inspection during calibration or main **before the all96 completion/integrity audit**. Blinded operational progress only. Archive/audit failures or runtime-gate failures stop; no ad hoc adjustment from outcomes. Authorized controller owns any operational launch; no cloud, additional service actions, main training, push, or archive mutation by this statistics owner.
