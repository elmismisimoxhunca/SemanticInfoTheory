# Lean, first stage: report

Written 21 December 2026 by the assistant, the agent that did the work, for the owner. The theory and every ruling are the owner's. The Lean definitions, the proofs and the wording of this report are the assistant's.

Clause numbers such as "1.5" refer to `../meaning_theory/RULINGS.md`. "The brief" is `SPEC.md` in this folder. "Rung one" is `../rung_one/SPEC.md`.

## 1. What was done

Every statement of section 7 of the brief is proved in Lean and checked by the machine: the required ones (A1 to A3, B1 to B4, C1 to C5, D1, E1 to E3, F1 to F5, H1 to H3) and the ones marked "attempt" (G1 to G5 and H4). D2 is not stated apart, as the brief allows, because the rule in D1 is a function of the body alone. The folder `MeaningTheory/Open/` holds no statement. The work used Lean 4, release `v4.37.1`, with Mathlib at its tag `v4.37.1` (commit `58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf`), as the only dependency. `lake build` succeeds and prints no warning; it was also run on a fresh clone of the branch, following `README.md`, and succeeded there. No file that the root imports contains any of the five forbidden words. `#print axioms` was run on every theorem of section 7, and each shows only `propext`, `Classical.choice` and `Quot.sound`, or nothing at all. The same check was then run over all 809 declarations of the project at once, helper lemmas and definitions included, and found none that rests on anything else. Nothing outside `lean/` was changed.

## 2. The table

One row per statement of section 7. In the last column, `none` stands for the output "does not depend on any axioms". The output exactly as printed follows the table. The whole output, with the companions and the checked examples, is kept in `Audit/print_axioms_output.txt`; `Audit/PrintAxioms.lean` produces it.

| Label | Statement | Clause | Lean name | File | Result | `#print axioms` |
|---|---|---|---|---|---|---|
| A1 (required) | One status and only one | 1.3 | `A1_one_status_and_only_one` | `MeaningTheory/Abstract/Status.lean` | proved | propext, Classical.choice, Quot.sound |
| A2 (required) | Without agreement the statuses collapse | 1.3, 1.9 | `A2_without_agreement_statuses_collapse` | `MeaningTheory/Abstract/Status.lean` | proved | none |
| A3 (required) | A stated item is derivable | 1.3, 5.1 | `A3_stated_item_is_derivable` | `MeaningTheory/Abstract/Status.lean` | proved | none |
| B1 (required) | While the records agree, what is settled stays settled | "Consequences awaiting proof", 1 | `B1_settled_stays_settled`<br>`B1_settled_keeps_status`<br>`B1_only_independent_can_change` | `MeaningTheory/Abstract/Change.lean` | proved | none<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound |
| B2 (required) | A narrower space settles more | 1.5 | `B2_narrower_space_settles_more`<br>`B2_settled_keeps_status` | `MeaningTheory/Abstract/Change.lean` | proved | none<br>propext, Classical.choice, Quot.sound |
| B3 (required) | A new record can settle an open item | 5.1 | `B3_new_record_settles_open_item` | `MeaningTheory/Abstract/Change.lean` | proved | none |
| B4 (required) | A status under an assumption lasts only while the records fit it | 1.5; "Consequences awaiting proof", 4 | `B4_status_under_assumption_lasts_only_while_records_fit` | `MeaningTheory/Abstract/Change.lean` | proved | none |
| C1 (required) | Largest agreeing sets exist | 1.9 | `C1_agreeing_subset_in_largest_agreeing`<br>`C1_largest_agreeing_exists` | `MeaningTheory/Abstract/Conflict.lean` | proved | propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound |
| C2 (required) | With agreement, clause 1.9 is clause 1.3 | 1.9, 1.3 | `C2_with_agreement_conflict_statuses_are_plain` | `MeaningTheory/Abstract/Conflict.lean` | proved | propext, Classical.choice, Quot.sound |
| C3 (required) | One status and only one, under conflict | 1.9 | `C3_one_status_and_only_one_under_conflict` | `MeaningTheory/Abstract/Conflict.lean` | proved | propext, Classical.choice, Quot.sound |
| C4 (required) | Reopened, never reversed | 1.9; "Consequences awaiting proof", 3 | `C4_reopened_never_reversed` | `MeaningTheory/Abstract/Conflict.lean` | proved | propext, Classical.choice, Quot.sound |
| C5 (required) | What the conflict does not touch keeps its status | 1.9 | `C5_untouched_by_conflict_stays_derivable` | `MeaningTheory/Abstract/Conflict.lean` | proved | none |
| D1 (required) | Nothing independent can be obtained with a guarantee | 5.1 | `D1_nothing_independent_with_a_guarantee` | `MeaningTheory/Abstract/Limit.lean` | proved | none |
| D2 (required) | The same for a rule that may see only the body | 5.1 | `D1_nothing_independent_with_a_guarantee` | `MeaningTheory/Abstract/Limit.lean` | proved as D1; not stated apart, as the brief allows | none |
| E1 (required) | Recoding preserves statuses | 4.2 | `E1_recoding_preserves_statuses` | `MeaningTheory/Abstract/Recoding.lean` | proved | propext, Classical.choice, Quot.sound |
| E2 (required) | Recoding preserves largest agreeing sets and the statuses under conflict | 4.2, 1.9 | `E2_recoding_preserves_conflict` | `MeaningTheory/Abstract/Recoding.lean` | proved | propext, Classical.choice, Quot.sound |
| E3 (required) | A symmetry preserves statuses | 4.2, 5.2 | `E3_symmetry_preserves_statuses` | `MeaningTheory/Abstract/Recoding.lean` | proved | propext, Classical.choice, Quot.sound |
| F1 (required) | L1 is a frame, and each record form holds as rung one 6.1 says | the brief, 5.2; rung one, 5.2 and 6.1 | `frame`<br>`F1_R1_belongs`<br>`F1_R2_occurs`<br>`F1_R3_notBelongs`<br>`F1_R3_notOccurs`<br>`F1_R4_everyOccurs`<br>`F1_R4_everyBelongs`<br>`F1_R4_noOccurs`<br>`F1_R4_noBelongs`<br>`F1_R5_same`<br>`F1_R5_notSame`<br>`F1_R6_atLeast`<br>`F1_R6_atMost`<br>`F1_R7_rule`<br>`F1_R7_never` | `MeaningTheory/L1/Semantics.lean` | proved | propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound |
| F2 (required) | Exchanging tokens is a recoding | 4.2 | `tokenRecoding`<br>`F2_exchange_of_tokens_maps_default_space`<br>`F2_statuses_unchanged_by_recoding` | `MeaningTheory/L1/Recoding.lean` | proved | propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound |
| F3 (required) | A symmetry in the sense of tokens is a symmetry in the sense of frames | 4.2, 5.2 | `F3_token_symmetry_is_frame_symmetry`<br>`F3_token_symmetry_is_frame_symmetry_under_assumption` | `MeaningTheory/L1/Symmetry.lean` | proved | propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound |
| F4 (required) | Whom "I" names | 5.2 | `F4_whom_I_names_same_status`<br>`F4_whom_I_names_not_derivable` | `MeaningTheory/L1/Symmetry.lean` | proved | propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound |
| F5 (required) | Counterparts | 4.2 | `F5_counterpart_not_fixed` | `MeaningTheory/L1/Symmetry.lean` | proved | propext, Quot.sound |
| G1 (attempt) | The core lemma | ruling 6, consequences | `G1_core_lemma` | `MeaningTheory/L1/Counting.lean` | proved | propext, Classical.choice, Quot.sound |
| G2 (attempt) | Copies change nothing plain | ruling 6, consequences | `G2_copies_change_nothing_plain` | `MeaningTheory/L1/Counting.lean` | proved | propext, Classical.choice, Quot.sound |
| G3 (attempt) | Plain records do not bound number from above | 6.3 | `G3_plain_records_do_not_bound_number_from_above` | `MeaningTheory/L1/Counting.lean` | proved | propext, Classical.choice, Quot.sound |
| G4 (attempt) | Merging | ruling 6, consequences | `G4_merging` | `MeaningTheory/L1/Counting.lean` | proved | propext, Classical.choice, Quot.sound |
| G5 (attempt) | Plain records do not tell two tokens apart unless a relation does | 6.2, 6.3 | `G5_plain_records_tell_tokens_apart_iff`<br>`G5_at_least_derivable_iff`<br>`G5_plain_records_do_not_settle_number_from_below` | `MeaningTheory/L1/Counting.lean` | proved | propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound |
| H1 (required) | The body `luna` | ruling 1, table; 6.3 | `H1_luna_barks_independent`<br>`H1_every_dog_barks_independent`<br>`H1_at_least_one_dog_derivable`<br>`H1_at_least_two_dogs_independent` | `MeaningTheory/Examples/Luna.lean` | proved | propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound |
| H2 (required) | The body `two_gods` | 5.2, 6.2 | `H2_gods_are_two`<br>`H2_I_is_g1_independent`<br>`H2_I_is_g2_independent`<br>`H2_exchange_is_token_symmetry`<br>`H2_exchange_is_symmetry` | `MeaningTheory/Examples/TwoGods.lean` | proved | propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound |
| H3 (required) | The body `ana_ben_stated` | 5.2 | `H3_I_is_Ana_derivable`<br>`H3_I_is_Ana_derivable_only` | `MeaningTheory/Examples/AnaBen.lean` | proved | propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound |
| H4 (attempt) | The body `genoveva` | 1.9 | `H4_genoveva_agrees`<br>`H4_genovevaFull_does_not_agree`<br>`H4_largest_agreeing_sets`<br>`H4_at_least_one_planet_derivable`<br>`H4_seen_in_1697_independent`<br>`H4_seen_in_1781_independent`<br>`H4_planets_are_one_independent` | `MeaningTheory/Examples/Genoveva.lean` | proved | propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound<br>propext, Classical.choice, Quot.sound |

The output of `#print axioms`, as printed, for the theorems of the table:

```
'MeaningTheory.Frame.A1_one_status_and_only_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.Frame.A2_without_agreement_statuses_collapse' does not depend on any axioms
'MeaningTheory.Frame.A3_stated_item_is_derivable' does not depend on any axioms
'MeaningTheory.Frame.B1_settled_stays_settled' does not depend on any axioms
'MeaningTheory.Frame.B1_settled_keeps_status' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.Frame.B1_only_independent_can_change' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.Frame.B2_narrower_space_settles_more' does not depend on any axioms
'MeaningTheory.Frame.B2_settled_keeps_status' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.Frame.B3_new_record_settles_open_item' does not depend on any axioms
'MeaningTheory.Frame.B4_status_under_assumption_lasts_only_while_records_fit' does not depend on any axioms
'MeaningTheory.Frame.C1_agreeing_subset_in_largest_agreeing' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.Frame.C1_largest_agreeing_exists' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.Frame.C2_with_agreement_conflict_statuses_are_plain' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.Frame.C3_one_status_and_only_one_under_conflict' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.Frame.C4_reopened_never_reversed' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.Frame.C5_untouched_by_conflict_stays_derivable' does not depend on any axioms
'MeaningTheory.Frame.D1_nothing_independent_with_a_guarantee' does not depend on any axioms
'MeaningTheory.Recoding.E1_recoding_preserves_statuses' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.Recoding.E2_recoding_preserves_conflict' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.Recoding.E3_symmetry_preserves_statuses' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.frame' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.F1_R1_belongs' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.F1_R2_occurs' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.F1_R3_notBelongs' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.F1_R3_notOccurs' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.F1_R4_everyOccurs' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.F1_R4_everyBelongs' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.F1_R4_noOccurs' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.F1_R4_noBelongs' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.F1_R5_same' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.F1_R5_notSame' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.F1_R6_atLeast' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.F1_R6_atMost' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.F1_R7_rule' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.F1_R7_never' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.tokenRecoding' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.F2_exchange_of_tokens_maps_default_space' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.F2_statuses_unchanged_by_recoding' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.F3_token_symmetry_is_frame_symmetry' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.F3_token_symmetry_is_frame_symmetry_under_assumption' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.F4_whom_I_names_same_status' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.F4_whom_I_names_not_derivable' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.F5_counterpart_not_fixed' depends on axioms: [propext, Quot.sound]
'MeaningTheory.L1.G1_core_lemma' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.G2_copies_change_nothing_plain' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.G3_plain_records_do_not_bound_number_from_above' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.G4_merging' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.G5_plain_records_tell_tokens_apart_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.G5_at_least_derivable_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.G5_plain_records_do_not_settle_number_from_below' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.Examples.H1_luna_barks_independent' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.Examples.H1_every_dog_barks_independent' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.Examples.H1_at_least_one_dog_derivable' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.Examples.H1_at_least_two_dogs_independent' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.Examples.H2_gods_are_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.Examples.H2_I_is_g1_independent' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.Examples.H2_I_is_g2_independent' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.Examples.H2_exchange_is_token_symmetry' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.Examples.H2_exchange_is_symmetry' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.Examples.H3_I_is_Ana_derivable' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.Examples.H3_I_is_Ana_derivable_only' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.Examples.H4_genoveva_agrees' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.Examples.H4_genovevaFull_does_not_agree' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.Examples.H4_largest_agreeing_sets' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.Examples.H4_at_least_one_planet_derivable' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.Examples.H4_seen_in_1697_independent' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.Examples.H4_seen_in_1781_independent' depends on axioms: [propext, Classical.choice, Quot.sound]
'MeaningTheory.L1.Examples.H4_planets_are_one_independent' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## 3. The final Lean statements

Everything in this section is copied from the source by a script, not retyped. Section 3.1 gives the definitions of the abstract layer, 3.2 those of L1, 3.3 the bodies of the decided cases, 3.4 the theorems of section 7, and 3.5 the companions and checked examples that sections 4 and 6 cite.

In the abstract files `F` is a frame, `S` and `S'` are spaces, `B`, `B'` and `A` are bodies, `M` is a structure, `r` a record and `i`, `j` items. In the L1 files `T` is the type of tokens.

### 3.1 Definitions of the abstract layer

```lean
structure Frame where
  /-- The structures: each is one complete way things could be (clause 1.1). -/
  Structure : Type u
  /-- The records. -/
  Record : Type v
  /-- The items: what receives a status (clause 1.3). -/
  Item : Type w
  /-- `recHolds r M`: the record `r` holds in the structure `M`. -/
  recHolds : Record → Structure → Prop
  /-- `itemHolds i M`: the item `i` holds in the structure `M`. -/
  itemHolds : Item → Structure → Prop

abbrev Body : Type v := Set F.Record

abbrev Space : Type u := Set F.Structure

def Fits (M : F.Structure) (B : F.Body) : Prop :=
  ∀ r ∈ B, F.recHolds r M

def Agrees (S : F.Space) (B : F.Body) : Prop :=
  ∃ M ∈ S, F.Fits M B

def Derivable (S : F.Space) (B : F.Body) (i : F.Item) : Prop :=
  ∀ M ∈ S, F.Fits M B → F.itemHolds i M

def Excluded (S : F.Space) (B : F.Body) (i : F.Item) : Prop :=
  ∀ M ∈ S, F.Fits M B → ¬ F.itemHolds i M

def Independent (S : F.Space) (B : F.Body) (i : F.Item) : Prop :=
  (∃ M ∈ S, F.Fits M B ∧ F.itemHolds i M) ∧ (∃ M ∈ S, F.Fits M B ∧ ¬ F.itemHolds i M)

def Settled (S : F.Space) (B : F.Body) (i : F.Item) : Prop :=
  F.Derivable S B i ∨ F.Excluded S B i

def Narrower (S' S : F.Space) : Prop :=
  S' ⊆ S

def States (r : F.Record) (i : F.Item) : Prop :=
  ∀ M, F.recHolds r M → F.itemHolds i M

def ExactlyOne (p q r : Prop) : Prop :=
  (p ∧ ¬ q ∧ ¬ r) ∨ (¬ p ∧ q ∧ ¬ r) ∨ (¬ p ∧ ¬ q ∧ r)

def LargestAgreeing (S : F.Space) (B A : F.Body) : Prop :=
  A ⊆ B ∧ F.Agrees S A ∧ ∀ A' : F.Body, A ⊆ A' → A' ⊆ B → F.Agrees S A' → A' = A

def DerivableUnderConflict (S : F.Space) (B : F.Body) (i : F.Item) : Prop :=
  ∀ A, F.LargestAgreeing S B A → F.Derivable S A i

def ExcludedUnderConflict (S : F.Space) (B : F.Body) (i : F.Item) : Prop :=
  ∀ A, F.LargestAgreeing S B A → F.Excluded S A i

def IndependentUnderConflict (S : F.Space) (B : F.Body) (i : F.Item) : Prop :=
  ¬ F.DerivableUnderConflict S B i ∧ ¬ F.ExcludedUnderConflict S B i

def commonRecords (S : F.Space) (B : F.Body) : F.Body :=
  {r | r ∈ B ∧ ∀ A, F.LargestAgreeing S B A → r ∈ A}

inductive Answer : Type
  /-- The rule says the item holds. -/
  | yes
  /-- The rule says the item fails. -/
  | no

structure Recoding (F : Frame.{u, v, w}) (G : Frame.{u', v', w'}) where
  /-- The counterpart of each record. -/
  recMap : F.Record ≃ G.Record
  /-- The counterpart of each item. -/
  itemMap : F.Item ≃ G.Item
  /-- The counterpart of each structure. -/
  strMap : F.Structure ≃ G.Structure
  /-- A record holds in a structure exactly when its counterpart holds in the
  counterpart structure. -/
  recHolds_iff : ∀ r M, G.recHolds (recMap r) (strMap M) ↔ F.recHolds r M
  /-- An item holds in a structure exactly when its counterpart holds in the
  counterpart structure. -/
  itemHolds_iff : ∀ i M, G.itemHolds (itemMap i) (strMap M) ↔ F.itemHolds i M

def Recoding.IsSymmetry {F : Frame.{u, v, w}} (ρ : Recoding F F) (S : F.Space)
    (B : F.Body) : Prop :=
  ρ.recMap '' B = B ∧ ρ.strMap '' S = S
```

`ExactlyOne`, `commonRecords` and `Answer` are not in the table of section 5.1 of the brief. Each is local: `ExactlyOne` to state A1 and C3, `commonRecords` to state C5, `Answer` to state D1.

### 3.2 Definitions of L1

```lean
inductive Term (T : Type) : Type
  /-- An element token. -/
  | tok : T → Term T
  /-- A variable, read as "for every member". Variables are numbered. -/
  | var : ℕ → Term T
  deriving DecidableEq

inductive Atom (T : Type) : Type
  /-- `belongs x k`: `x` belongs to `k`. -/
  | belongs : Term T → Term T → Atom T
  /-- `rel V args`: the relation word `V` holds of the terms `args`, in order. -/
  | rel : T → List (Term T) → Atom T
  /-- `same x y`: `x` is the same as `y`. -/
  | same : Term T → Term T → Atom T
  deriving DecidableEq

inductive Literal (T : Type) : Type
  /-- The atom itself. -/
  | atom : Atom T → Literal T
  /-- The denial of the atom. -/
  | denial : Atom T → Literal T
  deriving DecidableEq

inductive Record (T : Type) : Type
  /-- A clause: a finite list of literals. -/
  | clause : List (Literal T) → Record T
  /-- `atLeast n K`: there are at least `n` `K`. -/
  | atLeast : ℕ → T → Record T
  /-- `atMost n K`: there are at most `n` `K`. -/
  | atMost : ℕ → T → Record T
  deriving DecidableEq

def Literal.negate : Literal T → Literal T
  | .atom a => .denial a
  | .denial a => .atom a

def belongs (X K : T) : Record T :=
  .clause [.atom (.belongs (.tok X) (.tok K))]

def occurs (V : T) (ps : List T) : Record T :=
  .clause [.atom (.rel V (ps.map .tok))]

def notBelongs (X K : T) : Record T :=
  .clause [.denial (.belongs (.tok X) (.tok K))]

def notOccurs (V : T) (ps : List T) : Record T :=
  .clause [.denial (.rel V (ps.map .tok))]

def everyOccurs (K V : T) (os : List T) : Record T :=
  .clause [.denial (.belongs (.var 0) (.tok K)), .atom (.rel V (.var 0 :: os.map .tok))]

def everyBelongs (K J : T) : Record T :=
  .clause [.denial (.belongs (.var 0) (.tok K)), .atom (.belongs (.var 0) (.tok J))]

def noOccurs (K V : T) (os : List T) : Record T :=
  .clause [.denial (.belongs (.var 0) (.tok K)), .denial (.rel V (.var 0 :: os.map .tok))]

def noBelongs (K J : T) : Record T :=
  .clause [.denial (.belongs (.var 0) (.tok K)), .denial (.belongs (.var 0) (.tok J))]

def same (X Y : T) : Record T :=
  .clause [.atom (.same (.tok X) (.tok Y))]

def notSame (X Y : T) : Record T :=
  .clause [.denial (.same (.tok X) (.tok Y))]

def rule (conditions conclusions : List (Literal T)) : Record T :=
  .clause (conditions.map Literal.negate ++ conclusions)

def never (conditions : List (Literal T)) : Record T :=
  rule conditions []

def Record.map (f : T → T') : Record T → Record T'
  | .clause c => .clause (c.map (Literal.map f))
  | .atLeast n K => .atLeast n (f K)
  | .atMost n K => .atMost n (f K)

structure Structure (T : Type) where
  /-- The members. -/
  Member : Type
  /-- There is at least one member. -/
  nonempty : Nonempty Member
  /-- The member each token stands for. -/
  standsFor : T → Member
  /-- `belongs m k`: the member `m` belongs to the member `k`. -/
  belongs : Member → Member → Prop
  /-- `rel V l`: the list of members `l` stands in the relation word `V`. -/
  rel : T → List Member → Prop

def Structure.value (M : Structure T) (v : ℕ → M.Member) : Term T → M.Member
  | .tok t => M.standsFor t
  | .var n => v n

def Atom.HoldsIn (M : Structure T) (v : ℕ → M.Member) : Atom T → Prop
  | .belongs x k => M.belongs (M.value v x) (M.value v k)
  | .rel V args => M.rel V (args.map (M.value v))
  | .same x y => M.value v x = M.value v y

def Literal.HoldsIn (M : Structure T) (v : ℕ → M.Member) : Literal T → Prop
  | .atom a => a.HoldsIn M v
  | .denial a => ¬ a.HoldsIn M v

def Record.HoldsIn (M : Structure T) : Record T → Prop
  | .clause c => ∀ v : ℕ → M.Member, ∃ l ∈ c, l.HoldsIn M v
  | .atLeast n K => ∃ s : Finset M.Member, s.card = n ∧ ∀ m ∈ s, M.belongs m (M.standsFor K)
  | .atMost n K => ∀ s : Finset M.Member, (∀ m ∈ s, M.belongs m (M.standsFor K)) → s.card ≤ n

abbrev frame (T : Type) : Frame.{1, 0, 0} where
  Structure := Structure T
  Record := Record T
  Item := Record T
  recHolds r M := r.HoldsIn M
  itemHolds i M := i.HoldsIn M

def defaultSpace (T : Type) : (frame T).Space := Set.univ

def assumedSpace (A : Set (Record T)) : (frame T).Space :=
  {M | (frame T).Fits M A}

abbrev Structure.recode (e : T ≃ T') (M : Structure T) : Structure T' where
  Member := M.Member
  nonempty := M.nonempty
  standsFor t := M.standsFor (e.symm t)
  belongs := M.belongs
  rel V := M.rel (e.symm V)

def tokenRecoding (e : T ≃ T') : Recoding (frame T) (frame T') where
  recMap := Record.mapEquiv e
  itemMap := Record.mapEquiv e
  strMap := Structure.recodeEquiv e
  recHolds_iff r M := Record.holdsIn_map_recode e r M
  itemHolds_iff i M := Record.holdsIn_map_recode e i M

def IsTokenSymmetry (π : Equiv.Perm T) (B : Set (Record T)) : Prop :=
  Record.map π '' B = B

def Atom.IsPlain : Atom T → Prop
  | .belongs _ _ => True
  | .rel _ _ => True
  | .same _ _ => False

def Literal.IsPlain : Literal T → Prop
  | .atom a => a.IsPlain
  | .denial a => a.IsPlain

def Record.IsPlain : Record T → Prop
  | .clause c => ∀ l ∈ c, l.IsPlain
  | .atLeast _ _ => False
  | .atMost _ _ => False

def Structure.collapse (M : Structure T) (m₀ : M.Member) (ι : Type) :
    M.Member ⊕ ι → M.Member
  | .inl m => m
  | .inr _ => m₀

abbrev Structure.withCopies (M : Structure T) (m₀ : M.Member) (ι : Type) : Structure T where
  Member := M.Member ⊕ ι
  nonempty := ⟨.inl m₀⟩
  standsFor t := .inl (M.standsFor t)
  belongs x y := M.belongs (M.collapse m₀ ι x) (M.collapse m₀ ι y)
  rel V l := M.rel V (l.map (M.collapse m₀ ι))

abbrev Structure.withCopy (M : Structure T) (m₀ : M.Member) : Structure T :=
  M.withCopies m₀ Unit

structure Structure.NotToldApartBy (M : Structure T) (s : Setoid M.Member) : Prop where
  /-- Belonging does not tell equivalent members apart. -/
  belongs : ∀ x x' y y', s.r x x' → s.r y y' → (M.belongs x y ↔ M.belongs x' y')
  /-- No relation word tells equivalent members apart. -/
  rel : ∀ V l l', List.Forall₂ s.r l l' → (M.rel V l ↔ M.rel V l')

noncomputable abbrev Structure.merge (M : Structure T) (s : Setoid M.Member) :
    Structure T where
  Member := Quotient s
  nonempty := M.nonempty.map (Quotient.mk s)
  standsFor t := Quotient.mk s (M.standsFor t)
  belongs x y := M.belongs x.out y.out
  rel V l := M.rel V (l.map Quotient.out)

def Structure.pairSetoid (M : Structure T) (x y : M.Member) : Setoid M.Member where
  r a b := a = b ∨ (a = x ∧ b = y) ∨ (a = y ∧ b = x)
  iseqv := -- the proof that this is an equivalence is in the source

def Structure.NotToldApart (M : Structure T) (x y : M.Member) : Prop :=
  M.NotToldApartBy (M.pairSetoid x y)
```

### 3.3 The bodies of the decided cases

```lean
def luna : Set (Record String) :=
  {belongs "Rex" "dog", occurs "barks" ["Rex"],
   belongs "Fido" "dog", occurs "barks" ["Fido"],
   belongs "Toby" "dog", occurs "barks" ["Toby"],
   belongs "Luna" "dog"}

def twoGods : Set (Record String) :=
  {belongs "g1" "god", belongs "g2" "god", belongs "I" "god",
   occurs "on" ["g1", "m1"], notOccurs "on" ["g1", "m2"],
   occurs "on" ["g2", "m2"], notOccurs "on" ["g2", "m1"]}

def exchangeGods : Equiv.Perm String :=
  (Equiv.swap "g1" "g2").trans (Equiv.swap "m1" "m2")

def anaBenStated : Set (Record String) :=
  {occurs "livesin" ["Ana", "h1"], occurs "livesin" ["Ben", "h2"], same "I" "Ana"}

def p1IsPlanet : Record String := belongs "P1" "planet"

def p2IsPlanet : Record String := belongs "P2" "planet"

def seenIn1697 : Record String := occurs "firstseen" ["P1", "y1697"]

def seenIn1781 : Record String := occurs "firstseen" ["P2", "y1781"]

def anchor : Record String := same "P1" "P2"

def oneYearOnly : Record String :=
  rule [.atom (.rel "firstseen" [.var 0, .var 1]), .atom (.rel "firstseen" [.var 0, .var 2])]
    [.atom (.same (.var 1) (.var 2))]

def yearsAreTwo : Record String := notSame "y1697" "y1781"

def genoveva : Set (Record String) :=
  {p1IsPlanet, p2IsPlanet, seenIn1697, seenIn1781, anchor}

def genovevaFull : Set (Record String) :=
  {p1IsPlanet, p2IsPlanet, seenIn1697, seenIn1781, anchor, oneYearOnly, yearsAreTwo}

def withoutSeenIn1697 : Set (Record String) :=
  {p1IsPlanet, p2IsPlanet, seenIn1781, anchor, oneYearOnly, yearsAreTwo}

def withoutSeenIn1781 : Set (Record String) :=
  {p1IsPlanet, p2IsPlanet, seenIn1697, anchor, oneYearOnly, yearsAreTwo}

def withoutAnchor : Set (Record String) :=
  {p1IsPlanet, p2IsPlanet, seenIn1697, seenIn1781, oneYearOnly, yearsAreTwo}

def withoutOneYearOnly : Set (Record String) :=
  {p1IsPlanet, p2IsPlanet, seenIn1697, seenIn1781, anchor, yearsAreTwo}

def withoutYearsAreTwo : Set (Record String) :=
  {p1IsPlanet, p2IsPlanet, seenIn1697, seenIn1781, anchor, oneYearOnly}
```

### 3.4 The theorems of section 7

**A1. One status and only one.** `MeaningTheory/Abstract/Status.lean`

```lean
theorem A1_one_status_and_only_one (h : F.Agrees S B) (i : F.Item) :
    ExactlyOne (F.Derivable S B i) (F.Excluded S B i) (F.Independent S B i)
```

**A2. Without agreement the statuses collapse.** `MeaningTheory/Abstract/Status.lean`

```lean
theorem A2_without_agreement_statuses_collapse (h : ¬ F.Agrees S B) (i : F.Item) :
    F.Derivable S B i ∧ F.Excluded S B i
```

**A3. A stated item is derivable.** `MeaningTheory/Abstract/Status.lean`

```lean
theorem A3_stated_item_is_derivable (hr : r ∈ B) (hst : F.States r i) :
    F.Derivable S B i
```

**B1. While the records agree, what is settled stays settled.** `MeaningTheory/Abstract/Change.lean`

```lean
theorem B1_settled_stays_settled (hBB' : B ⊆ B') (i : F.Item) :
    (F.Derivable S B i → F.Derivable S B' i) ∧
      (F.Excluded S B i → F.Excluded S B' i)

theorem B1_settled_keeps_status (hBB' : B ⊆ B') (hag : F.Agrees S B') (i : F.Item)
    (hs : F.Settled S B i) :
    (F.Derivable S B i ↔ F.Derivable S B' i) ∧
      (F.Excluded S B i ↔ F.Excluded S B' i) ∧
      (F.Independent S B i ↔ F.Independent S B' i)

theorem B1_only_independent_can_change (hBB' : B ⊆ B') (hag : F.Agrees S B')
    (i : F.Item)
    (hchange : ¬ ((F.Derivable S B i ↔ F.Derivable S B' i) ∧
      (F.Excluded S B i ↔ F.Excluded S B' i) ∧
      (F.Independent S B i ↔ F.Independent S B' i))) :
    F.Independent S B i
```

**B2. A narrower space settles more.** `MeaningTheory/Abstract/Change.lean`

```lean
theorem B2_narrower_space_settles_more (hSS' : F.Narrower S' S) (i : F.Item) :
    (F.Derivable S B i → F.Derivable S' B i) ∧
      (F.Excluded S B i → F.Excluded S' B i)

theorem B2_settled_keeps_status (hSS' : F.Narrower S' S) (hag : F.Agrees S' B)
    (i : F.Item) (hs : F.Settled S B i) :
    (F.Derivable S B i ↔ F.Derivable S' B i) ∧
      (F.Excluded S B i ↔ F.Excluded S' B i) ∧
      (F.Independent S B i ↔ F.Independent S' B i)
```

**B3. A new record can settle an open item.** `MeaningTheory/Abstract/Change.lean`

```lean
theorem B3_new_record_settles_open_item (_hind : F.Independent S B i)
    (hst : F.States r i) : F.Derivable S (insert r B) i
```

**B4. A status under an assumption lasts only while the records fit it.** `MeaningTheory/Abstract/Change.lean`

```lean
theorem B4_status_under_assumption_lasts_only_while_records_fit :
    ∃ (F : Frame.{0, 0, 0}) (B : F.Body) (S S' : F.Space) (i : F.Item)
      (r : F.Record),
      F.Narrower S' S ∧ F.Derivable S' B i ∧ F.Agrees S' B ∧
        F.Agrees S (insert r B) ∧ ¬ F.Agrees S' (insert r B)
```

**C1. Largest agreeing sets exist.** `MeaningTheory/Abstract/Conflict.lean`

```lean
theorem C1_agreeing_subset_in_largest_agreeing (hB : B.Finite) (hAB : A ⊆ B)
    (hA : F.Agrees S A) : ∃ A', A ⊆ A' ∧ F.LargestAgreeing S B A'

theorem C1_largest_agreeing_exists (hB : B.Finite) (hS : S.Nonempty) :
    ∃ A, F.LargestAgreeing S B A
```

**C2. With agreement, clause 1.9 is clause 1.3.** `MeaningTheory/Abstract/Conflict.lean`

```lean
theorem C2_with_agreement_conflict_statuses_are_plain (h : F.Agrees S B) :
    (∀ A, F.LargestAgreeing S B A ↔ A = B) ∧
      ∀ i, (F.DerivableUnderConflict S B i ↔ F.Derivable S B i) ∧
        (F.ExcludedUnderConflict S B i ↔ F.Excluded S B i) ∧
        (F.IndependentUnderConflict S B i ↔ F.Independent S B i)
```

**C3. One status and only one, under conflict.** `MeaningTheory/Abstract/Conflict.lean`

```lean
theorem C3_one_status_and_only_one_under_conflict (hB : B.Finite) (hS : S.Nonempty)
    (i : F.Item) :
    ExactlyOne (F.DerivableUnderConflict S B i) (F.ExcludedUnderConflict S B i)
      (F.IndependentUnderConflict S B i)
```

**C4. Reopened, never reversed.** `MeaningTheory/Abstract/Conflict.lean`

```lean
theorem C4_reopened_never_reversed (hB' : B'.Finite) (hBB' : B ⊆ B')
    (hag : F.Agrees S B) (i : F.Item) :
    (F.Derivable S B i → ¬ F.ExcludedUnderConflict S B' i) ∧
      (F.Excluded S B i → ¬ F.DerivableUnderConflict S B' i)
```

**C5. What the conflict does not touch keeps its status.** `MeaningTheory/Abstract/Conflict.lean`

```lean
theorem C5_untouched_by_conflict_stays_derivable
    (h : F.Derivable S (F.commonRecords S B) i) : F.DerivableUnderConflict S B i
```

**D1. Nothing independent can be obtained with a guarantee.** `MeaningTheory/Abstract/Limit.lean`

```lean
theorem D1_nothing_independent_with_a_guarantee (h : F.Independent S B i)
    (rule : F.Body → Answer) :
    ∃ M ∈ S, F.Fits M B ∧
      ((rule B = Answer.yes ∧ ¬ F.itemHolds i M) ∨
        (rule B = Answer.no ∧ F.itemHolds i M))
```

D2 is this statement. The rule has the type `F.Body → Answer`: a function whose only argument is a body. Its answer can depend on nothing else.

**E1. Recoding preserves statuses.** `MeaningTheory/Abstract/Recoding.lean`

```lean
theorem E1_recoding_preserves_statuses {S : F.Space} {T : G.Space}
    (hST : ρ.strMap '' S = T) (B : F.Body) (i : F.Item) :
    (G.Derivable T (ρ.recMap '' B) (ρ.itemMap i) ↔ F.Derivable S B i) ∧
      (G.Excluded T (ρ.recMap '' B) (ρ.itemMap i) ↔ F.Excluded S B i) ∧
      (G.Independent T (ρ.recMap '' B) (ρ.itemMap i) ↔ F.Independent S B i)
```

**E2. Recoding preserves largest agreeing sets and the statuses under conflict.** `MeaningTheory/Abstract/Recoding.lean`

```lean
theorem E2_recoding_preserves_conflict {S : F.Space} {T : G.Space}
    (hST : ρ.strMap '' S = T) (B : F.Body) :
    (∀ A, G.LargestAgreeing T (ρ.recMap '' B) (ρ.recMap '' A) ↔
        F.LargestAgreeing S B A) ∧
      (∀ A', G.LargestAgreeing T (ρ.recMap '' B) A' ↔
        ∃ A, F.LargestAgreeing S B A ∧ ρ.recMap '' A = A') ∧
      ∀ i, (G.DerivableUnderConflict T (ρ.recMap '' B) (ρ.itemMap i) ↔
          F.DerivableUnderConflict S B i) ∧
        (G.ExcludedUnderConflict T (ρ.recMap '' B) (ρ.itemMap i) ↔
          F.ExcludedUnderConflict S B i) ∧
        (G.IndependentUnderConflict T (ρ.recMap '' B) (ρ.itemMap i) ↔
          F.IndependentUnderConflict S B i)
```

**E3. A symmetry preserves statuses.** `MeaningTheory/Abstract/Recoding.lean`

```lean
theorem E3_symmetry_preserves_statuses (ρ : Recoding F F) (hsym : ρ.IsSymmetry S B)
    (hij : ρ.itemMap i = j) :
    (F.Derivable S B i ↔ F.Derivable S B j) ∧
      (F.Excluded S B i ↔ F.Excluded S B j) ∧
      (F.Independent S B i ↔ F.Independent S B j)
```

**F1. L1 is a frame, and each record form holds as rung one 6.1 says.** `MeaningTheory/L1/Semantics.lean`

```lean
theorem F1_R1_belongs (M : Structure T) (X K : T) :
    (Record.belongs X K).HoldsIn M ↔ M.belongs (M.standsFor X) (M.standsFor K)

theorem F1_R2_occurs (M : Structure T) (V : T) (ps : List T) :
    (Record.occurs V ps).HoldsIn M ↔ M.rel V (ps.map M.standsFor)

theorem F1_R3_notBelongs (M : Structure T) (X K : T) :
    (Record.notBelongs X K).HoldsIn M ↔ ¬ M.belongs (M.standsFor X) (M.standsFor K)

theorem F1_R3_notOccurs (M : Structure T) (V : T) (ps : List T) :
    (Record.notOccurs V ps).HoldsIn M ↔ ¬ M.rel V (ps.map M.standsFor)

theorem F1_R4_everyOccurs (M : Structure T) (K V : T) (os : List T) :
    (Record.everyOccurs K V os).HoldsIn M ↔
      ∀ m, M.belongs m (M.standsFor K) → M.rel V (m :: os.map M.standsFor)

theorem F1_R4_everyBelongs (M : Structure T) (K J : T) :
    (Record.everyBelongs K J).HoldsIn M ↔
      ∀ m, M.belongs m (M.standsFor K) → M.belongs m (M.standsFor J)

theorem F1_R4_noOccurs (M : Structure T) (K V : T) (os : List T) :
    (Record.noOccurs K V os).HoldsIn M ↔
      ∀ m, M.belongs m (M.standsFor K) → ¬ M.rel V (m :: os.map M.standsFor)

theorem F1_R4_noBelongs (M : Structure T) (K J : T) :
    (Record.noBelongs K J).HoldsIn M ↔
      ∀ m, M.belongs m (M.standsFor K) → ¬ M.belongs m (M.standsFor J)

theorem F1_R5_same (M : Structure T) (X Y : T) :
    (Record.same X Y).HoldsIn M ↔ M.standsFor X = M.standsFor Y

theorem F1_R5_notSame (M : Structure T) (X Y : T) :
    (Record.notSame X Y).HoldsIn M ↔ M.standsFor X ≠ M.standsFor Y

theorem F1_R6_atLeast (M : Structure T) (n : ℕ) (K : T) :
    (Record.atLeast n K).HoldsIn M ↔
      ∃ s : Finset M.Member, s.card = n ∧ ∀ m ∈ s, M.belongs m (M.standsFor K)

theorem F1_R6_atMost (M : Structure T) (n : ℕ) (K : T) :
    (Record.atMost n K).HoldsIn M ↔
      ∀ s : Finset M.Member, (∀ m ∈ s, M.belongs m (M.standsFor K)) → s.card ≤ n

theorem F1_R7_rule (M : Structure T) (conditions conclusions : List (Literal T)) :
    (Record.rule conditions conclusions).HoldsIn M ↔
      ∀ v : ℕ → M.Member, (∀ a ∈ conditions, a.HoldsIn M v) →
        ∃ h ∈ conclusions, h.HoldsIn M v

theorem F1_R7_never (M : Structure T) (conditions : List (Literal T)) :
    (Record.never conditions).HoldsIn M ↔
      ∀ v : ℕ → M.Member, ¬ ∀ a ∈ conditions, a.HoldsIn M v
```

That L1 is a frame is the definition `frame`, copied in section 3.2.

**F2. Exchanging tokens is a recoding.** `MeaningTheory/L1/Recoding.lean`

```lean
theorem F2_exchange_of_tokens_maps_default_space (e : T ≃ T') :
    (tokenRecoding e).strMap '' defaultSpace T = defaultSpace T'

theorem F2_statuses_unchanged_by_recoding (e : T ≃ T') (B : Set (Record T))
    (i : Record T) :
    ((frame T').Derivable (defaultSpace T') (Record.map e '' B) (i.map e) ↔
        (frame T).Derivable (defaultSpace T) B i) ∧
      ((frame T').Excluded (defaultSpace T') (Record.map e '' B) (i.map e) ↔
        (frame T).Excluded (defaultSpace T) B i) ∧
      ((frame T').Independent (defaultSpace T') (Record.map e '' B) (i.map e) ↔
        (frame T).Independent (defaultSpace T) B i)
```

The recoding itself is the definition `tokenRecoding`, copied in section 3.2.

**F3. A symmetry in the sense of tokens is a symmetry in the sense of frames.** `MeaningTheory/L1/Symmetry.lean`

```lean
theorem F3_token_symmetry_is_frame_symmetry {π : Equiv.Perm T} {B : Set (Record T)}
    (hB : IsTokenSymmetry π B) :
    (tokenRecoding π).IsSymmetry (defaultSpace T) B

theorem F3_token_symmetry_is_frame_symmetry_under_assumption {π : Equiv.Perm T}
    {A B : Set (Record T)} (hB : IsTokenSymmetry π B) (hA : IsTokenSymmetry π A) :
    (tokenRecoding π).IsSymmetry (assumedSpace A) B
```

**F4. Whom "I" names.** `MeaningTheory/L1/Symmetry.lean`

```lean
theorem F4_whom_I_names_same_status {π : Equiv.Perm T} {S : (frame T).Space}
    {B : Set (Record T)} (hsym : (tokenRecoding π).IsSymmetry S B) {I a b : T}
    (hI : π I = I) (hab : π a = b) :
    ((frame T).Derivable S B (Record.same I a) ↔
        (frame T).Derivable S B (Record.same I b)) ∧
      ((frame T).Excluded S B (Record.same I a) ↔
        (frame T).Excluded S B (Record.same I b)) ∧
      ((frame T).Independent S B (Record.same I a) ↔
        (frame T).Independent S B (Record.same I b))

theorem F4_whom_I_names_not_derivable {π : Equiv.Perm T} {S : (frame T).Space}
    {B : Set (Record T)} (hsym : (tokenRecoding π).IsSymmetry S B) {I a b : T}
    (hI : π I = I) (hab : π a = b)
    (hne : ¬ (frame T).Derivable S B (Record.same a b)) :
    ¬ (frame T).Derivable S B (Record.same I a)
```

**F5. Counterparts.** `MeaningTheory/L1/Symmetry.lean`

```lean
theorem F5_counterpart_not_fixed (e : T ≃ T') (B : Set (Record T))
    {σ : Equiv.Perm T} (hσ : IsTokenSymmetry σ B) {a : T} (ha : σ a ≠ a) :
    ∃ e₁ e₂ : T ≃ T',
      Record.map e₁ '' B = Record.map e '' B ∧
        Record.map e₂ '' B = Record.map e '' B ∧ e₁ a ≠ e₂ a
```

**G1. The core lemma.** `MeaningTheory/L1/Counting.lean`

```lean
theorem G1_core_lemma (hsurj : Function.Surjective f)
    (htok : ∀ t, f (M.standsFor t) = N.standsFor t)
    (hbel : ∀ x y, M.belongs x y ↔ N.belongs (f x) (f y))
    (hrel : ∀ V l, M.rel V l ↔ N.rel V (l.map f))
    {r : Record T} (hr : r.IsPlain) : r.HoldsIn M ↔ r.HoldsIn N
```

**G2. Copies change nothing plain.** `MeaningTheory/L1/Counting.lean`

```lean
theorem G2_copies_change_nothing_plain (M : Structure T) (m₀ : M.Member)
    {r : Record T} (hr : r.IsPlain) :
    r.HoldsIn (M.withCopy m₀) ↔ r.HoldsIn M
```

**G3. Plain records do not bound number from above.** `MeaningTheory/L1/Counting.lean`

```lean
theorem G3_plain_records_do_not_bound_number_from_above {B : Set (Record T)}
    (hplain : ∀ r ∈ B, r.IsPlain) {K : T}
    (hsome : ∃ M : Structure T, (frame T).Fits M B ∧ ∃ m, M.belongs m (M.standsFor K))
    (n : ℕ) :
    ¬ (frame T).Derivable (defaultSpace T) B (Record.atMost n K)
```

**G4. Merging.** `MeaningTheory/L1/Counting.lean`

```lean
theorem G4_merging (M : Structure T) (s : Setoid M.Member) (hs : M.NotToldApartBy s)
    {r : Record T} (hr : r.IsPlain) : r.HoldsIn (M.merge s) ↔ r.HoldsIn M
```

**G5. Plain records do not tell two tokens apart unless a relation does.** `MeaningTheory/L1/Counting.lean`

```lean
theorem G5_plain_records_tell_tokens_apart_iff {B : Set (Record T)}
    (hplain : ∀ r ∈ B, r.IsPlain) (a b : T) :
    (frame T).Derivable (defaultSpace T) B (Record.notSame a b) ↔
      ∀ M : Structure T, (frame T).Fits M B →
        ¬ M.NotToldApart (M.standsFor a) (M.standsFor b)

theorem G5_at_least_derivable_iff {B : Set (Record T)} (hplain : ∀ r ∈ B, r.IsPlain)
    (K : T) (n : ℕ) :
    (frame T).Derivable (defaultSpace T) B (Record.atLeast n K) ↔
      ∀ (M : Structure T) (s : Setoid M.Member), (frame T).Fits M B → M.NotToldApartBy s →
        ∃ t : Finset M.Member, t.card = n ∧ (∀ m ∈ t, M.belongs m (M.standsFor K)) ∧
          ∀ x ∈ t, ∀ y ∈ t, s.r x y → x = y

theorem G5_plain_records_do_not_settle_number_from_below {B : Set (Record T)}
    (hplain : ∀ r ∈ B, r.IsPlain) {K : T} {n : ℕ}
    (hsome : ∃ (M : Structure T) (s : Setoid M.Member), (frame T).Fits M B ∧
      M.NotToldApartBy s ∧
      ¬ ∃ t : Finset M.Member, t.card = n ∧ (∀ m ∈ t, M.belongs m (M.standsFor K)) ∧
        ∀ x ∈ t, ∀ y ∈ t, s.r x y → x = y) :
    ¬ (frame T).Derivable (defaultSpace T) B (Record.atLeast n K)
```

**H1. The body `luna`.** `MeaningTheory/Examples/Luna.lean`

```lean
theorem H1_luna_barks_independent :
    (frame String).Independent (defaultSpace String) luna (occurs "barks" ["Luna"])

theorem H1_every_dog_barks_independent :
    (frame String).Independent (defaultSpace String) luna (everyOccurs "dog" "barks" [])

theorem H1_at_least_one_dog_derivable :
    (frame String).Derivable (defaultSpace String) luna (atLeast 1 "dog")

theorem H1_at_least_two_dogs_independent :
    (frame String).Independent (defaultSpace String) luna (atLeast 2 "dog")
```

**H2. The body `two_gods`.** `MeaningTheory/Examples/TwoGods.lean`

```lean
theorem H2_gods_are_two :
    (frame String).Excluded (defaultSpace String) twoGods (same "g1" "g2")

theorem H2_I_is_g1_independent :
    (frame String).Independent (defaultSpace String) twoGods (same "I" "g1")

theorem H2_I_is_g2_independent :
    (frame String).Independent (defaultSpace String) twoGods (same "I" "g2")

theorem H2_exchange_is_token_symmetry : IsTokenSymmetry exchangeGods twoGods

theorem H2_exchange_is_symmetry :
    (tokenRecoding exchangeGods).IsSymmetry (defaultSpace String) twoGods
```

**H3. The body `ana_ben_stated`.** `MeaningTheory/Examples/AnaBen.lean`

```lean
theorem H3_I_is_Ana_derivable :
    (frame String).Derivable (defaultSpace String) anaBenStated (same "I" "Ana")

theorem H3_I_is_Ana_derivable_only :
    (frame String).Derivable (defaultSpace String) anaBenStated (same "I" "Ana") ∧
      ¬ (frame String).Excluded (defaultSpace String) anaBenStated (same "I" "Ana") ∧
      ¬ (frame String).Independent (defaultSpace String) anaBenStated (same "I" "Ana")
```

**H4. The body `genoveva`.** `MeaningTheory/Examples/Genoveva.lean`

```lean
theorem H4_genoveva_agrees : (frame String).Agrees (defaultSpace String) genoveva

theorem H4_genovevaFull_does_not_agree :
    ¬ (frame String).Agrees (defaultSpace String) genovevaFull

theorem H4_largest_agreeing_sets (A : Set (Record String)) :
    (frame String).LargestAgreeing (defaultSpace String) genovevaFull A ↔
      A = withoutSeenIn1697 ∨ A = withoutSeenIn1781 ∨ A = withoutAnchor ∨
        A = withoutOneYearOnly ∨ A = withoutYearsAreTwo

theorem H4_at_least_one_planet_derivable :
    (frame String).DerivableUnderConflict (defaultSpace String) genovevaFull
      (atLeast 1 "planet")

theorem H4_seen_in_1697_independent :
    (frame String).IndependentUnderConflict (defaultSpace String) genovevaFull seenIn1697

theorem H4_seen_in_1781_independent :
    (frame String).IndependentUnderConflict (defaultSpace String) genovevaFull seenIn1781

theorem H4_planets_are_one_independent :
    (frame String).IndependentUnderConflict (defaultSpace String) genovevaFull anchor
```

### 3.5 Companions and checked examples

These are not statements of section 7. Sections 4 and 6 cite them.

```lean
theorem independent_iff_not_settled :
    F.Independent S B i ↔ ¬ F.Derivable S B i ∧ ¬ F.Excluded S B i

theorem not_agrees_of_derivable_of_excluded (hd : F.Derivable S B i)
    (he : F.Excluded S B i) : ¬ F.Agrees S B

theorem derivable_insert_of_states (hst : F.States r i) :
    F.Derivable S (insert r B) i

theorem B3_new_record_settles_open_item_of_agrees (hst : F.States r i)
    (hag : F.Agrees S (insert r B)) :
    F.Derivable S (insert r B) i ∧ ¬ F.Excluded S (insert r B) i ∧
      ¬ F.Independent S (insert r B) i

theorem excluded_insert_of_item_fails_under_record
    (hfails : ∀ M, F.recHolds r M → ¬ F.itemHolds i M) :
    F.Excluded S (insert r B) i

theorem largestAgreeing_iff_no_record_can_be_added :
    F.LargestAgreeing S B A ↔
      A ⊆ B ∧ F.Agrees S A ∧ ∀ r ∈ B, r ∉ A → ¬ F.Agrees S (insert r A)

theorem reopened_iff_of_derivable (hB' : B'.Finite) (hBB' : B ⊆ B')
    (hag : F.Agrees S B) (hd : F.Derivable S B i) :
    F.IndependentUnderConflict S B' i ↔
      ∃ A, F.LargestAgreeing S B' A ∧ ¬ F.Derivable S A i

theorem reopened_iff_of_excluded (hB' : B'.Finite) (hBB' : B ⊆ B')
    (hag : F.Agrees S B) (he : F.Excluded S B i) :
    F.IndependentUnderConflict S B' i ↔
      ∃ A, F.LargestAgreeing S B' A ∧ ¬ F.Excluded S A i

theorem C5_untouched_by_conflict_stays_excluded
    (h : F.Excluded S (F.commonRecords S B) i) : F.ExcludedUnderConflict S B i

theorem reopened_though_every_largest_agreeing_set_settles :
    ∃ (F : Frame.{0, 0, 0}) (S : F.Space) (B B' : F.Body) (i : F.Item),
      B ⊆ B' ∧ B'.Finite ∧ F.Agrees S B ∧ F.Derivable S B i ∧
        F.IndependentUnderConflict S B' i ∧
        ∀ A, F.LargestAgreeing S B' A → F.Settled S A i

theorem independent_of_untouched_records_yet_derivable_under_conflict :
    ∃ (F : Frame.{0, 0, 0}) (S : F.Space) (B : F.Body) (i : F.Item),
      B.Finite ∧ S.Nonempty ∧ F.Independent S (F.commonRecords S B) i ∧
        F.DerivableUnderConflict S B i

theorem statuses_under_conflict_collapse_in_empty_space (B : F.Body) (i : F.Item) :
    F.DerivableUnderConflict (∅ : F.Space) B i ∧
      F.ExcludedUnderConflict (∅ : F.Space) B i

theorem infinite_body_with_no_largest_agreeing_set :
    ∃ (F : Frame.{0, 0, 0}) (S : F.Space) (B : F.Body),
      S.Nonempty ∧ ¬ F.Agrees S B ∧ (∀ A, ¬ F.LargestAgreeing S B A) ∧
        ∀ i, F.DerivableUnderConflict S B i ∧ F.ExcludedUnderConflict S B i

theorem limit_for_rule_placed_in_a_structure (h : F.Independent S B i)
    (rule : F.Structure → F.Body → Answer)
    (honly : ∀ M M' : F.Structure, rule M B = rule M' B) :
    ∃ M ∈ S, F.Fits M B ∧
      ((rule M B = Answer.yes ∧ ¬ F.itemHolds i M) ∨
        (rule M B = Answer.no ∧ F.itemHolds i M))

theorem guaranteed_answer_exists_iff_settled :
    (∃ a, F.Guaranteed S B i a) ↔ F.Settled S B i

theorem independent_iff_no_guaranteed_answer :
    F.Independent S B i ↔ ¬ ∃ a, F.Guaranteed S B i a

theorem E3_symmetry_preserves_statuses_under_conflict (ρ : Recoding F F)
    (hsym : ρ.IsSymmetry S B) (hij : ρ.itemMap i = j) :
    (F.DerivableUnderConflict S B i ↔ F.DerivableUnderConflict S B j) ∧
      (F.ExcludedUnderConflict S B i ↔ F.ExcludedUnderConflict S B j) ∧
      (F.IndependentUnderConflict S B i ↔ F.IndependentUnderConflict S B j)

theorem atMost_iff_not_atLeast_succ (M : Structure T) (n : ℕ) (K : T) :
    (Record.atMost n K).HoldsIn M ↔ ¬ (Record.atLeast (n + 1) K).HoldsIn M

theorem agrees_assumedSpace_iff (A B : Set (Record T)) :
    (frame T).Agrees (assumedSpace A) B ↔ (frame T).Agrees (defaultSpace T) (B ∪ A)

theorem F2_statuses_under_conflict_unchanged_by_recoding (e : T ≃ T')
    (B : Set (Record T)) (i : Record T) :
    ((frame T').DerivableUnderConflict (defaultSpace T') (Record.map e '' B) (i.map e) ↔
        (frame T).DerivableUnderConflict (defaultSpace T) B i) ∧
      ((frame T').ExcludedUnderConflict (defaultSpace T') (Record.map e '' B) (i.map e) ↔
        (frame T).ExcludedUnderConflict (defaultSpace T) B i) ∧
      ((frame T').IndependentUnderConflict (defaultSpace T') (Record.map e '' B)
          (i.map e) ↔
        (frame T).IndependentUnderConflict (defaultSpace T) B i)

theorem F2_statuses_under_assumption_unchanged_by_recoding (e : T ≃ T')
    (A B : Set (Record T)) (i : Record T) :
    ((frame T').Derivable (assumedSpace (Record.map e '' A)) (Record.map e '' B)
          (i.map e) ↔
        (frame T).Derivable (assumedSpace A) B i) ∧
      ((frame T').Excluded (assumedSpace (Record.map e '' A)) (Record.map e '' B)
          (i.map e) ↔
        (frame T).Excluded (assumedSpace A) B i) ∧
      ((frame T').Independent (assumedSpace (Record.map e '' A)) (Record.map e '' B)
          (i.map e) ↔
        (frame T).Independent (assumedSpace A) B i)

theorem F4_whom_I_names_default {π : Equiv.Perm T} {B : Set (Record T)}
    (hB : IsTokenSymmetry π B) {I a b : T} (hI : π I = I) (hab : π a = b) :
    (((frame T).Derivable (defaultSpace T) B (Record.same I a) ↔
          (frame T).Derivable (defaultSpace T) B (Record.same I b)) ∧
        ((frame T).Excluded (defaultSpace T) B (Record.same I a) ↔
          (frame T).Excluded (defaultSpace T) B (Record.same I b)) ∧
        ((frame T).Independent (defaultSpace T) B (Record.same I a) ↔
          (frame T).Independent (defaultSpace T) B (Record.same I b))) ∧
      (¬ (frame T).Derivable (defaultSpace T) B (Record.same a b) →
        ¬ (frame T).Derivable (defaultSpace T) B (Record.same I a))

theorem counterpart_fixed_iff_no_symmetry_moves (e : T ≃ T') (B : Set (Record T))
    (a : T) :
    (∀ e₁ e₂ : T ≃ T', Record.map e₁ '' B = Record.map e '' B →
        Record.map e₂ '' B = Record.map e '' B → e₁ a = e₂ a) ↔
      ∀ σ : Equiv.Perm T, IsTokenSymmetry σ B → σ a = a

theorem copies_change_nothing_plain (M : Structure T) (m₀ : M.Member) (ι : Type)
    {r : Record T} (hr : r.IsPlain) :
    r.HoldsIn (M.withCopies m₀ ι) ↔ r.HoldsIn M

theorem Structure.withCopies_notToldApart (M : Structure T) (m₀ : M.Member) (ι : Type)
    (j : ι) : (M.withCopies m₀ ι).NotToldApart (.inl m₀) (.inr j)

theorem no_rule_obtains_luna_barks (rule : Set (Record String) → Answer) :
    ∃ M ∈ defaultSpace String, (frame String).Fits M luna ∧
      ((rule luna = Answer.yes ∧ ¬ (occurs "barks" ["Luna"]).HoldsIn M) ∨
        (rule luna = Answer.no ∧ (occurs "barks" ["Luna"]).HoldsIn M))

theorem luna_barks_derivable_once_stated :
    (frame String).Derivable (defaultSpace String)
      (insert (occurs "barks" ["Luna"]) luna) (occurs "barks" ["Luna"])

theorem luna_does_not_bound_the_dogs (n : ℕ) :
    ¬ (frame String).Derivable (defaultSpace String) luna (atMost n "dog")

theorem luna_does_not_tell_rex_from_fido :
    ¬ (frame String).Derivable (defaultSpace String) luna (notSame "Rex" "Fido")

theorem symmetry_with_both_items_excluded :
    IsTokenSymmetry exchangeGods twoGodsAndAThird ∧
      (frame String).Agrees (defaultSpace String) twoGodsAndAThird ∧
      (frame String).Excluded (defaultSpace String) twoGodsAndAThird (same "I" "g1") ∧
      (frame String).Excluded (defaultSpace String) twoGodsAndAThird (same "I" "g2")

theorem seen_in_1697_excluded_where_left_out :
    (frame String).Excluded (defaultSpace String) withoutSeenIn1697 seenIn1697

theorem planets_are_two_where_anchor_left_out :
    (frame String).Excluded (defaultSpace String) withoutAnchor anchor

theorem genovevaFull_commonRecords :
    (frame String).commonRecords (defaultSpace String) genovevaFull =
      {p1IsPlanet, p2IsPlanet}

theorem luna_barks_independent_without_assumption :
    (frame String).Independent (defaultSpace String) rexAndLuna (occurs "barks" ["Luna"])

theorem luna_barks_derivable_under_assumption :
    (frame String).Derivable (assumedSpace everyDogBarks) rexAndLuna
      (occurs "barks" ["Luna"])

theorem B4_in_L1 :
    (frame String).Narrower (assumedSpace everyDogBarks) (defaultSpace String) ∧
      (frame String).Derivable (assumedSpace everyDogBarks) rexAndLuna
        (occurs "barks" ["Luna"]) ∧
      (frame String).Agrees (assumedSpace everyDogBarks) rexAndLuna ∧
      (frame String).Agrees (defaultSpace String) (insert lunaDoesNotBark rexAndLuna) ∧
      ¬ (frame String).Agrees (assumedSpace everyDogBarks)
        (insert lunaDoesNotBark rexAndLuna)

theorem a_rule_with_sameness_bounds_number :
    (frame String).Derivable (defaultSpace String) {oneDogOnly} (atMost 1 "dog")

theorem same_relation_words_need_not_share_occurrences :
    (frame String).Independent (defaultSpace String) bitAndChomped
      (occurs "chomped" ["Rex", "Bill"])

theorem Agrees.mono_body (hBB' : B ⊆ B') (h : F.Agrees S B') : F.Agrees S B
```

## 4. Variants

No statement of section 7 was weakened, and none has a hypothesis added. The differences from the wording of section 7 are these. In each the Lean statement says at least what section 7 says.

| Statement | Difference |
|---|---|
| B3 | Stated as given. Its hypothesis that the item is independent is not used by the proof. `derivable_insert_of_states` is the same statement without it. |
| C1, first part | The space is not assumed to have a structure. An agreeing subset already supplies one. |
| C2 | The body is not assumed finite. |
| C4 | Only the larger body is assumed finite. The smaller one is contained in it, so it is finite as well and nothing is lost. |
| C5 | The body is not assumed finite, and the space is not assumed to have a structure. |
| D2 | Not stated apart. D1 is already D2: its rule takes the body and nothing else. |
| E1, E2 | "Maps one space onto another" is the hypothesis `ρ.strMap '' S = T`: the counterparts of the structures of `S` are exactly the structures of `T`. |
| F2 | Proved for an exchange between two sets of tokens, `T ≃ T'`. With the same tokens on both sides this is the statement of section 7: a recoding of the L1 frame onto itself. |
| F4 | The symmetry is only assumed to carry `a` to `b`, not also `b` to `a`. The space is any space in which the exchange is a symmetry in the sense of frames, so by F3 it covers the default space and every assumed space. `F4_whom_I_names_default` is the form for the default space. |
| G2 | As given. `copies_change_nothing_plain` is the same for any number of further members. |
| G3 | The hypothesis that the body agrees is not written apart. The other hypothesis, that some structure fits the body, already says it. |
| G4, G5 | Section 7 asks for the statement to be found. The statements found are in section 3.4. Why they say what the ruling says is in `CORRESPONDENCE.md`, and the owner is asked to confirm them in `QUESTIONS_FOR_OWNER.md`, question 4. |
| H4 | "The three records of the decided table and the anchor" is read as the body `genoveva` of rung one, section 9.1, with its five lines. The four statuses are statuses under conflict in the default space. |

## 5. What blocks each unproved statement

No statement of section 7 is unproved. `MeaningTheory/Open/` holds only a note that says so.

Three things were asked about and are not theorems of this stage. They are named here so that nothing is taken as proved that is not.

- The second sentence of clause 1.5. Section 7.9 of the brief says not to try it. The most faithful exact statement found, and what stands in its way, are in `QUESTIONS_FOR_OWNER.md`, question 1.
- The remark under ruling 6 that elements which a symmetry exchanges "cannot be singled out by any description". Section 7 does not ask for it. F4 and F5 do not use descriptions (section 6.6).
- The claims that rung one records in its `LEAN_NOTES.md`, such as "finite structures are enough for L1". Section 7 does not ask for them (section 7.3 below).

## 6. What the work showed about the clauses

Each point names the Lean theorem that checks it. Where a point rests on an argument in words and not on the machine, it says so.

### 6.1 The three statuses (clause 1.3)

- "Independent" says the same as "neither derivable nor excluded". This needs no agreement (`independent_iff_not_settled`).
- "Exactly one status" does need agreement (A1). Without it every item is both derivable and excluded (A2). The converse holds as well: if some item is both, the body does not agree (`not_agrees_of_derivable_of_excluded`).

### 6.2 New records (clause 5.1, second sentence)

- B3 does not need the item to have been independent. A record that states an item makes it derivable, whatever its status was (`derivable_insert_of_states`).
- The enlarged body may no longer agree. Then by A2 the item is excluded as well as derivable, and clause 1.9 has to take over. Where the enlarged body does agree, the item is derivable and has no other status (`B3_new_record_settles_open_item_of_agrees`).
- Clause 5.1 says "derivable or excluded". The brief's table defines "states" for the first half only. The second half is proved for a record under which the item fails in every structure where the record holds (`excluded_insert_of_item_fails_under_record`). That relation was given no name, since the brief says not to add to its table.
- As the brief defines "states", a record that holds in no structure states every item.

### 6.3 Assumptions (clause 1.5)

- B4 is an example, as asked. The general statement behind it is A2 read in the narrower space: once the body no longer agrees under the assumption, every item is both derivable and excluded there, so no status under the assumption says anything. `B4_in_L1` shows the same in L1 with the dogs of the ruling: under the named assumption that every dog barks, "Luna barks" is derivable; after the record "not Luna barks" the body agrees in the default space and not under the assumption.
- A body agrees under a named assumption exactly when the body and the assumption's records, taken together, agree in the default space (`agrees_assumedSpace_iff`). So rung one's "assumption refuted" is the conflict of the body with the assumption's records, where the body alone does not conflict.

### 6.4 Conflict (clause 1.9)

- **"Largest" is by inclusion.** The brief words it as "cannot be enlarged within the body without ceasing to agree", and the Lean follows it. It says the same as rung one, section 6.4: no further record of the body can be added (`largestAgreeing_iff_no_record_can_be_added`). It does not mean "with the greatest number of records": two largest agreeing sets of one body may differ in size.
- **One space or two.** Clause 1.9 defines conflict by the default space. The brief's abstract layer uses one space both for agreement and for the statuses, and the Lean follows the brief. Rung one, section 6.4, uses two: conflict is found in the default space, and statuses within each largest agreeing set are then computed in the assumed space. The theorems C1 to C5 are about the one-space reading. This is question 2 for the owner.
- **Finite bodies.** C1 and C3 need the body to be finite. There is a frame and a body that is not finite with no largest agreeing set at all; every item is then both derivable and excluded under conflict (`infinite_body_with_no_largest_agreeing_set`). C2 and C5 need no such hypothesis.
- **A space with no structure.** C3 also needs the space to have a structure. In a space with none, no set of records agrees, and every item is both derivable and excluded under conflict (`statuses_under_conflict_collapse_in_empty_space`).
- **"Reopened exactly when some largest agreeing set of the records no longer settles it"** ("Consequences awaiting proof", statement 3, last sentence). Read word for word, this is not exact. An item that was derivable is reopened exactly when some largest agreeing set does not make it *derivable* (`reopened_iff_of_derivable`; for an excluded item, `reopened_iff_of_excluded`). That set may still settle the item, the other way. A small frame shows it: the item is reopened although each of the two largest agreeing sets settles it (`reopened_though_every_largest_agreeing_set_settles`). The case of Genoveva shows it too: the largest agreeing set that leaves out the novel's sighting does not merely lack "first seen in 1697", it excludes it (`seen_in_1697_excluded_where_left_out`). "No longer settles it as before" would be exact. This is question 5.
- **"Whatever the conflict does not touch keeps its ordinary status"** (the sentence after the table of Genoveva). C5 proves it for derivable items, and `C5_untouched_by_conflict_stays_excluded` for excluded ones. There is no such statement for independent items. An item can be independent of the records the conflict does not touch and still be derivable under conflict, because each largest agreeing set makes it derivable by a different record (`independent_of_untouched_records_yet_derivable_under_conflict`). This is question 6.
- C4 is proved by the argument the rulings sheet gives for it, unchanged.

### 6.5 The limit (clause 5.1, first sentence)

- D1 holds for every rule, whatever it computes. The space and the item are fixed outside the rule, so a rule made for one item in one space is covered.
- The limit is exact. Say an answer comes with a guarantee when it is right in every structure of the space that fits the body. Then an answer with a guarantee exists exactly when the item is settled, and an item is independent exactly when no answer comes with a guarantee (`guaranteed_answer_exists_iff_settled`, `independent_iff_no_guaranteed_answer`). "With a guarantee" is not in the brief's table; this reading is local to those two companions.
- `limit_for_rule_placed_in_a_structure` is D1 for a rule that is handed a structure as well, as long as its answer for the body does not depend on the structure.
- On the body of ruling 1: no rule obtains "Luna barks" (`no_rule_obtains_luna_barks`), and once the record is added it is derivable (`luna_barks_derivable_once_stated`).

### 6.6 Recoding and counterparts (clause 4.2)

- E1 asks that the recoding map the one space onto the other. An exchange of tokens always does so for the default space (F2). For the space under a named assumption it does so when the assumption is recoded together with the body (`F2_statuses_under_assumption_unchanged_by_recoding`). If the body is recoded and the assumption is left in the old tokens, the theorem does not apply.
- A recoding of frames, as the brief defines it, is wider than an exchange of tokens: any three one-to-one correspondences that keep what holds. E1 to E3 are proved for all of them.
- F5 is proved together with its converse: the counterpart of a token is fixed exactly when no symmetry of the body moves it (`counterpart_fixed_iff_no_symmetry_moves`). This holds for every body, finite or not. It is the agreement of two computations that rung one, section 7.7, is told to check.
- "Fixed" is taken as rung one, section 7.7, gives it: every one-to-one exchange of tokens that carries the body's records onto the recoded body's records sends the token to the same place. Under ruling 4 it is also said that the correspondence "is itself an item with a status". That is not written in Lean at this stage: a correspondence across two encodings is not a record of L1.
- A token that the body never uses is moved by a symmetry, namely its exchange with another unused token. So by F5 its counterpart is not fixed. This follows at once from the definitions and is not stated as a theorem.
- The remark under ruling 6 speaks of elements that "cannot be singled out by any description", and says the second sentences of clauses 4.2 and 5.2 are theorems for that reason. F4 and F5, as section 7 states them, do not speak of descriptions. F4 follows from E3. F5 follows from doing the symmetry first and the recoding after. The statement about descriptions is not proved here.
- Rung one's W7 asks that a symmetry map each relation word to one with the same number of participants. The Lean has no declared number (section 6.8). No condition is lost for the words a body uses: an exchange that maps the body's records onto themselves cannot change how many participants such a word has.

### 6.7 Whom "I" names (clause 5.2, second sentence)

- What F4 gives is: the two items have the same status, and neither is derivable unless the two elements are derivably the same. Clause 5.2 says the records "always leave it open". If "open" is read as "independent", that is more than holds. Both items can be excluded: add to `two_gods` the records "`I` is not the same as `g1`" and "`I` is not the same as `g2`"; the exchange of the gods is still a symmetry, the body agrees, and both items are excluded (`symmetry_with_both_items_excluded`). What always holds is that the records never settle whom "I" names in favour of one of two elements that a symmetry exchanges. This is question 3.
- The hypothesis that "`a` is the same as `b`" is not derivable cannot be dropped. In the body "`I` is the same as `a`. `I` is the same as `b`." the exchange of `a` with `b` is a symmetry that leaves `I` in place, and "`I` is the same as `a`" is derivable. This is an argument in words; it is not in the Lean.
- F4 needs only that the symmetry carry `a` to `b`. It does need `I` left in place. In rung one's body `ring` the predicted symmetries move `I` as well; F4 applies to those that do not.
- In `two_gods` nothing says that "I" is one of the two gods. The table under ruling 5 says "Two structures fit and differ on which god 'I' names". In the default space many structures fit, and in some of them "I" names a third member that belongs to god. The proof of `symmetry_with_both_items_excluded` uses such a structure. The decided statuses are not affected.

### 6.8 L1 as written (the brief, section 5.2; rung one, sections 5 and 6)

Five points of the L1 definitions are choices. Each is marked in the docstring of the definition it belongs to (`Structure` and `Record.HoldsIn` in `MeaningTheory/L1/Semantics.lean`). Everything in `MeaningTheory/L1/` and `MeaningTheory/Examples/` depends on those two definitions.

| Choice | What was taken | What would change otherwise |
|---|---|---|
| L1-a | The members of a structure form a type of Lean's lowest universe, `Type`. | Nothing in this stage. Every proof goes through for larger universes. |
| L1-b | No number of participants is declared for a relation word. A word is given a set of lists of members of any length. These are the brief's words. Rung one declares a number for each word. | No status. A record that uses a word with its declared number never reads lists of another length. |
| L1-c | The lists go with the relation word, the token, and not with the member the token stands for. Both briefs say so. | See question 7. As it stands, from "`bit` is the same as `chomped`" and "Rex bit Bill" it does not follow that Rex chomped Bill: the item is independent (`same_relation_words_need_not_share_occurrences`). |
| L1-d | Variables are numbered. A clause is read over every choice of a member for every number. | Nothing. A structure has at least one member, so this says the same as choosing for the variables that occur. |
| L1-e | "N distinct members" is written with a finite set of N members (`Finset`). "At most N" says that no finite set of members that belong has more than N members. | Nothing. "At most N" holds exactly when "at least N + 1" fails (`atMost_iff_not_atLeast_succ`). |

Four further points follow the briefs and are noted for completeness.

- A body is a set of records. Order and repetition play no part, as rung one, section 7.8, says.
- Items are all records, rules included, as the brief says. Rung one, section 5.3, says a rule is not an item. No theorem here turns on it.
- Tokens are any type. The examples use strings. Reserved words, the spelling of variables and numerals belong to the written form and have no counterpart in Lean.
- A condition or a conclusion of a rule is any literal: a belonging, a relation or a sameness, or the denial of one, over tokens and variables.

### 6.9 Counting (ruling 6)

- **Which records meet the conditions.** Ruling 6 says its results "are proved for structures with relations only, described without a sign for sameness", and leaves to rung one whether the language of a body meets those conditions. For L1 the answer is: the plain records meet them, that is, the clauses with no sameness atom. For them copies change nothing (G2) and merging changes nothing (G4). Records that speak of sameness, and number records, do not meet them, and the results can fail for such records, as the next point shows.
- **"Unless they state it"** (clause 6.3). Plain records never bound a number from above (G3). A number record is one way to state the number. A rule that speaks of sameness is another: from the one rule "if `?x` belongs to dog and `?y` belongs to dog then `?x` is the same as `?y`", the item "at most 1 member belongs to dog" is derivable (`a_rule_with_sameness_bounds_number`). So the hypothesis of G3 that the records are plain cannot be dropped, and "state it" covers more than number records.
- **From below** (G5). For a body of plain records, "at least N members belong to K" is derivable exactly when every structure that fits the body keeps N members of K apart under every merging that no relation forbids (`G5_at_least_derivable_iff`). For two tokens: "`a` is not the same as `b`" is derivable exactly when, in every structure that fits the body, some relation tells apart the members they stand for (`G5_plain_records_tell_tokens_apart_iff`). On the body `luna`: "Rex is not the same as Fido" is not derivable (`luna_does_not_tell_rex_from_fido`), "at least 2 members belong to dog" is independent (H1), and for no N is "at most N members belong to dog" derivable (`luna_does_not_bound_the_dogs`).
- **"No relation tells them apart"** is written inside one structure: putting either member in place of the other, at any places, never changes whether belonging or a relation holds. The grades under ruling 6 speak of descriptions. The link between the two is not proved here.
- **"One anonymous element per kind is enough"** (ruling 6, consequences). G2 and G4 support this for plain bodies and plain items. They say nothing for bodies with sameness or number records.
- G1 does need the map to be onto, as section 7 words it.

### 6.10 The decided cases

- **H1.** "At least 2 members belong to dog" is independent because the four names may all stand for one member. This agrees with what rung one predicts for the default space.
- **H2, H3.** As decided. H3 is A3; the body agrees, so the status is not the collapsed one of A2 (`H3_I_is_Ana_derivable_only`). "`I` is the same as `g2`" is obtained from "`I` is the same as `g1`" by the symmetry, which is F4 at work.
- **H4.** The body as rung one writes it agrees: one member fits it. This confirms rung one's prediction. With the two further records it does not agree, and it has exactly five largest agreeing sets, each leaving out one of the five records that take part: one of the two sightings, the anchor, the record that a first sighting has one year only, or the record that the two years are two (`H4_largest_agreeing_sets`). The decided table speaks of three records; with them alone there is no conflict, and with the two further ones there are five worlds, not three. The four statuses come out as the table says. The records the conflict does not touch are the two that say `P1` and `P2` are planets (`genovevaFull_commonRecords`).

### 6.11 Clause 1.5, second sentence

"The records can refute it and can never confirm it." Not attempted, as section 7.9 says. See `QUESTIONS_FOR_OWNER.md`, question 1.

## 7. For the second stage

### 7.1 Definitions and lemmas that will be reused

- **The abstract layer.** `Frame` and the notions of the brief's table. The lemmas on how fitting, agreeing and the statuses change with the body and the space: `Fits.mono`, `fits_insert`, `fits_union`, `Agrees.mono_body`, `Agrees.mono_space`, `Derivable.mono_body`, `Excluded.mono_body`, `Derivable.mono_space`, `Excluded.mono_space`. A language added later only has to be shown to be a frame; A1 to E3 then hold for it with no further work.
- **Conflict.** `largestAgreeing_iff_no_record_can_be_added` and `largestAgreeing_diff_singleton` are the two ways used to show that a given set is a largest agreeing set. `largestAgreeing_of_leaves_out` in the Genoveva file is the pattern for listing all of them in a small body.
- **Recoding.** `Recoding`, `Recoding.symm`, and the lemmas `fits_iff` to `independentUnderConflict_iff`. `tokenRecoding` and `Structure.recode` for L1.
- **L1.** The lemmas `F1_R1_belongs` to `F1_R7_never` turn each record form into its reading; proofs about bodies should use them and not unfold the definitions. `derivable_default_iff`, `excluded_default_iff` and `independent_default_of` do the same for statuses in the default space. `assumedSpace` and `agrees_assumedSpace_iff` are the start of named assumptions.
- **Counting.** `G1_core_lemma` is the one tool behind G2 to G5: any change of structure that is a map onto, keeps the tokens and keeps the relations, changes no plain record. `Structure.withCopies` and `Structure.merge` are the two constructions.
- **Small structures.** `oneMember`, `lunaSilent`, `iAmFirstGod`, `iAmSecondGod` and the four structures of the Genoveva file are written so that Lean can decide what holds in them by computation.

### 7.2 What the second stage will have to add

- Which records count as items (clause 7.1). Here every record is an item.
- Possibility, witnesses and the kinds of an element. None of it is here.
- If the owner rules for two spaces under conflict (question 2), a second form of the statuses under conflict, and C3 and C4 again for it.
- If the owner rules that a relation goes with the element its word stands for (question 7), a change to `Structure` and to `Atom.HoldsIn`. The abstract layer is not touched by it.

### 7.3 What rung one should be asked to check

1. **The decided cases against its two engines**: the statuses of H1 to H4, and that the full body of Genoveva has exactly the five largest agreeing sets of `H4_largest_agreeing_sets`.
2. **Symmetry and counterparts.** `counterpart_fixed_iff_no_symmetry_moves` is proved in general. If rung one's two computations ever disagree on a body, one of them has a bug.
3. **Recoding.** Statuses are unchanged by recoding in the default space, and under a named assumption when the assumption is recoded with the body. Both are proved in general. A recoding test that fails is a bug in the program.
4. **Conflict under a named assumption** (rung one, section 6.4, last sentence). Ask it to report the bodies where some largest agreeing set does not agree in the assumed space, and what status it then gives. See question 2.
5. **Sameness of relation words.** Ask it to run the body "`bit` is the same as `chomped`. Rex bit Bill." and report the status of "Rex chomped Bill". By the definitions of both briefs it is independent (`same_relation_words_need_not_share_occurrences`). See question 7.
6. **Properties it can test on random bodies** (its section 9.8), all proved here in general: exactly one status when the body agrees (A1); exactly one status under conflict (C3); a settled item keeps its status when records are added and the body still agrees (B1); for a body of plain records in which some structure has a member of K, no item "at most N members belong to K" is derivable (G3).
7. **Three claims it relies on that are not proved here.** That finite structures are enough for L1; that two further unnamed members are enough for its engine E; that its faster path gives the same statuses. For the first there is an argument in words, not checked by the machine: every clause of L1 says something of every choice of members, so a clause that holds in a structure still holds when members are removed, as long as every member is kept that a token of the body or of the item stands for. The other tokens can be made to stand for any member that is kept. A body with finitely many tokens therefore has a finite structure that fits it whenever it has any, with further members kept only as its "at least N" records and the item require. Turning this into a proof is a natural first lemma for the second stage.
