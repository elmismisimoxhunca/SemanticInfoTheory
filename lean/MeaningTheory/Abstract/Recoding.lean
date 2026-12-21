/-
The abstract layer, part five: recodings and symmetries of frames.

Sources: `meaning_theory/RULINGS.md`, clauses 4.2 and 5.2; `lean/SPEC.md`,
section 5.1 and statements E1 to E3.
-/
import MeaningTheory.Abstract.Conflict
import Mathlib.Logic.Equiv.Set

namespace MeaningTheory

universe u v w u' v' w'

/-- **Recoding of frames** (clause 4.2). One-to-one correspondences between
the records, the items and the structures of two frames, under which a record
or an item holds in a structure exactly when its counterpart holds in the
counterpart structure. -/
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

namespace Recoding

variable {F : Frame.{u, v, w}} {G : Frame.{u', v', w'}} (ρ : Recoding F G)

/-- A recoding read backwards is a recoding. -/
def symm : Recoding G F where
  recMap := ρ.recMap.symm
  itemMap := ρ.itemMap.symm
  strMap := ρ.strMap.symm
  recHolds_iff r M := by
    have h := ρ.recHolds_iff (ρ.recMap.symm r) (ρ.strMap.symm M)
    simp only [Equiv.apply_symm_apply] at h
    exact h.symm
  itemHolds_iff i M := by
    have h := ρ.itemHolds_iff (ρ.itemMap.symm i) (ρ.strMap.symm M)
    simp only [Equiv.apply_symm_apply] at h
    exact h.symm

/-- A structure fits a body exactly when its counterpart fits the counterpart
body. -/
theorem fits_iff (M : F.Structure) (B : F.Body) :
    G.Fits (ρ.strMap M) (ρ.recMap '' B) ↔ F.Fits M B := by
  constructor
  · intro h r hr
    exact (ρ.recHolds_iff r M).mp (h _ (Set.mem_image_of_mem _ hr))
  · rintro h _ ⟨r, hr, rfl⟩
    exact (ρ.recHolds_iff r M).mpr (h r hr)

/-- A body agrees in a space exactly when its counterpart agrees in the
counterpart space. -/
theorem agrees_iff (S : F.Space) (B : F.Body) :
    G.Agrees (ρ.strMap '' S) (ρ.recMap '' B) ↔ F.Agrees S B := by
  constructor
  · rintro ⟨_, ⟨M, hM, rfl⟩, hfit⟩
    exact ⟨M, hM, (ρ.fits_iff M B).mp hfit⟩
  · rintro ⟨M, hM, hfit⟩
    exact ⟨ρ.strMap M, Set.mem_image_of_mem _ hM, (ρ.fits_iff M B).mpr hfit⟩

/-- An item is derivable exactly when its counterpart is derivable from the
counterpart body in the counterpart space. -/
theorem derivable_iff (S : F.Space) (B : F.Body) (i : F.Item) :
    G.Derivable (ρ.strMap '' S) (ρ.recMap '' B) (ρ.itemMap i) ↔ F.Derivable S B i := by
  constructor
  · intro h M hM hfit
    exact (ρ.itemHolds_iff i M).mp
      (h _ (Set.mem_image_of_mem _ hM) ((ρ.fits_iff M B).mpr hfit))
  · rintro h _ ⟨M, hM, rfl⟩ hfit
    exact (ρ.itemHolds_iff i M).mpr (h M hM ((ρ.fits_iff M B).mp hfit))

/-- An item is excluded exactly when its counterpart is excluded from the
counterpart body in the counterpart space. -/
theorem excluded_iff (S : F.Space) (B : F.Body) (i : F.Item) :
    G.Excluded (ρ.strMap '' S) (ρ.recMap '' B) (ρ.itemMap i) ↔ F.Excluded S B i := by
  constructor
  · intro h M hM hfit hi
    exact h _ (Set.mem_image_of_mem _ hM) ((ρ.fits_iff M B).mpr hfit)
      ((ρ.itemHolds_iff i M).mpr hi)
  · rintro h _ ⟨M, hM, rfl⟩ hfit hi
    exact h M hM ((ρ.fits_iff M B).mp hfit) ((ρ.itemHolds_iff i M).mp hi)

/-- An item is independent exactly when its counterpart is independent of the
counterpart body in the counterpart space. -/
theorem independent_iff (S : F.Space) (B : F.Body) (i : F.Item) :
    G.Independent (ρ.strMap '' S) (ρ.recMap '' B) (ρ.itemMap i) ↔
      F.Independent S B i := by
  rw [Frame.independent_iff_not_settled, Frame.independent_iff_not_settled,
    ρ.derivable_iff, ρ.excluded_iff]

/-- **E1. Recoding preserves statuses** (clause 4.2, first sentence). Under a
recoding of frames that maps one space onto another, an item is derivable,
excluded or independent of a body exactly when its counterpart is so of the
counterpart body. -/
theorem E1_recoding_preserves_statuses {S : F.Space} {T : G.Space}
    (hST : ρ.strMap '' S = T) (B : F.Body) (i : F.Item) :
    (G.Derivable T (ρ.recMap '' B) (ρ.itemMap i) ↔ F.Derivable S B i) ∧
      (G.Excluded T (ρ.recMap '' B) (ρ.itemMap i) ↔ F.Excluded S B i) ∧
      (G.Independent T (ρ.recMap '' B) (ρ.itemMap i) ↔ F.Independent S B i) := by
  subst hST
  exact ⟨ρ.derivable_iff S B i, ρ.excluded_iff S B i, ρ.independent_iff S B i⟩

/-! ### E2. Largest agreeing sets and the statuses under conflict -/

/-- A set of records is a largest agreeing set of a body exactly when its
counterpart is a largest agreeing set of the counterpart body. -/
theorem largestAgreeing_iff (S : F.Space) (B A : F.Body) :
    G.LargestAgreeing (ρ.strMap '' S) (ρ.recMap '' B) (ρ.recMap '' A) ↔
      F.LargestAgreeing S B A := by
  have hinj := ρ.recMap.injective
  constructor
  · rintro ⟨hAB, hag, hmax⟩
    refine ⟨(Set.image_subset_image_iff hinj).mp hAB, (ρ.agrees_iff S A).mp hag, ?_⟩
    intro A' hAA' hA'B hA'ag
    apply hinj.image_injective
    exact hmax (ρ.recMap '' A') (Set.image_mono hAA') (Set.image_mono hA'B)
      ((ρ.agrees_iff S A').mpr hA'ag)
  · rintro ⟨hAB, hag, hmax⟩
    refine ⟨Set.image_mono hAB, (ρ.agrees_iff S A).mpr hag, ?_⟩
    intro A' hAA' hA'B hA'ag
    have himg : ρ.recMap '' (ρ.recMap ⁻¹' A') = A' :=
      Set.image_preimage_eq A' ρ.recMap.surjective
    have h1 : A ⊆ ρ.recMap ⁻¹' A' := fun r hr => hAA' (Set.mem_image_of_mem _ hr)
    have h2 : ρ.recMap ⁻¹' A' ⊆ B := by
      intro r hr
      obtain ⟨r', hr', hrr'⟩ := hA'B hr
      rw [← hinj hrr']
      exact hr'
    have h3 : F.Agrees S (ρ.recMap ⁻¹' A') := by
      rw [← ρ.agrees_iff, himg]
      exact hA'ag
    rw [← himg, hmax _ h1 h2 h3]

/-- Every largest agreeing set of the counterpart body is the counterpart of a
largest agreeing set of the body. -/
theorem largestAgreeing_image_iff (S : F.Space) (B : F.Body) (A' : G.Body) :
    G.LargestAgreeing (ρ.strMap '' S) (ρ.recMap '' B) A' ↔
      ∃ A, F.LargestAgreeing S B A ∧ ρ.recMap '' A = A' := by
  constructor
  · intro h
    have himg : ρ.recMap '' (ρ.recMap ⁻¹' A') = A' :=
      Set.image_preimage_eq A' ρ.recMap.surjective
    refine ⟨ρ.recMap ⁻¹' A', ?_, himg⟩
    rw [← ρ.largestAgreeing_iff, himg]
    exact h
  · rintro ⟨A, hA, rfl⟩
    exact (ρ.largestAgreeing_iff S B A).mpr hA

/-- Derivable under conflict is preserved by a recoding. -/
theorem derivableUnderConflict_iff (S : F.Space) (B : F.Body) (i : F.Item) :
    G.DerivableUnderConflict (ρ.strMap '' S) (ρ.recMap '' B) (ρ.itemMap i) ↔
      F.DerivableUnderConflict S B i := by
  constructor
  · intro h A hA
    exact (ρ.derivable_iff S A i).mp (h _ ((ρ.largestAgreeing_iff S B A).mpr hA))
  · intro h A' hA'
    obtain ⟨A, hA, rfl⟩ := (ρ.largestAgreeing_image_iff S B A').mp hA'
    exact (ρ.derivable_iff S A i).mpr (h A hA)

/-- Excluded under conflict is preserved by a recoding. -/
theorem excludedUnderConflict_iff (S : F.Space) (B : F.Body) (i : F.Item) :
    G.ExcludedUnderConflict (ρ.strMap '' S) (ρ.recMap '' B) (ρ.itemMap i) ↔
      F.ExcludedUnderConflict S B i := by
  constructor
  · intro h A hA
    exact (ρ.excluded_iff S A i).mp (h _ ((ρ.largestAgreeing_iff S B A).mpr hA))
  · intro h A' hA'
    obtain ⟨A, hA, rfl⟩ := (ρ.largestAgreeing_image_iff S B A').mp hA'
    exact (ρ.excluded_iff S A i).mpr (h A hA)

/-- Independent under conflict is preserved by a recoding. -/
theorem independentUnderConflict_iff (S : F.Space) (B : F.Body) (i : F.Item) :
    G.IndependentUnderConflict (ρ.strMap '' S) (ρ.recMap '' B) (ρ.itemMap i) ↔
      F.IndependentUnderConflict S B i := by
  unfold Frame.IndependentUnderConflict
  rw [ρ.derivableUnderConflict_iff, ρ.excludedUnderConflict_iff]

/-- **E2. Recoding preserves largest agreeing sets and the statuses under
conflict** (clauses 4.2 and 1.9). Under a recoding of frames that maps one
space onto another: a set of records is a largest agreeing set of a body
exactly when its counterpart is one of the counterpart body; every largest
agreeing set of the counterpart body arises so; and an item is derivable,
excluded or independent under conflict exactly when its counterpart is. -/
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
          F.IndependentUnderConflict S B i) := by
  subst hST
  exact ⟨ρ.largestAgreeing_iff S B, ρ.largestAgreeing_image_iff S B,
    fun i => ⟨ρ.derivableUnderConflict_iff S B i, ρ.excludedUnderConflict_iff S B i,
      ρ.independentUnderConflict_iff S B i⟩⟩

end Recoding

/-! ### Symmetries -/

/-- **Symmetry of a body in a space** (clauses 4.2 and 5.2). A recoding of a
frame onto itself that maps the body onto itself and the space onto itself. -/
def Recoding.IsSymmetry {F : Frame.{u, v, w}} (ρ : Recoding F F) (S : F.Space)
    (B : F.Body) : Prop :=
  ρ.recMap '' B = B ∧ ρ.strMap '' S = S

namespace Recoding

variable {F : Frame.{u, v, w}} {S : F.Space} {B : F.Body} {i j : F.Item}

/-- A symmetry read backwards is a symmetry. -/
theorem IsSymmetry.symm {ρ : Recoding F F} (h : ρ.IsSymmetry S B) :
    ρ.symm.IsSymmetry S B := by
  constructor
  · have h1 : ρ.recMap.symm '' (ρ.recMap '' B) = B := ρ.recMap.symm_image_image B
    rw [h.1] at h1
    exact h1
  · have h2 : ρ.strMap.symm '' (ρ.strMap '' S) = S := ρ.strMap.symm_image_image S
    rw [h.2] at h2
    exact h2

/-- **E3. A symmetry preserves statuses** (clauses 4.2 and 5.2). If a symmetry
of a body in a space maps one item to another, the two items have the same
status: each of the three statuses holds of the one exactly when it holds of
the other. -/
theorem E3_symmetry_preserves_statuses (ρ : Recoding F F) (hsym : ρ.IsSymmetry S B)
    (hij : ρ.itemMap i = j) :
    (F.Derivable S B i ↔ F.Derivable S B j) ∧
      (F.Excluded S B i ↔ F.Excluded S B j) ∧
      (F.Independent S B i ↔ F.Independent S B j) := by
  subst hij
  have hd := ρ.derivable_iff S B i
  have he := ρ.excluded_iff S B i
  have hi := ρ.independent_iff S B i
  rw [hsym.1, hsym.2] at hd he hi
  exact ⟨hd.symm, he.symm, hi.symm⟩

/-- The companion to E3 for the statuses under conflict. -/
theorem E3_symmetry_preserves_statuses_under_conflict (ρ : Recoding F F)
    (hsym : ρ.IsSymmetry S B) (hij : ρ.itemMap i = j) :
    (F.DerivableUnderConflict S B i ↔ F.DerivableUnderConflict S B j) ∧
      (F.ExcludedUnderConflict S B i ↔ F.ExcludedUnderConflict S B j) ∧
      (F.IndependentUnderConflict S B i ↔ F.IndependentUnderConflict S B j) := by
  subst hij
  have hd := ρ.derivableUnderConflict_iff S B i
  have he := ρ.excludedUnderConflict_iff S B i
  have hi := ρ.independentUnderConflict_iff S B i
  rw [hsym.1, hsym.2] at hd he hi
  exact ⟨hd.symm, he.symm, hi.symm⟩

end Recoding

end MeaningTheory
