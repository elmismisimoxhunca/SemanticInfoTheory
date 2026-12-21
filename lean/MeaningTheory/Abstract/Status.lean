/-
The abstract layer, part one: frames, fitting, agreement and the three statuses.

Sources: `meaning_theory/RULINGS.md`, clauses 1.2, 1.3, 1.5, 1.9, 5.1 and 8.1,
and `lean/SPEC.md`, section 5.1 and statements A1 to A3.

Nothing in this file says what a record looks like. It speaks only of
structures, of what holds in them, and of sets of each.
-/
import Mathlib.Data.Set.Insert
import Mathlib.Tactic.Tauto
import Mathlib.Tactic.Push

namespace MeaningTheory

universe u v w

/-- A **frame** (`lean/SPEC.md`, section 5.1). It consists of a type of
structures, a type of records, a type of items, a relation "this record holds
in this structure" and a relation "this item holds in this structure".
An item that does not hold in a structure is said to fail in it. -/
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

namespace Frame

variable (F : Frame.{u, v, w})

/-- A **body** is a set of records (`lean/SPEC.md`, section 5.1). -/
abbrev Body : Type v := Set F.Record

/-- A **space** is a set of structures (clause 1.2). -/
abbrev Space : Type u := Set F.Structure

/-- **Fits** (clause 1.2). A structure fits a body when every record of the
body holds in it. -/
def Fits (M : F.Structure) (B : F.Body) : Prop :=
  ∀ r ∈ B, F.recHolds r M

/-- **Agreeing** (clause 1.9). A body agrees in a space when some structure of
the space fits it. -/
def Agrees (S : F.Space) (B : F.Body) : Prop :=
  ∃ M ∈ S, F.Fits M B

/-- **Derivable** (clause 1.3). The item holds in every structure of the space
that fits the body. -/
def Derivable (S : F.Space) (B : F.Body) (i : F.Item) : Prop :=
  ∀ M ∈ S, F.Fits M B → F.itemHolds i M

/-- **Excluded** (clause 1.3). The item fails in every structure of the space
that fits the body. -/
def Excluded (S : F.Space) (B : F.Body) (i : F.Item) : Prop :=
  ∀ M ∈ S, F.Fits M B → ¬ F.itemHolds i M

/-- **Independent** (clause 1.3). The item holds in some structure of the space
that fits the body, and fails in another. -/
def Independent (S : F.Space) (B : F.Body) (i : F.Item) : Prop :=
  (∃ M ∈ S, F.Fits M B ∧ F.itemHolds i M) ∧ (∃ M ∈ S, F.Fits M B ∧ ¬ F.itemHolds i M)

/-- **Settled** (clause 8.1). Derivable or excluded. -/
def Settled (S : F.Space) (B : F.Body) (i : F.Item) : Prop :=
  F.Derivable S B i ∨ F.Excluded S B i

/-- **Narrower space** (clause 1.5). A space contained in another.
An assumption is a narrower space. -/
def Narrower (S' S : F.Space) : Prop :=
  S' ⊆ S

/-- **States** (clause 5.1). A record states an item when, in every structure,
the item holds whenever the record does. -/
def States (r : F.Record) (i : F.Item) : Prop :=
  ∀ M, F.recHolds r M → F.itemHolds i M

end Frame

/-- Exactly one of three statements holds. A helper for stating A1 and C3;
it is not a notion of the theory. -/
def ExactlyOne (p q r : Prop) : Prop :=
  (p ∧ ¬ q ∧ ¬ r) ∨ (¬ p ∧ q ∧ ¬ r) ∨ (¬ p ∧ ¬ q ∧ r)

namespace Frame

variable {F : Frame.{u, v, w}} {S S' : F.Space} {B B' : F.Body} {i : F.Item}
  {r : F.Record} {M : F.Structure}

/-! ### Small lemmas on fitting and agreement -/

/-- A structure that fits a body fits every smaller body. -/
theorem Fits.mono (hBB' : B ⊆ B') (h : F.Fits M B') : F.Fits M B :=
  fun r hr => h r (hBB' hr)

/-- Every structure fits the body with no records. -/
theorem fits_empty (M : F.Structure) : F.Fits M (∅ : F.Body) :=
  fun _ hr => absurd hr (Set.notMem_empty _)

/-- A structure fits a body with one more record exactly when that record
holds in it and it fits the body. -/
theorem fits_insert : F.Fits M (insert r B) ↔ F.recHolds r M ∧ F.Fits M B := by
  constructor
  · intro h
    exact ⟨h r (Set.mem_insert r B), fun r' hr' => h r' (Set.mem_insert_of_mem r hr')⟩
  · rintro ⟨hr, hB⟩ r' hr'
    rcases Set.mem_insert_iff.mp hr' with rfl | h
    · exact hr
    · exact hB r' h

/-- A structure fits the union of two bodies exactly when it fits each. -/
theorem fits_union : F.Fits M (B ∪ B') ↔ F.Fits M B ∧ F.Fits M B' := by
  constructor
  · intro h
    exact ⟨h.mono Set.subset_union_left, h.mono Set.subset_union_right⟩
  · rintro ⟨h, h'⟩ r hr
    rcases hr with hr | hr
    · exact h r hr
    · exact h' r hr

/-- If a body agrees in a space, every smaller body agrees in it. -/
theorem Agrees.mono_body (hBB' : B ⊆ B') (h : F.Agrees S B') : F.Agrees S B := by
  obtain ⟨M, hM, hfit⟩ := h
  exact ⟨M, hM, hfit.mono hBB'⟩

/-- If a body agrees in a space, it agrees in every wider space. -/
theorem Agrees.mono_space (hSS' : S' ⊆ S) (h : F.Agrees S' B) : F.Agrees S B := by
  obtain ⟨M, hM, hfit⟩ := h
  exact ⟨M, hSS' hM, hfit⟩

/-- The body with no records agrees in every space that has a structure. -/
theorem agrees_empty (hS : S.Nonempty) : F.Agrees S (∅ : F.Body) := by
  obtain ⟨M, hM⟩ := hS
  exact ⟨M, hM, F.fits_empty M⟩

/-- A space in which some body agrees has a structure. -/
theorem Agrees.nonempty (h : F.Agrees S B) : S.Nonempty := by
  obtain ⟨M, hM, _⟩ := h
  exact ⟨M, hM⟩

/-! ### The three statuses -/

/-- An item is independent exactly when it is neither derivable nor excluded.
This needs no agreement. -/
theorem independent_iff_not_settled :
    F.Independent S B i ↔ ¬ F.Derivable S B i ∧ ¬ F.Excluded S B i := by
  unfold Independent Derivable Excluded
  constructor
  · rintro ⟨⟨M₁, hM₁, hfit₁, hi₁⟩, ⟨M₂, hM₂, hfit₂, hi₂⟩⟩
    exact ⟨fun h => hi₂ (h M₂ hM₂ hfit₂), fun h => h M₁ hM₁ hfit₁ hi₁⟩
  · rintro ⟨hd, he⟩
    push Not at hd he
    obtain ⟨M₂, hM₂, hfit₂, hi₂⟩ := hd
    obtain ⟨M₁, hM₁, hfit₁, hi₁⟩ := he
    exact ⟨⟨M₁, hM₁, hfit₁, hi₁⟩, ⟨M₂, hM₂, hfit₂, hi₂⟩⟩

/-- An independent item is not derivable. -/
theorem Independent.not_derivable (h : F.Independent S B i) : ¬ F.Derivable S B i :=
  (independent_iff_not_settled.mp h).1

/-- An independent item is not excluded. -/
theorem Independent.not_excluded (h : F.Independent S B i) : ¬ F.Excluded S B i :=
  (independent_iff_not_settled.mp h).2

/-- An independent item is not settled. -/
theorem Independent.not_settled (h : F.Independent S B i) : ¬ F.Settled S B i := by
  rintro (hd | he)
  · exact h.not_derivable hd
  · exact h.not_excluded he

/-- If an item is independent of a body in a space, the body agrees in it. -/
theorem Independent.agrees (h : F.Independent S B i) : F.Agrees S B := by
  obtain ⟨⟨M, hM, hfit, _⟩, _⟩ := h
  exact ⟨M, hM, hfit⟩

/-- If a body agrees in a space, no item is both derivable and excluded. -/
theorem Agrees.not_derivable_and_excluded (h : F.Agrees S B) (i : F.Item) :
    ¬ (F.Derivable S B i ∧ F.Excluded S B i) := by
  obtain ⟨M, hM, hfit⟩ := h
  rintro ⟨hd, he⟩
  exact he M hM hfit (hd M hM hfit)

/-- **A1. One status and only one** (clause 1.3). If a body agrees in a space,
then for every item exactly one of derivable, excluded, independent holds. -/
theorem A1_one_status_and_only_one (h : F.Agrees S B) (i : F.Item) :
    ExactlyOne (F.Derivable S B i) (F.Excluded S B i) (F.Independent S B i) := by
  have hboth := h.not_derivable_and_excluded i
  have hind := independent_iff_not_settled (F := F) (S := S) (B := B) (i := i)
  unfold ExactlyOne
  tauto

/-- **A2. Without agreement the statuses collapse** (clauses 1.3 and 1.9).
If a body does not agree in a space, every item is both derivable and
excluded. This is why clause 1.9 is needed. -/
theorem A2_without_agreement_statuses_collapse (h : ¬ F.Agrees S B) (i : F.Item) :
    F.Derivable S B i ∧ F.Excluded S B i := by
  constructor
  · intro M hM hfit
    exact absurd ⟨M, hM, hfit⟩ h
  · intro M hM hfit
    exact absurd ⟨M, hM, hfit⟩ h

/-- The converse of A2, for one item: if some item is both derivable and
excluded, the body does not agree. So a body agrees exactly when no item
has both statuses, provided there is at least one item. -/
theorem not_agrees_of_derivable_of_excluded (hd : F.Derivable S B i)
    (he : F.Excluded S B i) : ¬ F.Agrees S B :=
  fun h => h.not_derivable_and_excluded i ⟨hd, he⟩

/-- **A3. A stated item is derivable** (clauses 1.3 and 5.1). If a record of
the body states an item, the item is derivable. -/
theorem A3_stated_item_is_derivable (hr : r ∈ B) (hst : F.States r i) :
    F.Derivable S B i :=
  fun M _ hfit => hst M (hfit r hr)

end Frame

end MeaningTheory
