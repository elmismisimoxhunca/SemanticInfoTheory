/-
The abstract layer, part two: how statuses change as records or spaces change.

Sources: `meaning_theory/RULINGS.md`, section "Consequences awaiting proof",
statements 1 and 4, with clauses 1.5 and 5.1; `lean/SPEC.md`, statements B1 to B4.
-/
import MeaningTheory.Abstract.Status

namespace MeaningTheory

universe u v w

namespace Frame

variable {F : Frame.{u, v, w}} {S S' : F.Space} {B B' : F.Body} {i : F.Item}
  {r : F.Record}

/-! ### B1. While the records agree, what is settled stays settled -/

/-- An item derivable from a body is derivable from every larger body. -/
theorem Derivable.mono_body (hBB' : B ⊆ B') (h : F.Derivable S B i) :
    F.Derivable S B' i :=
  fun M hM hfit => h M hM (hfit.mono hBB')

/-- An item excluded from a body is excluded from every larger body. -/
theorem Excluded.mono_body (hBB' : B ⊆ B') (h : F.Excluded S B i) :
    F.Excluded S B' i :=
  fun M hM hfit => h M hM (hfit.mono hBB')

/-- **B1, first part** ("Consequences awaiting proof", statement 1). If a body
is contained in a larger body, an item derivable from the smaller is derivable
from the larger, and an item excluded from the smaller is excluded from the
larger. -/
theorem B1_settled_stays_settled (hBB' : B ⊆ B') (i : F.Item) :
    (F.Derivable S B i → F.Derivable S B' i) ∧
      (F.Excluded S B i → F.Excluded S B' i) :=
  ⟨Derivable.mono_body hBB', Excluded.mono_body hBB'⟩

/-- **B1, second part.** If the larger body still agrees, a settled item keeps
its status: each of the three statuses holds of the item for the smaller body
exactly when it holds for the larger. -/
theorem B1_settled_keeps_status (hBB' : B ⊆ B') (hag : F.Agrees S B') (i : F.Item)
    (hs : F.Settled S B i) :
    (F.Derivable S B i ↔ F.Derivable S B' i) ∧
      (F.Excluded S B i ↔ F.Excluded S B' i) ∧
      (F.Independent S B i ↔ F.Independent S B' i) := by
  have hboth := (hag.mono_body hBB').not_derivable_and_excluded i
  have hboth' := hag.not_derivable_and_excluded i
  have hind := independent_iff_not_settled (F := F) (S := S) (B := B) (i := i)
  have hind' := independent_iff_not_settled (F := F) (S := S) (B := B') (i := i)
  have hd := Derivable.mono_body (S := S) (i := i) hBB'
  have he := Excluded.mono_body (S := S) (i := i) hBB'
  unfold Settled at hs
  tauto

/-- **B1, third part.** If the larger body still agrees and some status of the
item differs between the two bodies, the item was independent of the smaller.
So only independent items can change. -/
theorem B1_only_independent_can_change (hBB' : B ⊆ B') (hag : F.Agrees S B')
    (i : F.Item)
    (hchange : ¬ ((F.Derivable S B i ↔ F.Derivable S B' i) ∧
      (F.Excluded S B i ↔ F.Excluded S B' i) ∧
      (F.Independent S B i ↔ F.Independent S B' i))) :
    F.Independent S B i := by
  by_contra hnot
  apply hchange
  apply B1_settled_keeps_status hBB' hag i
  have hind := independent_iff_not_settled (F := F) (S := S) (B := B) (i := i)
  unfold Settled
  tauto

/-! ### B2. A narrower space settles more -/

/-- An item derivable in a space is derivable in every narrower space. -/
theorem Derivable.mono_space (hSS' : F.Narrower S' S) (h : F.Derivable S B i) :
    F.Derivable S' B i :=
  fun M hM hfit => h M (hSS' hM) hfit

/-- An item excluded in a space is excluded in every narrower space. -/
theorem Excluded.mono_space (hSS' : F.Narrower S' S) (h : F.Excluded S B i) :
    F.Excluded S' B i :=
  fun M hM hfit => h M (hSS' hM) hfit

/-- **B2, first part** (clause 1.5). An item derivable in a space is derivable
in every narrower space, and likewise for excluded. -/
theorem B2_narrower_space_settles_more (hSS' : F.Narrower S' S) (i : F.Item) :
    (F.Derivable S B i → F.Derivable S' B i) ∧
      (F.Excluded S B i → F.Excluded S' B i) :=
  ⟨Derivable.mono_space hSS', Excluded.mono_space hSS'⟩

/-- **B2, second part.** If the body still agrees in the narrower space, every
settled item keeps its status there. -/
theorem B2_settled_keeps_status (hSS' : F.Narrower S' S) (hag : F.Agrees S' B)
    (i : F.Item) (hs : F.Settled S B i) :
    (F.Derivable S B i ↔ F.Derivable S' B i) ∧
      (F.Excluded S B i ↔ F.Excluded S' B i) ∧
      (F.Independent S B i ↔ F.Independent S' B i) := by
  have hboth := (hag.mono_space hSS').not_derivable_and_excluded i
  have hboth' := hag.not_derivable_and_excluded i
  have hind := independent_iff_not_settled (F := F) (S := S) (B := B) (i := i)
  have hind' := independent_iff_not_settled (F := F) (S := S') (B := B) (i := i)
  have hd := Derivable.mono_space (B := B) (i := i) hSS'
  have he := Excluded.mono_space (B := B) (i := i) hSS'
  unfold Settled at hs
  tauto

/-! ### B3. A new record can settle an open item -/

/-- If a record that states an item is added to a body, the item is derivable
from the enlarged body. The item's earlier status plays no part. -/
theorem derivable_insert_of_states (hst : F.States r i) :
    F.Derivable S (insert r B) i :=
  A3_stated_item_is_derivable (Set.mem_insert r B) hst

/-- **B3. A new record can settle an open item** (clause 5.1, second
sentence). If an item is independent and a record that states it is added,
the item is derivable from the enlarged body. -/
theorem B3_new_record_settles_open_item (_hind : F.Independent S B i)
    (hst : F.States r i) : F.Derivable S (insert r B) i :=
  derivable_insert_of_states hst

/-- A companion to B3. If the enlarged body still agrees, the item is
derivable and has no other status. Without that agreement B3 still holds, but
by A2 the item is then excluded as well. -/
theorem B3_new_record_settles_open_item_of_agrees (hst : F.States r i)
    (hag : F.Agrees S (insert r B)) :
    F.Derivable S (insert r B) i ∧ ¬ F.Excluded S (insert r B) i ∧
      ¬ F.Independent S (insert r B) i := by
  have hd : F.Derivable S (insert r B) i := derivable_insert_of_states hst
  exact ⟨hd, fun he => hag.not_derivable_and_excluded i ⟨hd, he⟩,
    fun hi => hi.not_derivable hd⟩

/-- A companion to B3 for the other half of clause 5.1 ("derivable or
excluded"). If a record is added under which the item fails, in every
structure in which the record holds, then the item is excluded from the
enlarged body. -/
theorem excluded_insert_of_item_fails_under_record
    (hfails : ∀ M, F.recHolds r M → ¬ F.itemHolds i M) :
    F.Excluded S (insert r B) i :=
  fun M _ hfit => hfails M (hfit r (Set.mem_insert r B))

/-! ### B4. A status under an assumption lasts only while the records fit it -/

/-- The two structures of the small frame used for B4. -/
inductive TwoWays : Type
  /-- The first way things could be. -/
  | first
  /-- The second way things could be. -/
  | second

/-- The small frame used for B4. It has two structures. Each record, and each
item, is named after one of the two structures and holds in that one only. -/
abbrev smallFrame : Frame where
  Structure := TwoWays
  Record := TwoWays
  Item := TwoWays
  recHolds r M := M = r
  itemHolds i M := M = i

/-- **B4. A status under an assumption lasts only while the records fit it**
("Consequences awaiting proof", statement 4; clause 1.5). There are a frame,
a body, a space, a narrower space, an item and a record such that: the item
is derivable in the narrower space; the body agrees in the narrower space;
and after the record is added the body agrees in the wider space but not in
the narrower one. -/
theorem B4_status_under_assumption_lasts_only_while_records_fit :
    ∃ (F : Frame.{0, 0, 0}) (B : F.Body) (S S' : F.Space) (i : F.Item)
      (r : F.Record),
      F.Narrower S' S ∧ F.Derivable S' B i ∧ F.Agrees S' B ∧
        F.Agrees S (insert r B) ∧ ¬ F.Agrees S' (insert r B) := by
  refine ⟨smallFrame, (∅ : Set TwoWays), (Set.univ : Set TwoWays),
    ({TwoWays.first} : Set TwoWays), TwoWays.first, TwoWays.second, ?_, ?_, ?_, ?_, ?_⟩
  · exact Set.subset_univ _
  · intro M hM _
    exact hM
  · exact agrees_empty ⟨TwoWays.first, rfl⟩
  · refine ⟨TwoWays.second, Set.mem_univ _, ?_⟩
    intro r hr
    rcases Set.mem_insert_iff.mp hr with rfl | h
    · rfl
    · exact absurd h (Set.notMem_empty _)
  · rintro ⟨M, hM, hfit⟩
    have h1 : M = TwoWays.first := hM
    have h2 : M = TwoWays.second := hfit TwoWays.second (Set.mem_insert _ _)
    rw [h1] at h2
    exact TwoWays.noConfusion h2

end Frame

end MeaningTheory
