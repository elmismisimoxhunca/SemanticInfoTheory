/-
A checked example for the report, on clause 6.3.

Clause 6.3 says that where the records do not tell elements apart, they do not
settle their number "unless they state it". A number record is one way to
state it. This file shows another: a rule that speaks of sameness. So G3 does
need its hypothesis that every record of the body is plain.

Sources: `meaning_theory/RULINGS.md`, clause 6.3; `lean/SPEC.md`, statement G3.
-/
import MeaningTheory.L1.Counting

namespace MeaningTheory

namespace L1

namespace Examples

open Record

/-- `if ?x belongs to dog and ?y belongs to dog then ?x is the same as ?y .`
Any two members that belong to dog are the same member. -/
def oneDogOnly : Record String :=
  rule [.atom (.belongs (.var 0) (.tok "dog")), .atom (.belongs (.var 1) (.tok "dog"))]
    [.atom (.same (.var 0) (.var 1))]

/-- The rule above read in a structure (form R7): any two members that belong
to what `dog` stands for are the same member. -/
theorem oneDogOnly_holdsIn (M : Structure String) :
    oneDogOnly.HoldsIn M ↔
      ∀ x y : M.Member, M.belongs x (M.standsFor "dog") → M.belongs y (M.standsFor "dog") →
        x = y := by
  unfold oneDogOnly
  rw [F1_R7_rule]
  constructor
  · intro h x y hx hy
    obtain ⟨l, hl, hlh⟩ := h (fun n => if n = 0 then x else y) (by
      intro a ha
      rcases List.mem_cons.mp ha with rfl | ha
      · exact hx
      · rcases List.mem_cons.mp ha with rfl | ha
        · exact hy
        · exact absurd ha List.not_mem_nil)
    rcases List.mem_cons.mp hl with rfl | hl
    · exact hlh
    · exact absurd hl List.not_mem_nil
  · intro h v hall
    refine ⟨_, List.mem_cons_self, ?_⟩
    exact h (v 0) (v 1) (hall _ List.mem_cons_self)
      (hall _ (List.mem_cons_of_mem _ List.mem_cons_self))

/-- The rule is a clause, and it is not plain: it has a sameness atom. -/
theorem oneDogOnly_not_plain : ¬ oneDogOnly.IsPlain := by
  simp [oneDogOnly, rule, Record.IsPlain, Literal.IsPlain, Atom.IsPlain]

/-- Clause 6.3, "unless they state it". From the body that holds this one
rule, "at most 1 member belongs to dog" is derivable. The body has no number
record. So a rule with sameness can bound a number from above, and G3 needs
its hypothesis that the records are plain. -/
theorem a_rule_with_sameness_bounds_number :
    (frame String).Derivable (defaultSpace String) {oneDogOnly} (atMost 1 "dog") := by
  rw [derivable_default_iff]
  intro M hM
  have hr : oneDogOnly.HoldsIn M := hM oneDogOnly (by simp)
  rw [oneDogOnly_holdsIn] at hr
  rw [F1_R6_atMost]
  intro s hs
  exact Finset.card_le_one.mpr (fun a ha b hb => hr a b (hs a ha) (hs b hb))

end Examples

end L1

end MeaningTheory
