/-
Decided case H1: the body `luna`.

Sources: `rung_one/SPEC.md`, section 9.1 (the body) and section 9.4 (number);
the first decided table under ruling 1 in `meaning_theory/RULINGS.md`;
`lean/SPEC.md`, statement H1.
-/
import MeaningTheory.L1.Semantics

namespace MeaningTheory

namespace L1

namespace Examples

open Record

/-- The body `luna` of `rung_one/SPEC.md`, section 9.1:
"Rex belongs to dog. Rex barks. Fido belongs to dog. Fido barks.
Toby belongs to dog. Toby barks. Luna belongs to dog." -/
def luna : Set (Record String) :=
  {belongs "Rex" "dog", occurs "barks" ["Rex"],
   belongs "Fido" "dog", occurs "barks" ["Fido"],
   belongs "Toby" "dog", occurs "barks" ["Toby"],
   belongs "Luna" "dog"}

/-- What it is for a structure to fit the body `luna`. -/
theorem fits_luna_iff (M : Structure String) :
    (frame String).Fits M luna ↔
      M.belongs (M.standsFor "Rex") (M.standsFor "dog") ∧
      M.rel "barks" [M.standsFor "Rex"] ∧
      M.belongs (M.standsFor "Fido") (M.standsFor "dog") ∧
      M.rel "barks" [M.standsFor "Fido"] ∧
      M.belongs (M.standsFor "Toby") (M.standsFor "dog") ∧
      M.rel "barks" [M.standsFor "Toby"] ∧
      M.belongs (M.standsFor "Luna") (M.standsFor "dog") := by
  simp [Frame.Fits, luna, F1_R1_belongs, F1_R2_occurs]

/-- A structure with one member. Every token stands for it, it belongs to
itself, and every relation holds of it. -/
abbrev oneMember : Structure String where
  Member := Unit
  nonempty := ⟨()⟩
  standsFor _ := ()
  belongs _ _ := True
  rel _ _ := True

/-- A structure with two members, `0` and `1`. `Luna` stands for `1` and every
other token for `0`. Every member belongs to every member. Only `0` barks. -/
abbrev lunaSilent : Structure String where
  Member := Fin 2
  nonempty := ⟨0⟩
  standsFor t := if t = "Luna" then 1 else 0
  belongs _ _ := True
  rel _ l := l = [0]

theorem oneMember_fits_luna : (frame String).Fits oneMember luna := by
  rw [fits_luna_iff]
  simp

theorem lunaSilent_fits_luna : (frame String).Fits lunaSilent luna := by
  rw [fits_luna_iff]
  simp [lunaSilent]

/-- **H1.** "Luna barks" is independent. -/
theorem H1_luna_barks_independent :
    (frame String).Independent (defaultSpace String) luna (occurs "barks" ["Luna"]) := by
  refine independent_default_of luna _ oneMember lunaSilent oneMember_fits_luna ?_
    lunaSilent_fits_luna ?_
  · rw [F1_R2_occurs]
    simp
  · rw [F1_R2_occurs]
    simp [lunaSilent]

/-- **H1.** "Every dog barks" is independent. -/
theorem H1_every_dog_barks_independent :
    (frame String).Independent (defaultSpace String) luna (everyOccurs "dog" "barks" []) := by
  refine independent_default_of luna _ oneMember lunaSilent oneMember_fits_luna ?_
    lunaSilent_fits_luna ?_
  · rw [F1_R4_everyOccurs]
    simp [oneMember]
  · rw [F1_R4_everyOccurs]
    intro h
    have h1 := h (1 : Fin 2) trivial
    simp [lunaSilent] at h1

/-- **H1.** "At least 1 member belongs to dog" is derivable. -/
theorem H1_at_least_one_dog_derivable :
    (frame String).Derivable (defaultSpace String) luna (atLeast 1 "dog") := by
  rw [derivable_default_iff]
  intro M hM
  rw [fits_luna_iff] at hM
  rw [F1_R6_atLeast]
  refine ⟨{M.standsFor "Rex"}, Finset.card_singleton _, ?_⟩
  intro m hm
  rw [Finset.mem_singleton.mp hm]
  exact hM.1

/-- **H1.** "At least 2 members belong to dog" is independent. -/
theorem H1_at_least_two_dogs_independent :
    (frame String).Independent (defaultSpace String) luna (atLeast 2 "dog") := by
  refine independent_default_of luna _ lunaSilent oneMember lunaSilent_fits_luna ?_
    oneMember_fits_luna ?_
  · rw [F1_R6_atLeast]
    exact ⟨{0, 1}, by decide, fun _ _ => trivial⟩
  · rw [F1_R6_atLeast]
    rintro ⟨s, hcard, -⟩
    have hle : s.card ≤ 1 := Finset.card_le_one.mpr fun a _ b _ => Subsingleton.elim a b
    omega

end Examples

end L1

end MeaningTheory
