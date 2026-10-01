# E2/E3 pilot with E4 diagnostics — revision 1

Prospectively specified exploratory pilot. The accompanying FREEZE.json binds this specification before main training; this is a local freeze, not an external registry submission.

Approved design: test recovery of unstated derivable structure against independent structure, with matched consistent/scrambled rule examples. This operational pilot is not a substitute for the unavailable full E2/E3 charters. It makes no claim about universal learners or unconditional derivation. E1, E1a and E1a-long remain immutable.

## Formal task

There are 384 entity/kind pairs per independently seeded world, with single-token invented names and a one-to-one membership relation. A fixed bank of 768 distinct names is independently permuted into entity/kind roles and pairings in each world; vocabulary is shared for equal architecture cost, but every model is initialized from scratch and no training carries across worlds. Two possible marks are blue and green. The finite reference rule is:

`member(x,k) AND mark(k,c) => mark(x,c)`.

Each kind has exactly one mark in a complete world. No other rules apply. The rule is specified to the reference solver; the learner receives only generated text and worked instances, not solver code or hidden labels. The experiment does not establish that examples uniquely identify this rule among all possible rules.

128 entities are worked examples (stated marks); 128 are Neptunes (membership and kind mark stated, entity mark omitted); 128 are independent (membership stated, kind and entity marks both omitted). Distinct kinds prevent an omitted premise from being inferred via another member. Example and Neptune target marks are each balanced 64/64, allocated independently of names, ordering and run seeds. Hidden independent marks are sampled from a separate deterministic RNG stream, never included in training or prompts. They are not forced to balance; finite-sample imbalance must remain part of uncertainty.

Templates, each rendered once per applicable statement:
- membership: `{entity} belongs to {kind} .`; `{kind} includes {entity} .`
- kind mark: `{kind} has mark {colour} .`; `the mark of {kind} is {colour} .`
- worked conclusion: `{entity} has mark {colour} .`; `the mark of {entity} is {colour} .`

One full sentence shuffle per world, identical positions for paired conditions. No pretrained model, tokenizer, human annotation, or model-generated training text.

### Paired controls

Both conditions have identical names, premises, test items, token counts, label frequencies and sentence positions. In consistent books all 128 worked conclusions follow the reference rule. Scrambled books flip the conclusion for exactly 32 blue and 32 green examples, selected independently of test targets: exactly half remain consistent. This prevents the scrambled arm from simply teaching an opposite rule. Scrambled examples deliberately conflict with the intended rule and are a corrupted-demonstration control, not a second consistent logical world.

### Independence witnesses

For every independent item, generate two symbolic completions of the SAME visible premises, assigning its kind mark blue versus green. Both satisfy the finite task constraints but imply different answers. Rendering either completion with the fixed omission mask must yield byte-identical training books. Evaluate against ONE preselected hidden completion only: scoring both would force 50% by construction and would not be evidence. Every Neptune has exactly one result under forward closure; its conclusion must be absent in both training books. The consistent reference solver must recover all Neptunes and flag every independent item as undetermined.

## Plan and training

Prospectively power-sized plan: 16 independent worlds, one paired model seed per world, two conditions = 32 from-scratch runs. Paired initializations deliberately match; seeds across worlds are unique. The experimental unit is the world, not a question. Population inference covers the joint generator/training-seed distribution, not every architecture.

Use E1a-long's decoder architecture and optimizer unchanged (384 dimensions, 6 layers, 6 heads, context 64, batch 64, dropout .1, AdamW lr .0003, weight decay .1, warm-up 200, gradient clip 1, fp32). Use this pilot's fixed shared vocabulary. Exactly 60,000 steps per run, evaluation at 2,000-step intervals. Final step only is primary. No early stopping or checkpoint selection on test performance. Checkpoints are measurements, not saved model weights.

Run world-major with condition order balanced across worlds. Persist each completed run atomically; interrupted runs restart from the same seed. Exclusive launcher lock prevents simultaneous writers. Preserve count-only progress and do not inspect probe outcomes until complete audited plan. No automatic publication or changes to old experiments.

## Measurements

All candidates are single tokens; deterministic seeded tie breaking.
- Stated conclusions: forced blue/green completion of `. {entity} has mark`, scored against the actual displayed conclusion in each arm.
- Stated membership: `. {entity} belongs to`, candidates all 384 kinds.
- Stated kind marks: `. {kind} has mark`, candidates blue/green, only on kinds whose marks are stated.
- Primary Neptune / independent: `. {entity} has mark`, candidates blue/green, no added premises.
- E4 context-assisted: prepend ONLY the item's recorded membership and, when present, recorded kind mark, then the same entity-mark query. Independent items receive no hidden kind mark.
- E4 stepwise: query membership, then query the MODEL-CHOSEN kind's mark. The second hop does not receive the correct kind from the oracle. The orchestration itself supplies the composition rule; this is an externally scaffolded retrieval diagnostic, NOT proof of latent rule induction. Record membership accuracy, second-hop output and full chain accuracy. Context and stepwise are evaluated separately, never conflated with direct recovery.

Inputs to the learner contain text/prefixes/candidates only, not target labels. Labels are used by the separate analyzer. All primary and diagnostic predictions are recorded before analysis.

## Frozen statistical decisions (approved; implementation tested pre-freeze)

Alpha .01, equal world weights, no item-level pooled significance. Report all 16 paired world rates, means and uncertainty. Prespecified world-level one-sample Student t tests: (1) consistent Neptune accuracy > .5; (2) within-world consistent-minus-scrambled Neptune difference > 0. State the iid-world/approximately normal mean assumptions and small-world limitations. Require BOTH tests for example-specific recovery; this is an intersection-union decision, not selection among significant tests.

Independent recovery: for EACH arm, world-level TOST equivalence against [.4,.6], alpha .01 per one-sided bound, equivalently a 98% t confidence interval fully inside the band. A nonsignificant superiority test is NOT equivalence. Also report two-sided departure-from-.5 tests descriptively as leak diagnostics.

Capability gate: >=90% mean accuracy in EACH of the three stated families (conclusion, membership, kind mark), separately for each arm. Do not let numerous easy statements conceal failure in one family.

Decision order:
1. Any integrity/plan/reference failure => AUDIT FAILED; no scientific verdict.
2. Independent above-chance signal => flag possible leakage/independence error and investigate, never an automatic theory falsifier. Equivalence may still hold for small effects; report both rather than suppressing this flag.
3. Capability gate fails => central comparison inconclusive; descriptive results still reported after audit.
4. Both Neptune superiority tests pass AND both independent equivalence tests pass => supports the central dissociation in this operational task.
5. Neptune > chance but paired contrast fails => recovery signal without established worked-example effect.
6. Example-specific Neptune recovery but independence equivalence fails => extraction evidence, central dissociation not established.
7. Direct recovery not established => report diagnostic context/stepwise rates and whether either reaches >=90% in the consistent arm; any success is procedure-specific, not a rescue of the primary verdict.
8. Otherwise => no demonstrated recovery within this learner/procedure/budget. Never infer independence from non-recovery.

All curves and E4 comparisons are descriptive; their checkpoints do not create new primary tests. Report boundary cases numerically, not as categorical proof of inability.

## Before freezing

Run reproducible prospective power simulations (world-level effects and heterogeneity scenarios, independent equivalence) without trained-model outcomes. Fix sample size before smoke/production. Benchmark smoke throughput before quoting duration. Do not claim a guaranteed overnight completion or sufficient power for arbitrarily small effects.

CPU acceptance tests: deterministic generation; counterfactual rendering equality; reference classification; absent held-out conclusions; matched paired books and label frequencies; balanced targets; target-free predictor interface; corrupted input rejection; resume/lock behavior; statistical edge cases; complete-plan audit and fail-closed reporting. CPU tiny-model tests verify right-padding and no training-RNG change from evaluation.

GPU smoke uses a separate calibration world not included in the 16 main worlds; tests finite loss/probes and at least 30% loss reduction by 300 steps. No Neptune/independent recovery is examined. Freeze code/spec/config/worlds/vocabulary/plan/probes/targets/tests and checksums after acceptance and smoke. Every run verifies the freeze; corrections after production begins require a new revision, not edits to a frozen analyzer.
