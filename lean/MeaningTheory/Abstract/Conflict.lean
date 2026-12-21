/-
The abstract layer, part three: conflict and largest agreeing sets.

Sources: `meaning_theory/RULINGS.md`, clause 1.9 and the section "Consequences
awaiting proof", statement 3; `lean/SPEC.md`, section 5.1 and statements C1 to C5.
-/
import MeaningTheory.Abstract.Change
import Mathlib.Order.Preorder.Finite
import Mathlib.Data.Set.Finite.Powerset

namespace MeaningTheory

universe u v w

namespace Frame

variable (F : Frame.{u, v, w})

/-- **Largest agreeing set** (clause 1.9). A subset of the body that agrees in
the space, and that cannot be enlarged within the body without ceasing to
agree: every agreeing set between it and the body is the set itself. -/
def LargestAgreeing (S : F.Space) (B A : F.Body) : Prop :=
  A ⊆ B ∧ F.Agrees S A ∧ ∀ A' : F.Body, A ⊆ A' → A' ⊆ B → F.Agrees S A' → A' = A

/-- **Derivable under conflict** (clause 1.9). Derivable from every largest
agreeing set of the body. -/
def DerivableUnderConflict (S : F.Space) (B : F.Body) (i : F.Item) : Prop :=
  ∀ A, F.LargestAgreeing S B A → F.Derivable S A i

/-- **Excluded under conflict** (clause 1.9). Excluded from every largest
agreeing set of the body. -/
def ExcludedUnderConflict (S : F.Space) (B : F.Body) (i : F.Item) : Prop :=
  ∀ A, F.LargestAgreeing S B A → F.Excluded S A i

/-- **Independent under conflict** (clause 1.9, "independent otherwise").
Neither derivable under conflict nor excluded under conflict. -/
def IndependentUnderConflict (S : F.Space) (B : F.Body) (i : F.Item) : Prop :=
  ¬ F.DerivableUnderConflict S B i ∧ ¬ F.ExcludedUnderConflict S B i

/-- The records of a body that belong to every one of its largest agreeing
sets. These are the records the conflict does not touch. A local notion,
needed to state C5. -/
def commonRecords (S : F.Space) (B : F.Body) : F.Body :=
  {r | r ∈ B ∧ ∀ A, F.LargestAgreeing S B A → r ∈ A}

variable {F} {S : F.Space} {B B' A : F.Body} {i : F.Item}

/-! ### Other ways of saying "largest agreeing set" -/

/-- A largest agreeing set is a greatest element, in Mathlib's sense, among
the agreeing subsets of the body. -/
theorem largestAgreeing_iff_maximal :
    F.LargestAgreeing S B A ↔ Maximal (fun X : F.Body => X ⊆ B ∧ F.Agrees S X) A := by
  unfold LargestAgreeing Maximal
  constructor
  · rintro ⟨hAB, hag, hmax⟩
    refine ⟨⟨hAB, hag⟩, ?_⟩
    rintro X ⟨hXB, hXag⟩ hAX
    exact (hmax X hAX hXB hXag).le
  · rintro ⟨⟨hAB, hag⟩, hmax⟩
    refine ⟨hAB, hag, ?_⟩
    intro A' hAA' hA'B hA'ag
    exact Set.Subset.antisymm (hmax ⟨hA'B, hA'ag⟩ hAA') hAA'

/-- The wording of `rung_one/SPEC.md`, section 6.4: a largest agreeing set is
an agreeing subset of the body to which no further record of the body can be
added without losing agreement. It says the same as the definition above. -/
theorem largestAgreeing_iff_no_record_can_be_added :
    F.LargestAgreeing S B A ↔
      A ⊆ B ∧ F.Agrees S A ∧ ∀ r ∈ B, r ∉ A → ¬ F.Agrees S (insert r A) := by
  constructor
  · rintro ⟨hAB, hag, hmax⟩
    refine ⟨hAB, hag, ?_⟩
    intro r hrB hrA hins
    have h := hmax (insert r A) (Set.subset_insert r A) (Set.insert_subset hrB hAB) hins
    exact hrA (h ▸ Set.mem_insert r A)
  · rintro ⟨hAB, hag, hadd⟩
    refine ⟨hAB, hag, ?_⟩
    intro A' hAA' hA'B hA'ag
    refine Set.Subset.antisymm ?_ hAA'
    intro r hrA'
    by_contra hrA
    exact hadd r (hA'B hrA') hrA (hA'ag.mono_body (Set.insert_subset hrA' hAA'))

/-- A largest agreeing set is contained in the body. -/
theorem LargestAgreeing.subset (h : F.LargestAgreeing S B A) : A ⊆ B := h.1

/-- A largest agreeing set agrees. -/
theorem LargestAgreeing.agrees (h : F.LargestAgreeing S B A) : F.Agrees S A := h.2.1

/-- If a body does not agree but agrees once one of its records is left out,
then what is left is a largest agreeing set. -/
theorem largestAgreeing_diff_singleton {r : F.Record} (hB : ¬ F.Agrees S B)
    (hag : F.Agrees S (B \ {r})) : F.LargestAgreeing S B (B \ {r}) := by
  refine ⟨Set.sdiff_subset, hag, ?_⟩
  intro A' hAA' hA'B hA'ag
  refine Set.Subset.antisymm ?_ hAA'
  intro x hx
  refine ⟨hA'B hx, ?_⟩
  intro hxr
  have hxr' : x = r := hxr
  apply hB
  refine hA'ag.mono_body ?_
  intro y hy
  by_cases hyr : y = r
  · rw [hyr, ← hxr']
    exact hx
  · exact hAA' ⟨hy, hyr⟩

/-! ### C1. Largest agreeing sets exist -/

/-- **C1, first part** (clause 1.9). Every agreeing subset of a finite body is
contained in a largest agreeing set of that body. -/
theorem C1_agreeing_subset_in_largest_agreeing (hB : B.Finite) (hAB : A ⊆ B)
    (hA : F.Agrees S A) : ∃ A', A ⊆ A' ∧ F.LargestAgreeing S B A' := by
  have hfin : {X : F.Body | X ⊆ B ∧ F.Agrees S X}.Finite :=
    hB.finite_subsets.subset (fun X hX => hX.1)
  obtain ⟨A', hAA', hmax⟩ := hfin.exists_le_maximal (a := A) ⟨hAB, hA⟩
  exact ⟨A', hAA', largestAgreeing_iff_maximal.mpr hmax⟩

/-- **C1, second part.** A finite body has at least one largest agreeing set,
in every space that has a structure. -/
theorem C1_largest_agreeing_exists (hB : B.Finite) (hS : S.Nonempty) :
    ∃ A, F.LargestAgreeing S B A := by
  obtain ⟨A, -, hA⟩ :=
    C1_agreeing_subset_in_largest_agreeing hB (Set.empty_subset B) (agrees_empty hS)
  exact ⟨A, hA⟩

/-! ### C2. With agreement, clause 1.9 is clause 1.3 -/

/-- If a body agrees, its only largest agreeing set is itself. -/
theorem largestAgreeing_iff_eq_of_agrees (h : F.Agrees S B) :
    F.LargestAgreeing S B A ↔ A = B := by
  constructor
  · rintro ⟨hAB, -, hmax⟩
    exact (hmax B hAB Set.Subset.rfl h).symm
  · rintro rfl
    exact ⟨Set.Subset.rfl, h, fun A' hAA' hA'B _ => Set.Subset.antisymm hA'B hAA'⟩

/-- If a body agrees, derivable under conflict is derivable. -/
theorem derivableUnderConflict_iff_of_agrees (h : F.Agrees S B) :
    F.DerivableUnderConflict S B i ↔ F.Derivable S B i := by
  constructor
  · intro hd
    exact hd B ((largestAgreeing_iff_eq_of_agrees h).mpr rfl)
  · intro hd A hA
    rw [(largestAgreeing_iff_eq_of_agrees h).mp hA]
    exact hd

/-- If a body agrees, excluded under conflict is excluded. -/
theorem excludedUnderConflict_iff_of_agrees (h : F.Agrees S B) :
    F.ExcludedUnderConflict S B i ↔ F.Excluded S B i := by
  constructor
  · intro he
    exact he B ((largestAgreeing_iff_eq_of_agrees h).mpr rfl)
  · intro he A hA
    rw [(largestAgreeing_iff_eq_of_agrees h).mp hA]
    exact he

/-- If a body agrees, independent under conflict is independent. -/
theorem independentUnderConflict_iff_of_agrees (h : F.Agrees S B) :
    F.IndependentUnderConflict S B i ↔ F.Independent S B i := by
  unfold IndependentUnderConflict
  rw [derivableUnderConflict_iff_of_agrees h, excludedUnderConflict_iff_of_agrees h,
    independent_iff_not_settled]

/-- **C2. With agreement, clause 1.9 is clause 1.3.** If a body agrees, its
only largest agreeing set is itself, and the statuses under conflict coincide
with the plain statuses. -/
theorem C2_with_agreement_conflict_statuses_are_plain (h : F.Agrees S B) :
    (∀ A, F.LargestAgreeing S B A ↔ A = B) ∧
      ∀ i, (F.DerivableUnderConflict S B i ↔ F.Derivable S B i) ∧
        (F.ExcludedUnderConflict S B i ↔ F.Excluded S B i) ∧
        (F.IndependentUnderConflict S B i ↔ F.Independent S B i) :=
  ⟨fun _ => largestAgreeing_iff_eq_of_agrees h,
    fun _ => ⟨derivableUnderConflict_iff_of_agrees h,
      excludedUnderConflict_iff_of_agrees h, independentUnderConflict_iff_of_agrees h⟩⟩

/-! ### C3. One status and only one, under conflict -/

/-- **C3. One status and only one, under conflict** (clause 1.9). For a finite
body and a space that has a structure, exactly one of derivable, excluded,
independent under conflict holds. -/
theorem C3_one_status_and_only_one_under_conflict (hB : B.Finite) (hS : S.Nonempty)
    (i : F.Item) :
    ExactlyOne (F.DerivableUnderConflict S B i) (F.ExcludedUnderConflict S B i)
      (F.IndependentUnderConflict S B i) := by
  obtain ⟨A, hA⟩ := C1_largest_agreeing_exists (F := F) hB hS
  have hboth : ¬ (F.DerivableUnderConflict S B i ∧ F.ExcludedUnderConflict S B i) :=
    fun ⟨hd, he⟩ => hA.agrees.not_derivable_and_excluded i ⟨hd A hA, he A hA⟩
  unfold ExactlyOne IndependentUnderConflict
  tauto

/-! ### C4. Reopened, never reversed -/

/-- **C4. Reopened, never reversed** ("Consequences awaiting proof", statement
3). Let a body agree, and let it be contained in a larger finite body, which
may be in conflict. An item derivable from the smaller is not excluded under
conflict from the larger. An item excluded from the smaller is not derivable
under conflict from the larger. -/
theorem C4_reopened_never_reversed (hB' : B'.Finite) (hBB' : B ⊆ B')
    (hag : F.Agrees S B) (i : F.Item) :
    (F.Derivable S B i → ¬ F.ExcludedUnderConflict S B' i) ∧
      (F.Excluded S B i → ¬ F.DerivableUnderConflict S B' i) := by
  obtain ⟨A, hBA, hA⟩ := C1_agreeing_subset_in_largest_agreeing hB' hBB' hag
  constructor
  · intro hd he
    exact hA.agrees.not_derivable_and_excluded i ⟨hd.mono_body hBA, he A hA⟩
  · intro he hd
    exact hA.agrees.not_derivable_and_excluded i ⟨hd A hA, he.mono_body hBA⟩

/-- A companion to C4: when a derivable item is reopened. Under the hypotheses
of C4, an item derivable from the smaller body is independent under conflict
from the larger exactly when some largest agreeing set of the larger body does
not make it derivable. -/
theorem reopened_iff_of_derivable (hB' : B'.Finite) (hBB' : B ⊆ B')
    (hag : F.Agrees S B) (hd : F.Derivable S B i) :
    F.IndependentUnderConflict S B' i ↔
      ∃ A, F.LargestAgreeing S B' A ∧ ¬ F.Derivable S A i := by
  have hne := (C4_reopened_never_reversed hB' hBB' hag i).1 hd
  unfold IndependentUnderConflict DerivableUnderConflict
  constructor
  · rintro ⟨hnd, -⟩
    push Not at hnd
    exact hnd
  · rintro ⟨A, hA, hnd⟩
    exact ⟨fun h => hnd (h A hA), hne⟩

/-- The same for an excluded item: it is independent under conflict from the
larger body exactly when some largest agreeing set of the larger body does not
exclude it. -/
theorem reopened_iff_of_excluded (hB' : B'.Finite) (hBB' : B ⊆ B')
    (hag : F.Agrees S B) (he : F.Excluded S B i) :
    F.IndependentUnderConflict S B' i ↔
      ∃ A, F.LargestAgreeing S B' A ∧ ¬ F.Excluded S A i := by
  have hne := (C4_reopened_never_reversed hB' hBB' hag i).2 he
  unfold IndependentUnderConflict ExcludedUnderConflict
  constructor
  · rintro ⟨-, hne'⟩
    push Not at hne'
    exact hne'
  · rintro ⟨A, hA, hne'⟩
    exact ⟨hne, fun h => hne' (h A hA)⟩

/-! ### C5. What the conflict does not touch keeps its status -/

/-- The records the conflict does not touch are records of the body. -/
theorem commonRecords_subset : F.commonRecords S B ⊆ B :=
  fun _ hr => hr.1

/-- The records the conflict does not touch lie in every largest agreeing set. -/
theorem commonRecords_subset_of_largestAgreeing (hA : F.LargestAgreeing S B A) :
    F.commonRecords S B ⊆ A :=
  fun _ hr => hr.2 A hA

/-- If a body agrees, the conflict touches none of its records. -/
theorem commonRecords_eq_of_agrees (h : F.Agrees S B) : F.commonRecords S B = B := by
  refine Set.Subset.antisymm commonRecords_subset ?_
  intro r hr
  refine ⟨hr, fun A hA => ?_⟩
  rw [(largestAgreeing_iff_eq_of_agrees h).mp hA]
  exact hr

/-- **C5. What the conflict does not touch keeps its status** (clause 1.9, with
the sentence after the table of Genoveva). If an item is derivable from the set
of records that belong to every largest agreeing set, it is derivable under
conflict. -/
theorem C5_untouched_by_conflict_stays_derivable
    (h : F.Derivable S (F.commonRecords S B) i) : F.DerivableUnderConflict S B i :=
  fun _ hA => h.mono_body (commonRecords_subset_of_largestAgreeing hA)

/-- The companion to C5 for excluded items. -/
theorem C5_untouched_by_conflict_stays_excluded
    (h : F.Excluded S (F.commonRecords S B) i) : F.ExcludedUnderConflict S B i :=
  fun _ hA => h.mono_body (commonRecords_subset_of_largestAgreeing hA)

/-! ### A reopened item that every largest agreeing set settles -/

/-- A checked example for the report. In the small frame of B4, the item named
after the first structure is derivable from the body `{first}`. In the larger
body `{first, second}` it is independent under conflict. Yet each of the two
largest agreeing sets settles it: one makes it derivable, the other excludes
it. So "reopened" does not mean that some largest agreeing set leaves the item
unsettled. -/
theorem reopened_though_every_largest_agreeing_set_settles :
    ∃ (F : Frame.{0, 0, 0}) (S : F.Space) (B B' : F.Body) (i : F.Item),
      B ⊆ B' ∧ B'.Finite ∧ F.Agrees S B ∧ F.Derivable S B i ∧
        F.IndependentUnderConflict S B' i ∧
        ∀ A, F.LargestAgreeing S B' A → F.Settled S A i := by
  -- What it is for a structure to fit a body, in the small frame.
  have hfit : ∀ (M : TwoWays) (A : Set TwoWays),
      smallFrame.Fits M A ↔ ∀ r ∈ A, M = r := fun _ _ => Iff.rfl
  have hne : TwoWays.first ≠ TwoWays.second := fun h => TwoWays.noConfusion h
  -- The body `{first, second}` does not agree.
  have hconf : ∀ A : Set TwoWays, TwoWays.first ∈ A → TwoWays.second ∈ A →
      ¬ smallFrame.Agrees (Set.univ : Set TwoWays) A := by
    rintro A h1 h2 ⟨M, -, hM⟩
    exact hne ((hM _ h1).symm.trans (hM _ h2))
  -- Each of the two one-record sets is a largest agreeing set.
  have hlargest : ∀ a b : TwoWays, a ≠ b →
      smallFrame.LargestAgreeing (Set.univ : Set TwoWays) ({a, b} : Set TwoWays) {a} := by
    intro a b hab
    refine ⟨by simp, ⟨a, Set.mem_univ _, by simp [hfit]⟩, ?_⟩
    rintro A' haA' hA'B ⟨M, -, hM⟩
    refine Set.Subset.antisymm ?_ haA'
    intro x hx
    have h1 : M = a := hM a (haA' rfl)
    have h2 : M = x := hM x hx
    exact h2.symm.trans h1
  refine ⟨smallFrame, (Set.univ : Set TwoWays), ({TwoWays.first} : Set TwoWays),
    ({TwoWays.first, TwoWays.second} : Set TwoWays), TwoWays.first,
    by simp, by simp, ⟨TwoWays.first, Set.mem_univ _, by simp [hfit]⟩, ?_, ⟨?_, ?_⟩, ?_⟩
  · intro M _ hM
    exact hM TwoWays.first rfl
  · intro hd
    have h := hd {TwoWays.second} (by
      have := hlargest TwoWays.second TwoWays.first hne.symm
      rwa [Set.pair_comm] at this)
    exact hne (h TwoWays.second (Set.mem_univ _) (by simp [hfit])).symm
  · intro he
    have h := he {TwoWays.first} (hlargest TwoWays.first TwoWays.second hne)
    exact h TwoWays.first (Set.mem_univ _) (by simp [hfit]) rfl
  · rintro A ⟨hAB, ⟨M, -, hM⟩, hmax⟩
    cases M with
    | first =>
      left
      have hA : A = {TwoWays.first} := by
        have hsub : A ⊆ {TwoWays.first} := fun x hx => (hM x hx).symm
        have := hmax {TwoWays.first} hsub (by simp)
          ⟨TwoWays.first, Set.mem_univ _, by simp [hfit]⟩
        exact this.symm
      rw [hA]
      intro M' _ hM'
      exact hM' TwoWays.first rfl
    | second =>
      right
      have hA : A = {TwoWays.second} := by
        have hsub : A ⊆ {TwoWays.second} := fun x hx => (hM x hx).symm
        have := hmax {TwoWays.second} hsub (by simp)
          ⟨TwoWays.second, Set.mem_univ _, by simp [hfit]⟩
        exact this.symm
      rw [hA]
      intro M' _ hM' hi
      have h1 : M' = TwoWays.second := hM' TwoWays.second rfl
      have h2 : M' = TwoWays.first := hi
      exact hne (h2.symm.trans h1)

/-! ### An infinite body with no largest agreeing set -/

/-- A frame used for the checked example below. It has three structures.
Record `k`, for `k` equal to 0 or 1, holds in structure `k` only. The one item
holds in structures 0 and 1 and fails in structure 2. -/
abbrev threeWaysFrame : Frame where
  Structure := Fin 3
  Record := Fin 2
  Item := Unit
  recHolds r M := M.val = r.val
  itemHolds _ M := M ≠ 2

/-- A checked example for the report: C5 has no companion for independent
items. In the frame above the two records conflict, so the conflict touches
both and leaves no record untouched. The item is independent of the untouched
records, of which there are none. Yet each record alone makes it derivable, so
it is derivable under conflict. -/
theorem independent_of_untouched_records_yet_derivable_under_conflict :
    ∃ (F : Frame.{0, 0, 0}) (S : F.Space) (B : F.Body) (i : F.Item),
      B.Finite ∧ S.Nonempty ∧ F.Independent S (F.commonRecords S B) i ∧
        F.DerivableUnderConflict S B i := by
  have hlarge : ∀ k : Fin 2,
      threeWaysFrame.LargestAgreeing Set.univ Set.univ ({k} : Set (Fin 2)) := by
    intro k
    rw [largestAgreeing_iff_no_record_can_be_added]
    refine ⟨Set.subset_univ _, ⟨⟨k.val, by omega⟩, trivial, ?_⟩, ?_⟩
    · intro r hr
      rw [Set.mem_singleton_iff] at hr
      subst hr
      rfl
    · rintro r - hr ⟨M, -, hM⟩
      have h1 : M.val = r.val := hM r (Set.mem_insert _ _)
      have h2 : M.val = k.val := hM k (Set.mem_insert_of_mem _ rfl)
      exact hr (Set.mem_singleton_iff.mpr (Fin.ext (h1.symm.trans h2)))
  have hcommon : ∀ r : Fin 2, r ∉ threeWaysFrame.commonRecords Set.univ Set.univ := by
    rintro r ⟨-, hr⟩
    have h := hr {⟨1 - r.val, by omega⟩} (hlarge _)
    have h' := congrArg Fin.val (Set.mem_singleton_iff.mp h)
    simp only at h'
    omega
  refine ⟨threeWaysFrame, Set.univ, Set.univ, (), Set.finite_univ, ⟨0, trivial⟩, ⟨?_, ?_⟩, ?_⟩
  · exact ⟨0, trivial, fun r hr => absurd hr (hcommon r), by decide⟩
  · exact ⟨2, trivial, fun r hr => absurd hr (hcommon r), fun h => h rfl⟩
  · intro A hA M _ hfit
    have hne : A.Nonempty := by
      by_contra hempty
      rw [Set.not_nonempty_iff_eq_empty] at hempty
      have h0 := hA.2.2 {0} (hempty ▸ Set.empty_subset _) (Set.subset_univ _)
        (hlarge 0).agrees
      rw [hempty] at h0
      exact (Set.singleton_nonempty (0 : Fin 2)).ne_empty h0
    obtain ⟨r, hr⟩ := hne
    have h1 : M.val = r.val := hfit r hr
    intro h2
    rw [h2] at h1
    have := r.isLt
    simp only [Fin.val_two] at h1
    omega

/-- A checked remark for the report: C3 needs a space that has a structure. In
the space with no structure no set of records agrees, so a body has no largest
agreeing set, and every item is both derivable and excluded under conflict. -/
theorem statuses_under_conflict_collapse_in_empty_space (B : F.Body) (i : F.Item) :
    F.DerivableUnderConflict (∅ : F.Space) B i ∧
      F.ExcludedUnderConflict (∅ : F.Space) B i := by
  constructor <;> intro A hA <;> exact absurd hA.agrees.nonempty Set.not_nonempty_empty

/-- A frame used for the checked example below. Its structures are the natural
numbers. The record numbered `n`, and the item numbered `n`, hold in the
structure `M` when `n ≤ M`. -/
abbrev thresholdFrame : Frame where
  Structure := ℕ
  Record := ℕ
  Item := ℕ
  recHolds n M := n ≤ M
  itemHolds n M := n ≤ M

/-- A checked example for the report: C1 needs the body to be finite. In the
frame above, take as body the set of all records. It does not agree, and it
has no largest agreeing set: every agreeing set of records can be enlarged and
still agree. Every item is then both derivable and excluded under conflict, so
C3 fails for this body as well. -/
theorem infinite_body_with_no_largest_agreeing_set :
    ∃ (F : Frame.{0, 0, 0}) (S : F.Space) (B : F.Body),
      S.Nonempty ∧ ¬ F.Agrees S B ∧ (∀ A, ¬ F.LargestAgreeing S B A) ∧
        ∀ i, F.DerivableUnderConflict S B i ∧ F.ExcludedUnderConflict S B i := by
  have hnone : ∀ A : Set ℕ,
      ¬ thresholdFrame.LargestAgreeing (Set.univ : Set ℕ) (Set.univ : Set ℕ) A := by
    rintro A ⟨-, ⟨M, -, hM⟩, hmax⟩
    have hfit : ∀ n ∈ A, n ≤ M := hM
    have hbig : insert (M + 1) A = A :=
      hmax (insert (M + 1) A) (Set.subset_insert _ _) (Set.subset_univ _)
        ⟨M + 1, Set.mem_univ _, by
          intro n hn
          show n ≤ M + 1
          rcases Set.mem_insert_iff.mp hn with rfl | hn
          · exact Nat.le_refl _
          · exact Nat.le_succ_of_le (hfit n hn)⟩
    have hmem : M + 1 ∈ A := hbig ▸ Set.mem_insert _ _
    exact Nat.not_succ_le_self M (hfit _ hmem)
  refine ⟨thresholdFrame, (Set.univ : Set ℕ), (Set.univ : Set ℕ), ⟨0, Set.mem_univ _⟩,
    ?_, hnone, fun i => ⟨fun A hA => absurd hA (hnone A), fun A hA => absurd hA (hnone A)⟩⟩
  rintro ⟨M, -, hM⟩
  have hle : (M : ℕ) + 1 ≤ M := hM (M + 1) (Set.mem_univ _)
  exact Nat.not_succ_le_self M hle

end Frame

end MeaningTheory
