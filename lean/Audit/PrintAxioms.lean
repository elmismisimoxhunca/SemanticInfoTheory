/-
The audit asked for by `lean/SPEC.md`, section 3, rule 3: for every theorem of
section 7, print what it rests on. The root of the project does not import
this file. Run it from the folder `lean/` with

    lake env lean Audit/PrintAxioms.lean

Only `propext`, `Classical.choice` and `Quot.sound` may appear in the output.
-/
import MeaningTheory

open MeaningTheory MeaningTheory.Frame MeaningTheory.Recoding MeaningTheory.L1
open MeaningTheory.L1.Examples

-- 7.1 Statuses
#print axioms A1_one_status_and_only_one
#print axioms A2_without_agreement_statuses_collapse
#print axioms A3_stated_item_is_derivable
-- 7.2 How statuses change
#print axioms B1_settled_stays_settled
#print axioms B1_settled_keeps_status
#print axioms B1_only_independent_can_change
#print axioms B2_narrower_space_settles_more
#print axioms B2_settled_keeps_status
#print axioms B3_new_record_settles_open_item
#print axioms B4_status_under_assumption_lasts_only_while_records_fit
-- 7.3 Conflict
#print axioms C1_agreeing_subset_in_largest_agreeing
#print axioms C1_largest_agreeing_exists
#print axioms C2_with_agreement_conflict_statuses_are_plain
#print axioms C3_one_status_and_only_one_under_conflict
#print axioms C4_reopened_never_reversed
#print axioms C5_untouched_by_conflict_stays_derivable
-- 7.4 The limit
#print axioms D1_nothing_independent_with_a_guarantee
-- 7.5 Recoding and symmetry, abstract
#print axioms E1_recoding_preserves_statuses
#print axioms E2_recoding_preserves_conflict
#print axioms E3_symmetry_preserves_statuses
-- 7.6 L1
#print axioms L1.frame
#print axioms F1_R1_belongs
#print axioms F1_R2_occurs
#print axioms F1_R3_notBelongs
#print axioms F1_R3_notOccurs
#print axioms F1_R4_everyOccurs
#print axioms F1_R4_everyBelongs
#print axioms F1_R4_noOccurs
#print axioms F1_R4_noBelongs
#print axioms F1_R5_same
#print axioms F1_R5_notSame
#print axioms F1_R6_atLeast
#print axioms F1_R6_atMost
#print axioms F1_R7_rule
#print axioms F1_R7_never
#print axioms tokenRecoding
#print axioms F2_exchange_of_tokens_maps_default_space
#print axioms F2_statuses_unchanged_by_recoding
#print axioms F3_token_symmetry_is_frame_symmetry
#print axioms F3_token_symmetry_is_frame_symmetry_under_assumption
#print axioms F4_whom_I_names_same_status
#print axioms F4_whom_I_names_not_derivable
#print axioms F5_counterpart_not_fixed
-- 7.7 Counting
#print axioms G1_core_lemma
#print axioms G2_copies_change_nothing_plain
#print axioms G3_plain_records_do_not_bound_number_from_above
#print axioms G4_merging
#print axioms G5_plain_records_tell_tokens_apart_iff
#print axioms G5_at_least_derivable_iff
#print axioms G5_plain_records_do_not_settle_number_from_below
-- 7.8 Decided cases
#print axioms H1_luna_barks_independent
#print axioms H1_every_dog_barks_independent
#print axioms H1_at_least_one_dog_derivable
#print axioms H1_at_least_two_dogs_independent
#print axioms H2_gods_are_two
#print axioms H2_I_is_g1_independent
#print axioms H2_I_is_g2_independent
#print axioms H2_exchange_is_token_symmetry
#print axioms H2_exchange_is_symmetry
#print axioms H3_I_is_Ana_derivable
#print axioms H3_I_is_Ana_derivable_only
#print axioms H4_genoveva_agrees
#print axioms H4_genovevaFull_does_not_agree
#print axioms H4_largest_agreeing_sets
#print axioms H4_at_least_one_planet_derivable
#print axioms H4_seen_in_1697_independent
#print axioms H4_seen_in_1781_independent
#print axioms H4_planets_are_one_independent
-- Companions and checked examples named in the report
#print axioms independent_iff_not_settled
#print axioms not_agrees_of_derivable_of_excluded
#print axioms derivable_insert_of_states
#print axioms B3_new_record_settles_open_item_of_agrees
#print axioms excluded_insert_of_item_fails_under_record
#print axioms largestAgreeing_iff_no_record_can_be_added
#print axioms reopened_iff_of_derivable
#print axioms reopened_iff_of_excluded
#print axioms C5_untouched_by_conflict_stays_excluded
#print axioms reopened_though_every_largest_agreeing_set_settles
#print axioms infinite_body_with_no_largest_agreeing_set
#print axioms limit_for_rule_placed_in_a_structure
#print axioms guaranteed_answer_exists_iff_settled
#print axioms independent_iff_no_guaranteed_answer
#print axioms E3_symmetry_preserves_statuses_under_conflict
#print axioms F2_statuses_under_conflict_unchanged_by_recoding
#print axioms F4_whom_I_names_default
#print axioms counterpart_fixed_iff_no_symmetry_moves
#print axioms atMost_iff_not_atLeast_succ
#print axioms agrees_assumedSpace_iff
#print axioms copies_change_nothing_plain
#print axioms Structure.withCopies_notToldApart
#print axioms no_rule_obtains_luna_barks
#print axioms luna_barks_derivable_once_stated
#print axioms luna_does_not_bound_the_dogs
#print axioms luna_does_not_tell_rex_from_fido
#print axioms B4_in_L1
#print axioms statuses_under_conflict_collapse_in_empty_space
#print axioms F2_statuses_under_assumption_unchanged_by_recoding
#print axioms symmetry_with_both_items_excluded
#print axioms seen_in_1697_excluded_where_left_out
#print axioms planets_are_two_where_anchor_left_out
#print axioms genovevaFull_commonRecords
#print axioms oneDogOnly_not_plain
#print axioms a_rule_with_sameness_bounds_number
#print axioms independent_of_untouched_records_yet_derivable_under_conflict
#print axioms same_relation_words_need_not_share_occurrences

/-!
The same check for every declaration of the project at once, the helper lemmas
and the definitions included. It prints how many declarations were checked and
lists any that rests on something other than the three standard principles.
-/

open Lean Elab Command in
/-- Check every declaration whose file lies under `MeaningTheory`. -/
elab "#check_every_declaration" : command => do
  let env ← getEnv
  let allowed : List Name := [``propext, ``Classical.choice, ``Quot.sound]
  let mut bad : Array (Name × Name) := #[]
  let mut n : Nat := 0
  for (name, _) in env.constants.toList do
    if let some idx := env.getModuleIdxFor? name then
      let modName := env.header.moduleNames[idx.toNat]!
      if (`MeaningTheory).isPrefixOf modName then
        n := n + 1
        let axs ← Lean.collectAxioms name
        for a in axs do
          unless allowed.contains a do
            bad := bad.push (name, a)
  logInfo m!"declarations checked: {n}; resting on anything else: {bad.size} {bad}"

#check_every_declaration
