# E19 — Body-dependent rule extraction without external reference

**Status: revision 1 approved for launch by the owner. Scientific inputs are fixed by the accompanying FREEZE.json before main training. This is a local prospective freeze, not an external registry submission.**

Prepared after the completed E1, E1a, E1a-long and E23_pilot archives. The attached THEORY.md (28 September 2026) supplies the theoretical scope; the owner's current clarification governs: derive a theory of semantic meaning excluding truth, with industry applications only as possible corollaries. This protocol does not modify those documents or archives.

## 1. Object and question

The object is relational content within a body of records, not correspondence between those records and an external actuality. The evaluator measures recovery of a body-relative continuation, not whether a claim about an external world holds. No arm is designated the privileged actual world.

**Operational question:** when otherwise matched bodies exemplify opposing compositional rules, does a learner recover different withheld continuations following the respective body's rule?

A positive result would be a controlled instance of body-dependent rule extraction. It would not identify all semantic content, establish a semantic quantity, or establish universal extraction. Finite examples constrain rules only relative to a hypothesis class; the experiment explicitly records that class instead of hiding it inside a solver.

## 2. Why not repeat E2/E3?

E23_pilot recovered stated relations almost perfectly. Direct Neptune recovery remained near chance and externally scaffolded recovery reached 100% in both arms because the scaffold supplied inheritance. E19 must not call such scaffolded lookup rule induction.

This proposal changes the primary measurement: **the premises for the new item are supplied together in the prompt; the body-dependent composition is not supplied.** Direct probes relying on trained storage remain secondary. This is not a replication of E23 or a post-hoc rescue of its endpoint; it is a prospectively specified different question.

The outcome remains meaningful to the theory, but narrower: the learner has both a trained body and a premise-containing span at evaluation. It is not an experiment in context-free latent closure alone.

## 3. Finite structures and hypothesis class

Each entity has two input relations, A and B, each taking one of two invented single-token marks. A third relation C has two separately invented output marks. The input marks and output marks are disjoint. Relation labels, mark labels, entity labels and kind labels are meaningless invented tokens, not words for inheritance, negation, blue, green, same or opposite. English structural glue is permitted, but no pretrained learner or tokenizer is used.

For documentation only, index each pair of marks by 0 and 1. These indices are not printed in the corpus. The reference class H consists of all 16 total functions from the four possible (A,B) pairs to an output mark.

The two structured arms:

| Input pair (documentation indices only) | Rule R | Rule S |
| --- | --- | --- |
| 00 | 0 | 1 |
| 01 | 1 | 0 |
| 10 | 1 | 0 |
| 11 | 0 | 1 |

Thus S reverses R on every input pair. Both require both input relations: neither one alone predicts the output under balanced inputs. Neither rule is described to the learner. The notation above belongs only to the protocol/reference evaluator.

All four input pairs appear equally often among worked examples. Within H, either structured body's examples select exactly one function. Outside H there remain infinitely many extensions that agree on the finite examples; make no unrestricted identifiability claim.

Generalization is to NEW ENTITY/KIND IDENTITIES, not to unseen input-pair cells. A learner can succeed by learning a four-entry relation table and applying it to new identities. That counts as the bounded operational transfer measured here, but not as evidence of discovering an abstract algebraic operator or generalizing beyond the demonstrated input domain. This limitation must accompany any positive result.

### Control U: unstructured association

Within EACH input-pair cell, half the worked conclusions use each output mark. There is no function in H fitting every U example. U is a consistent table of entity-specific records, but does not exemplify a deterministic A,B-to-C function. It is not called a second structured law or independent of all imaginable rules.

## 4. Corpus and units

Approved fixed plan: 16 independently generated world triplets x R/S/U = 48 separately initialized models. One initialization seed per triplet, shared across its three arms; no weights pass between arms. World triplets, not queries, are the independent units. Pairing reduces variance; conclusions cover this joint world/initialization distribution, not architecture universality.

Per body:
- 128 worked entities, 32 per input-pair cell, with their conclusions stated.
- 128 withheld entities, 32 per cell, with premises stated but C omitted.
- Every entity has its own fresh kind; no entity or kind appears in both worked and withheld sets.
- All three arms in a triplet use the same vocabulary, names, relations, premises, sentence positions, omission masks and query order. Only worked output assignments differ.
- World seeds independently permute labels and mappings. Each body balances output frequency and each input-output marginal, including U. Thus a one-input or global-frequency strategy has no expected advantage.
- Main raw outputs preserve individual item and world rates; never treat 128 questions from one trained model as 128 independent model experiments.

### Rendering

Use constant-length scene blocks, one per entity, with these structural templates (braces denote a single invented token):

```
{entity} belongs to {kind} .
{kind} has {relation_A} {mark_A} .
{kind} has {relation_B} {mark_B} .
{entity} has {relation_C} {output_mark} .
```

The last line is omitted for withheld entities. Each worked block is 20 whitespace tokens and each withheld premise block is 15, so a full block plus query fits comfortably within context 64. Shuffle whole blocks, not individual sentences. This co-presentation deliberately removes the scattered-premise retrieval obstacle. A successful result cannot be attributed solely to rule identity rather than this changed presentation when compared with E23.

All text must be rendered by a deterministic program. The reference tool in this directory checks the proposed structures, balances, hypothesis class and candidate queries using CPU only; it does not train a model or inspect outcomes.

## 5. Evaluation

### Primary: context-assisted rule following

For each withheld entity, supply its three recorded premise lines followed by:

```
{entity} has {relation_C}
```

Score the model's next-token log-probabilities over the two output marks. The same prompt and candidates are used in all three arms. No worked conclusions, arm indicator, rule name, source-code function or output target are in the prompt. The answer isn't copied from a premise: output marks are distinct from input marks.

The desired outputs for R and S are complementary for EVERY paired item. Score each arm relative to its own finite reference function. U has no designated body-wide rule; evaluate its predictions separately against both R and S target assignments. Their accuracies sum to one by construction; that identity is NOT an independent-boundary finding.

### Stated capability gates

1. Retrieve A values from kind-only prefixes, candidates the two A marks.
2. Retrieve B values from kind-only prefixes, candidates the two B marks.
3. Retrieve each worked entity's stated C mark from an entity-only prefix, candidates the two C marks.

Require >=90% world-mean recovery for EACH family in EACH arm before interpreting an all-arm primary success. Failures are reported per arm, not concealed by pooled averages.

### Secondary, descriptive only

- Direct withheld query with no premises added.
- Rates per input cell, per world and over fixed training checkpoints.
- Choice reversal between R and S on paired prompts. Reversal alone is insufficient: labels must reverse in the direction specified by each body.
- Probabilities and margins, not just forced choices.
- No oracle-guided chain is used to support the primary claim.

## 6. Training and controls

Start from the tested E23 decoder architecture/optimizer: 384 dimensions, 6 layers, 6 heads, context 64, batch 64, dropout .1, AdamW lr .0003, weight decay .1, warmup 200, clip 1, fp32, from scratch. Vocabulary is fixed within this pilot; parameter count is recorded.

Fixed budget: 60,000 steps per run, evaluation every 2,000. Final checkpoint ONLY is primary. No checkpoint selection or early stopping based on main recovery. No parameter search on these worlds. Proposed 48-run duration is not an overnight promise: scaling E23's 25.95 hours for 32 runs suggests roughly 39 GPU-hours, but the new vocabulary/probe mix requires a separate calibration throughput measurement before launch.

Interleave arms across triplets with a predetermined balanced order. Exclusive process lock, atomic per-run outputs, deterministic same-seed restart after interruption, hidden scientific outcomes until all runs and audits complete. Retain archived experiments unchanged.

## 7. Prospective decisions

The owner approved these criteria before main GPU execution. Alpha .01, equally weighted world triplets. Analyze one final rate per arm per world. Record model means, all world rates and confidence intervals. Use world-level one-sample t tests (paired differences where applicable), explicitly stating independence/mean-approximation assumptions; add a prospectively specified sensitivity analysis if wanted before freeze, never in response to significance.

The conjunction required for the central E19 outcome:
1. R-arm recovery relative to R > .5.
2. S-arm recovery relative to S > .5.
3. R-arm minus U-arm recovery relative to R > 0, paired within triplet.
4. S-arm minus U-arm recovery relative to S > 0, paired within triplet.
5. All stated capability gates pass.

All four tests must pass at .01. This is an intersection-union requirement for ONE claim, not choosing whichever arm succeeds. Partial patterns (for example only R above chance) are descriptive, not separately confirmed discoveries. There is no separate family of partial-discovery claims. Do not treat non-significance as equivalence or declare U 'at chance' without a separate equivalence design.

Perform fresh prospective power simulations before fixing world count and compute budget. The earlier E23 calculation concerned a different two-arm test and must not be inherited as power for this four-test conjunction. Evaluate dependence among arms, heterogeneity and the probability of passing the entire conjunction, not merely power of one contrast. If 16 worlds has limited sensitivity to modest effects, label the pilot accordingly or obtain approval for increased cost before freeze.

## 8. Outcome table

| Result | Permitted interpretation | Not established |
| --- | --- | --- |
| Gates and all four tests pass | Worked relational organization in the body controls recovery of withheld continuations, including reversal under an opposing rule; supports body-dependent extraction within this family | Rules arise without learner biases; relational structure exhausts meaning; general semantic law |
| Both structured arms above chance but controls not beaten | Recovery is present but its attribution to coherent worked relations is not established | Rule extraction caused by the structured examples |
| Only one structured arm shows recovery | Asymmetric extraction in this apparatus; investigate representation/optimization/label effects | The recovered rule is universal or privileged |
| Neither structured arm shows demonstrated recovery, gates pass | Rule extraction unestablished in this learner/presentation/budget | The bodies contain no structure; meaning is absent; a universal limit |
| Stated gate fails | Capability-limited or partially interpretable experiment; report which arm/family fails | Central primary comparison as a clean test of rule extraction |
| U shows unexpectedly structured responses | Investigate common priors, finite-sample effects and generator/measurement shortcuts; compare matched arms | Automatic falsification or absence of all structure in U |
| Audit or label-isolation failure | No scientific verdict; preserve evidence and repair in a new revision if already frozen | Any inference from compromised outcomes |

A small estimated effect with broad intervals remains uncertain. Report signal size and uncertainty rather than equating a threshold decision with emergence or absence of a mechanism.

## 9. Relation to the general theory

This experiment excludes external truth as a scoring object; it does not test or prove the axiom that truth is not a property of text. Internally specifying a structure and checking a continuation relative to it is not an assertion about actuality.

**Can support:** that the arrangement of relations, holding vocabulary and frequencies fixed, changes which unstated continuations a learner recovers; the body contributes operational constraints beyond isolated glyphs and one-symbol frequencies. Both source marks are needed, so matching a single premise cannot explain success.

**Cannot establish:** that meaning equals this recoverable relation; the completeness of the postulate; universal rules versus universal machinery capable of learning body-specific rules; uniqueness outside H; a reader-independent canonical skeleton; semantic load; the span/body direct-relations restriction; treatment of force, affect, modality or conflicts; language/script invariance; a Shannon-like coding theorem; or an efficient-learning product.

The distinction between universal extraction machinery and body-specific rules is not a strict either/or. Evidence that different bodies induce different functions does not exclude a universal inference procedure that extracts them.

A proof about the reference class and a measurement of the learner are separate deliverables. Rule-consistent reference closure does not become evidence of neural extraction merely because a solver computes it.

## 10. Before any launch

1. Owner approves the operational definition, new context-assisted primary, tests and expected cost.
2. Implement full training/analysis pipeline with target-free predictor interface. No labels in loss/evaluation prompt construction; labels held separately for analysis.
3. Verify deterministic generation; equal paired input/query bytes; marginal counts; H identifiability; omitted conclusions; fresh identities; query length; reference recovery; corrupted control rejection; separate-vocabulary tests; resume/audit safety; padded scoring and evaluation RNG invariance.
4. Record power simulations for the conjunction and throughput on a separate calibration world. Main-world outcomes remain uninspected.
5. Freeze all scientific inputs/code/tests/plan after acceptance and smoke. A local freeze is not an external preregistration; if an external registration is desired, it is an additional owner-controlled action.
6. Only then launch, with blinded progress and automatic audit before analysis. No publication/push without explicit permission.

## 11. Pre-freeze implementation choices and evidence

- Approved 16 triplets/48 runs retained without sample-size adaptation. `power_assessment.json` records 20,000 hypothetical simulations per scenario, correlated R/S world rates and exactly complementary U reference scores. With structured-world SD .10, U SD .05 and R/S correlations 0 or .5, 10-point gains yield about 65–67% joint-test power, 15-point gains about 99%, conditional on passing all gates. A 5-point effect has poor sensitivity. These are scenario assumptions, not inferred effect sizes or guarantees. Full tables include other heterogeneity levels.
- No extra sensitivity test or partial-discovery inference was added. Two-sided 98% t intervals accompany the one-sided .01 tests. Degenerate zero-variance world samples use the limiting statistic convention; the small-world assumptions remain explicit.
- `reference.py` now checks matched input counterfactuals in every input cell: changing either input in a withheld scene changes exactly one premise line and one context query, preserves the worked examples' selected function, and reverses the reference continuation in both laws. These are reference checks, not neural outcomes.
- All three arms share identical query bytes and a 4,206-token vocabulary (union including calibration labels), keeping parameter counts equal. Model weights start fresh for each arm. Training uses randomly sampled 64-token windows of the rendered scene-block stream, as in the prior optimizer setup; blocks are not padded/reweighted during training.
- Every 2,000 steps records target-free candidate log-probabilities in memory; only a completed run's outcomes are persisted atomically. Blinded `results/progress.json` is overwritten at those checkpoints with run ID, step and elapsed time only. No outcomes or loss are printed as progress.
- Separate-world -1 smoke covers R/S/U, 300 steps each, with evaluation at 100/200/300; all losses fell >=30% and all scores were finite. No recovery rates were examined. Timing separates evaluation overhead from training before extrapolating: approximately .04885 seconds/training step, around 39.1 hours for 48 runs. This is a short-run estimate and changes with contention. See `runtime_assessment.json` for exact timing.
- Six reference tests and eight pipeline tests passed, including synthetic-only end-to-end analysis, rejection of malformed/incomplete outputs, resume/locks, no target labels in predictor queries, and invariance of training to evaluation frequency in a tiny CPU model. `acceptance.json` binds the tested source hashes before freezing.
- Earlier E1/E1a/E1a-long/E23 frozen inputs must still verify unchanged at launch. GPU release is limited to the owner's authorized Einstein/BOINC and idle llama service; no unrelated workload may be stopped.
