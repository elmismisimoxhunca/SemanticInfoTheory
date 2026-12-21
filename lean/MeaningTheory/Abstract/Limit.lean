/-
The abstract layer, part four: the limit.

Sources: `meaning_theory/RULINGS.md`, clauses 5.1 and 5.3; `lean/SPEC.md`,
statements D1 and D2.
-/
import MeaningTheory.Abstract.Status

namespace MeaningTheory

universe u v w

/-- An answer, yes or no, that a rule gives about an item. -/
inductive Answer : Type
  /-- The rule says the item holds. -/
  | yes
  /-- The rule says the item fails. -/
  | no

namespace Frame

variable {F : Frame.{u, v, w}} {S : F.Space} {B : F.Body} {i : F.Item}

/-- **D1. Nothing independent can be obtained with a guarantee** (clause 5.1,
first sentence). Let an item be independent of a body in a space. Then for
every rule that assigns, to each body, an answer yes or no, there is a
structure of the space that fits the body and in which the rule's answer for
this body is wrong about the item: the answer is yes and the item fails, or
the answer is no and the item holds.

The rule is a function whose only argument is a body. So its answer depends on
nothing but the body, and statement D2 of `lean/SPEC.md` is this statement. -/
theorem D1_nothing_independent_with_a_guarantee (h : F.Independent S B i)
    (rule : F.Body → Answer) :
    ∃ M ∈ S, F.Fits M B ∧
      ((rule B = Answer.yes ∧ ¬ F.itemHolds i M) ∨
        (rule B = Answer.no ∧ F.itemHolds i M)) := by
  obtain ⟨⟨M₁, hM₁, hfit₁, hi₁⟩, ⟨M₂, hM₂, hfit₂, hi₂⟩⟩ := h
  cases hrule : rule B with
  | yes => exact ⟨M₂, hM₂, hfit₂, Or.inl ⟨rfl, hi₂⟩⟩
  | no => exact ⟨M₁, hM₁, hfit₁, Or.inr ⟨rfl, hi₁⟩⟩

/-- A companion to D1, for a rule that is placed in a structure. The rule is
handed a structure as well as a body, but its answer for this body is the same
whatever structure it is handed. Then there is a structure of the space that
fits the body in which that answer is wrong about the item. -/
theorem limit_for_rule_placed_in_a_structure (h : F.Independent S B i)
    (rule : F.Structure → F.Body → Answer)
    (honly : ∀ M M' : F.Structure, rule M B = rule M' B) :
    ∃ M ∈ S, F.Fits M B ∧
      ((rule M B = Answer.yes ∧ ¬ F.itemHolds i M) ∨
        (rule M B = Answer.no ∧ F.itemHolds i M)) := by
  obtain ⟨⟨M₁, hM₁, hfit₁, hi₁⟩, ⟨M₂, hM₂, hfit₂, hi₂⟩⟩ := h
  cases hrule : rule M₁ B with
  | yes =>
    refine ⟨M₂, hM₂, hfit₂, Or.inl ⟨?_, hi₂⟩⟩
    rw [honly M₂ M₁, hrule]
  | no => exact ⟨M₁, hM₁, hfit₁, Or.inr ⟨hrule, hi₁⟩⟩

/-- An answer comes **with a guarantee**, for an item, a body and a space,
when it is right in every structure of the space that fits the body: the
answer is yes exactly when the item holds there. A local notion, used only in
the two companions below. -/
def Guaranteed (F : Frame.{u, v, w}) (S : F.Space) (B : F.Body) (i : F.Item)
    (a : Answer) : Prop :=
  ∀ M ∈ S, F.Fits M B → (a = Answer.yes ↔ F.itemHolds i M)

/-- An answer with a guarantee exists exactly when the item is settled. -/
theorem guaranteed_answer_exists_iff_settled :
    (∃ a, F.Guaranteed S B i a) ↔ F.Settled S B i := by
  constructor
  · rintro ⟨a, ha⟩
    cases a with
    | yes => exact Or.inl fun M hM hfit => (ha M hM hfit).mp rfl
    | no =>
      refine Or.inr fun M hM hfit hi => ?_
      exact Answer.noConfusion ((ha M hM hfit).mpr hi)
  · rintro (hd | he)
    · exact ⟨Answer.yes, fun M hM hfit => ⟨fun _ => hd M hM hfit, fun _ => rfl⟩⟩
    · refine ⟨Answer.no, fun M hM hfit => ⟨fun h => ?_, fun hi => ?_⟩⟩
      · exact Answer.noConfusion h
      · exact absurd hi (he M hM hfit)

/-- **The limit is exact.** An item is independent exactly when no answer
about it comes with a guarantee. -/
theorem independent_iff_no_guaranteed_answer :
    F.Independent S B i ↔ ¬ ∃ a, F.Guaranteed S B i a := by
  rw [guaranteed_answer_exists_iff_settled, independent_iff_not_settled]
  unfold Settled
  tauto

end Frame

end MeaningTheory
