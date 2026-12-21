/-
An L1 case of B4: a status held under a named assumption, and its end.

Sources: `meaning_theory/RULINGS.md`, clause 1.5 and the account of how it was
reached ("an early illustration declared that all dogs bark or none do");
"Consequences awaiting proof", statement 4; `lean/SPEC.md`, statement B4.

`lean/SPEC.md` asks for B4 in a small frame, and `Abstract/Change.lean` gives
it there. This file gives the same thing in L1, with dogs.
-/
import MeaningTheory.Examples.Luna

namespace MeaningTheory

namespace L1

namespace Examples

open Record

/-- The body "Rex belongs to dog. Rex barks. Luna belongs to dog." -/
def rexAndLuna : Set (Record String) :=
  {belongs "Rex" "dog", occurs "barks" ["Rex"], belongs "Luna" "dog"}

/-- The named assumption `every dog barks .` No record of the body states it. -/
def everyDogBarks : Set (Record String) :=
  {everyOccurs "dog" "barks" []}

/-- The record `not Luna barks .` -/
def lunaDoesNotBark : Record String := notOccurs "barks" ["Luna"]

/-- In the default space "Luna barks" is independent of the body. -/
theorem luna_barks_independent_without_assumption :
    (frame String).Independent (defaultSpace String) rexAndLuna (occurs "barks" ["Luna"]) := by
  refine independent_default_of rexAndLuna _ oneMember lunaSilent ?_ ?_ ?_ ?_
  · simp [Frame.Fits, rexAndLuna, F1_R1_belongs, F1_R2_occurs]
  · rw [F1_R2_occurs]
    simp
  · simp [Frame.Fits, rexAndLuna, F1_R1_belongs, F1_R2_occurs]
  · rw [F1_R2_occurs]
    simp

/-- Under the assumption that every dog barks, "Luna barks" is derivable. -/
theorem luna_barks_derivable_under_assumption :
    (frame String).Derivable (assumedSpace everyDogBarks) rexAndLuna
      (occurs "barks" ["Luna"]) := by
  intro M hM hfit
  have hlaw : (everyOccurs "dog" "barks" []).HoldsIn M :=
    hM (everyOccurs "dog" "barks" []) (by simp [everyDogBarks])
  have hluna : (belongs "Luna" "dog").HoldsIn M :=
    hfit (belongs "Luna" "dog") (by simp [rexAndLuna])
  rw [F1_R4_everyOccurs] at hlaw
  rw [F1_R1_belongs] at hluna
  rw [frame_itemHolds, F1_R2_occurs]
  exact hlaw _ hluna

/-- The body agrees in the assumed space: the structure with one member fits
the body and the assumption. -/
theorem rexAndLuna_agrees_under_assumption :
    (frame String).Agrees (assumedSpace everyDogBarks) rexAndLuna := by
  refine ⟨oneMember, ?_, ?_⟩
  · simp [Frame.Fits, everyDogBarks, F1_R4_everyOccurs]
  · simp [Frame.Fits, rexAndLuna, F1_R1_belongs, F1_R2_occurs]

/-- After the record "not Luna barks" is added, the body still agrees in the
default space. -/
theorem enlarged_body_agrees_in_default_space :
    (frame String).Agrees (defaultSpace String) (insert lunaDoesNotBark rexAndLuna) := by
  refine ⟨lunaSilent, mem_defaultSpace _, ?_⟩
  simp [Frame.Fits, rexAndLuna, lunaDoesNotBark, F1_R1_belongs, F1_R2_occurs,
    F1_R3_notOccurs]

/-- After the record "not Luna barks" is added, the body no longer agrees in
the assumed space. The records have ruled the assumption out. -/
theorem enlarged_body_does_not_agree_under_assumption :
    ¬ (frame String).Agrees (assumedSpace everyDogBarks)
      (insert lunaDoesNotBark rexAndLuna) := by
  rintro ⟨M, hM, hfit⟩
  have hlaw : (everyOccurs "dog" "barks" []).HoldsIn M :=
    hM (everyOccurs "dog" "barks" []) (by simp [everyDogBarks])
  have hluna : (belongs "Luna" "dog").HoldsIn M :=
    hfit (belongs "Luna" "dog") (by simp [rexAndLuna])
  have hnot : lunaDoesNotBark.HoldsIn M := hfit lunaDoesNotBark (by simp)
  rw [F1_R4_everyOccurs] at hlaw
  rw [F1_R1_belongs] at hluna
  unfold lunaDoesNotBark at hnot
  rw [F1_R3_notOccurs] at hnot
  exact hnot (hlaw _ hluna)

/-- **B4 in L1.** Under the named assumption that every dog barks, "Luna
barks" is derivable and the body agrees. After the one record "not Luna barks"
is added, the body agrees in the default space but not in the assumed one. -/
theorem B4_in_L1 :
    (frame String).Narrower (assumedSpace everyDogBarks) (defaultSpace String) ∧
      (frame String).Derivable (assumedSpace everyDogBarks) rexAndLuna
        (occurs "barks" ["Luna"]) ∧
      (frame String).Agrees (assumedSpace everyDogBarks) rexAndLuna ∧
      (frame String).Agrees (defaultSpace String) (insert lunaDoesNotBark rexAndLuna) ∧
      ¬ (frame String).Agrees (assumedSpace everyDogBarks)
        (insert lunaDoesNotBark rexAndLuna) :=
  ⟨assumedSpace_narrower _, luna_barks_derivable_under_assumption,
    rexAndLuna_agrees_under_assumption, enlarged_body_agrees_in_default_space,
    enlarged_body_does_not_agree_under_assumption⟩

end Examples

end L1

end MeaningTheory
