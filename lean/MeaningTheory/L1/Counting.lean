/-
L1, part five: members not told apart, and number.

Sources: `meaning_theory/RULINGS.md`, ruling 6 (clauses 6.1 to 6.3) and the
consequences listed under it; `lean/SPEC.md`, section 7.7, statements G1 to G5.
-/
import MeaningTheory.L1.Semantics
import Mathlib.Data.List.Forall2
import Mathlib.Data.Finset.Image
import Mathlib.Data.Quot
import Mathlib.Data.Sum.Basic
import Mathlib.Logic.Function.Basic

namespace MeaningTheory

namespace L1

variable {T : Type}

/-! ### Plain records -/

/-- An atom is plain when it is not a sameness atom. -/
def Atom.IsPlain : Atom T → Prop
  | .belongs _ _ => True
  | .rel _ _ => True
  | .same _ _ => False

/-- A literal is plain when its atom is. -/
def Literal.IsPlain : Literal T → Prop
  | .atom a => a.IsPlain
  | .denial a => a.IsPlain

/-- A record is **plain** if it is a clause with no sameness atom
(`lean/SPEC.md`, section 7.7). Number records are not plain. -/
def Record.IsPlain : Record T → Prop
  | .clause c => ∀ l ∈ c, l.IsPlain
  | .atLeast _ _ => False
  | .atMost _ _ => False

/-! ### G1. The core lemma -/

section Core

variable {M N : Structure T} (f : M.Member → N.Member)

/-- If the map carries what each token stands for to what it stands for, it
carries what each term stands for to what it stands for. -/
theorem Structure.value_comp (htok : ∀ t, f (M.standsFor t) = N.standsFor t)
    (v : ℕ → M.Member) (x : Term T) : N.value (f ∘ v) x = f (M.value v x) := by
  cases x with
  | tok t => exact (htok t).symm
  | var n => rfl

/-- A plain atom holds in the first structure exactly when it holds in the
second, at the images of the members chosen for the variables. -/
theorem Atom.holdsIn_iff_of_map (htok : ∀ t, f (M.standsFor t) = N.standsFor t)
    (hbel : ∀ x y, M.belongs x y ↔ N.belongs (f x) (f y))
    (hrel : ∀ V l, M.rel V l ↔ N.rel V (l.map f))
    (v : ℕ → M.Member) {a : Atom T} (ha : a.IsPlain) :
    a.HoldsIn M v ↔ a.HoldsIn N (f ∘ v) := by
  cases a with
  | belongs x k =>
    show M.belongs (M.value v x) (M.value v k) ↔
      N.belongs (N.value (f ∘ v) x) (N.value (f ∘ v) k)
    rw [Structure.value_comp f htok, Structure.value_comp f htok]
    exact hbel _ _
  | rel V args =>
    show M.rel V (args.map (M.value v)) ↔ N.rel V (args.map (N.value (f ∘ v)))
    have hlist : args.map (N.value (f ∘ v)) = (args.map (M.value v)).map f := by
      rw [List.map_map]
      exact List.map_congr_left fun x _ => Structure.value_comp f htok v x
    rw [hlist]
    exact hrel V _
  | same x y => exact absurd ha id

/-- The same for a plain literal. -/
theorem Literal.holdsIn_iff_of_map (htok : ∀ t, f (M.standsFor t) = N.standsFor t)
    (hbel : ∀ x y, M.belongs x y ↔ N.belongs (f x) (f y))
    (hrel : ∀ V l, M.rel V l ↔ N.rel V (l.map f))
    (v : ℕ → M.Member) {l : Literal T} (hl : l.IsPlain) :
    l.HoldsIn M v ↔ l.HoldsIn N (f ∘ v) := by
  cases l with
  | atom a => exact Atom.holdsIn_iff_of_map f htok hbel hrel v hl
  | denial a => exact not_congr (Atom.holdsIn_iff_of_map f htok hbel hrel v hl)

/-- **G1. The core lemma** (ruling 6, consequences). Let a map from the members
of one L1 structure onto the members of another carry what each token stands
for to what it stands for, and let belonging and every relation hold of
members exactly when they hold of their images. Then every plain record holds
in the first structure exactly when it holds in the second. -/
theorem G1_core_lemma (hsurj : Function.Surjective f)
    (htok : ∀ t, f (M.standsFor t) = N.standsFor t)
    (hbel : ∀ x y, M.belongs x y ↔ N.belongs (f x) (f y))
    (hrel : ∀ V l, M.rel V l ↔ N.rel V (l.map f))
    {r : Record T} (hr : r.IsPlain) : r.HoldsIn M ↔ r.HoldsIn N := by
  cases r with
  | clause c =>
    have hc : ∀ l ∈ c, l.IsPlain := hr
    show (∀ v : ℕ → M.Member, ∃ l ∈ c, l.HoldsIn M v) ↔
      ∀ w : ℕ → N.Member, ∃ l ∈ c, l.HoldsIn N w
    constructor
    · intro h w
      obtain ⟨l, hl, hlh⟩ := h (Function.surjInv hsurj ∘ w)
      refine ⟨l, hl, ?_⟩
      have hlN := (Literal.holdsIn_iff_of_map f htok hbel hrel _ (hc l hl)).mp hlh
      have hw : f ∘ (Function.surjInv hsurj ∘ w) = w :=
        funext fun n => Function.surjInv_eq hsurj (w n)
      rw [hw] at hlN
      exact hlN
    · intro h v
      obtain ⟨l, hl, hlh⟩ := h (f ∘ v)
      exact ⟨l, hl, (Literal.holdsIn_iff_of_map f htok hbel hrel v (hc l hl)).mpr hlh⟩
  | atLeast n K => exact absurd hr id
  | atMost n K => exact absurd hr id

end Core

/-! ### G2. Copies change nothing plain -/

/-- Send each further member to the chosen member, and each member of the
original structure to itself. -/
def Structure.collapse (M : Structure T) (m₀ : M.Member) (ι : Type) :
    M.Member ⊕ ι → M.Member
  | .inl m => m
  | .inr _ => m₀

/-- The structure with further members, one for each element of `ι`. Each
further member stands in exactly the relations the chosen member `m₀` stands
in: belonging and the relations are read after sending each further member
to `m₀`. No token stands for a further member. -/
abbrev Structure.withCopies (M : Structure T) (m₀ : M.Member) (ι : Type) : Structure T where
  Member := M.Member ⊕ ι
  nonempty := ⟨.inl m₀⟩
  standsFor t := .inl (M.standsFor t)
  belongs x y := M.belongs (M.collapse m₀ ι x) (M.collapse m₀ ι y)
  rel V l := M.rel V (l.map (M.collapse m₀ ι))

/-- The structure with one further member that stands in exactly the relations
the chosen member stands in. -/
abbrev Structure.withCopy (M : Structure T) (m₀ : M.Member) : Structure T :=
  M.withCopies m₀ Unit

/-- Any number of copies change nothing plain. -/
theorem copies_change_nothing_plain (M : Structure T) (m₀ : M.Member) (ι : Type)
    {r : Record T} (hr : r.IsPlain) :
    r.HoldsIn (M.withCopies m₀ ι) ↔ r.HoldsIn M :=
  G1_core_lemma (M := M.withCopies m₀ ι) (N := M) (M.collapse m₀ ι)
    (fun m => ⟨.inl m, rfl⟩) (fun _ => rfl) (fun _ _ => Iff.rfl) (fun _ _ => Iff.rfl) hr

/-- **G2. Copies change nothing plain** (ruling 6, consequences). From any L1
structure and any of its members, build the structure with one further member
that stands in exactly the relations the chosen member stands in. Every plain
record holds in the one exactly when it holds in the other. -/
theorem G2_copies_change_nothing_plain (M : Structure T) (m₀ : M.Member)
    {r : Record T} (hr : r.IsPlain) :
    r.HoldsIn (M.withCopy m₀) ↔ r.HoldsIn M :=
  copies_change_nothing_plain M m₀ Unit hr

/-! ### G3. Plain records do not bound number from above -/

/-- **G3. Plain records do not bound number from above** (clause 6.3). If, in
some structure that fits a body of plain records, some member belongs to what
`K` stands for, then for every `n` the item "at most `n` members belong to
`K`" is not derivable. -/
theorem G3_plain_records_do_not_bound_number_from_above {B : Set (Record T)}
    (hplain : ∀ r ∈ B, r.IsPlain) {K : T}
    (hsome : ∃ M : Structure T, (frame T).Fits M B ∧ ∃ m, M.belongs m (M.standsFor K))
    (n : ℕ) :
    ¬ (frame T).Derivable (defaultSpace T) B (Record.atMost n K) := by
  obtain ⟨M, hfit, m₀, hm⟩ := hsome
  intro hd
  have hfit' : (frame T).Fits (M.withCopies m₀ ℕ) B := fun r hr =>
    (copies_change_nothing_plain M m₀ ℕ (hplain r hr)).mpr (hfit r hr)
  have hmost : (Record.atMost n K).HoldsIn (M.withCopies m₀ ℕ) :=
    hd _ (mem_defaultSpace _) hfit'
  have hcard := hmost ((Finset.range (n + 1)).map ⟨Sum.inr, Sum.inr_injective⟩) (by
    intro x hx
    obtain ⟨j, -, rfl⟩ := Finset.mem_map.mp hx
    exact hm)
  rw [Finset.card_map, Finset.card_range] at hcard
  omega

/-! ### G4. Merging -/

/-- **No relation tells apart** the members that the equivalence `s` takes
together: belonging and every relation hold of members exactly when they hold
of members equivalent to them, place by place. -/
structure Structure.NotToldApartBy (M : Structure T) (s : Setoid M.Member) : Prop where
  /-- Belonging does not tell equivalent members apart. -/
  belongs : ∀ x x' y y', s.r x x' → s.r y y' → (M.belongs x y ↔ M.belongs x' y')
  /-- No relation word tells equivalent members apart. -/
  rel : ∀ V l l', List.Forall₂ s.r l l' → (M.rel V l ↔ M.rel V l')

/-- **Merging.** The structure whose members are the classes of the
equivalence `s`. Each token stands for the class of the member it stood for.
Belonging and the relations are read off one chosen member of each class. -/
noncomputable abbrev Structure.merge (M : Structure T) (s : Setoid M.Member) :
    Structure T where
  Member := Quotient s
  nonempty := M.nonempty.map (Quotient.mk s)
  standsFor t := Quotient.mk s (M.standsFor t)
  belongs x y := M.belongs x.out y.out
  rel V l := M.rel V (l.map Quotient.out)

/-- **G4. Merging** (ruling 6, consequences). Merging members that no relation
tells apart gives a structure in which every plain record holds exactly as
before. -/
theorem G4_merging (M : Structure T) (s : Setoid M.Member) (hs : M.NotToldApartBy s)
    {r : Record T} (hr : r.IsPlain) : r.HoldsIn (M.merge s) ↔ r.HoldsIn M := by
  symm
  refine G1_core_lemma (M := M) (N := M.merge s) (Quotient.mk s) Quotient.mk_surjective
    (fun _ => rfl) ?_ ?_ hr
  · intro x y
    exact hs.belongs _ _ _ _ (Setoid.symm (Quotient.mk_out x)) (Setoid.symm (Quotient.mk_out y))
  · intro V l
    apply hs.rel
    rw [List.map_map, List.forall₂_map_right_iff]
    exact List.forall₂_same.mpr fun x _ => Setoid.symm (Quotient.mk_out x)

/-- The equivalence that takes two given members together and every other
member only with itself. -/
def Structure.pairSetoid (M : Structure T) (x y : M.Member) : Setoid M.Member where
  r a b := a = b ∨ (a = x ∧ b = y) ∨ (a = y ∧ b = x)
  iseqv := by
    refine ⟨fun a => Or.inl rfl, ?_, ?_⟩
    · rintro a b (h | ⟨h1, h2⟩ | ⟨h1, h2⟩)
      · exact Or.inl h.symm
      · exact Or.inr (Or.inr ⟨h2, h1⟩)
      · exact Or.inr (Or.inl ⟨h2, h1⟩)
    · rintro a b c (h | ⟨h1, h2⟩ | ⟨h1, h2⟩) (h' | ⟨h1', h2'⟩ | ⟨h1', h2'⟩)
      · exact Or.inl (h.trans h')
      · exact Or.inr (Or.inl ⟨h ▸ h1', h2'⟩)
      · exact Or.inr (Or.inr ⟨h ▸ h1', h2'⟩)
      · exact Or.inr (Or.inl ⟨h1, h' ▸ h2⟩)
      · exact Or.inl (by rw [h1, h2', ← h2, h1'])
      · exact Or.inl (by rw [h1, h2'])
      · exact Or.inr (Or.inr ⟨h1, h' ▸ h2⟩)
      · exact Or.inl (by rw [h1, h2'])
      · exact Or.inl (by rw [h1, h2', ← h2, h1'])

/-- **No relation tells the two members apart**: putting either in place of
the other, at any places, never changes whether belonging or a relation holds. -/
def Structure.NotToldApart (M : Structure T) (x y : M.Member) : Prop :=
  M.NotToldApartBy (M.pairSetoid x y)

/-- No relation tells apart members that are taken together only with
themselves. -/
theorem Structure.notToldApartBy_eq (M : Structure T) :
    M.NotToldApartBy ⟨Eq, eq_equivalence⟩ where
  belongs := by
    rintro x x' y y' rfl rfl
    exact Iff.rfl
  rel := by
    intro V l l' h
    have hll' : l = l' := by
      rw [← List.forall₂_eq_eq_eq]
      exact h
    rw [hll']

/-- No relation tells a member apart from itself. -/
theorem Structure.notToldApart_self (M : Structure T) (x : M.Member) :
    M.NotToldApart x x where
  belongs := by
    intro a a' b b' ha hb
    have ha' : a = a' := by
      rcases ha with h | ⟨h1, h2⟩ | ⟨h1, h2⟩
      · exact h
      · exact h1.trans h2.symm
      · exact h1.trans h2.symm
    have hb' : b = b' := by
      rcases hb with h | ⟨h1, h2⟩ | ⟨h1, h2⟩
      · exact h
      · exact h1.trans h2.symm
      · exact h1.trans h2.symm
    rw [ha', hb']
  rel := by
    intro V l l' h
    have hll' : l = l' := by
      rw [← List.forall₂_eq_eq_eq]
      refine h.imp ?_
      rintro a b (h | ⟨h1, h2⟩ | ⟨h1, h2⟩)
      · exact h
      · exact h1.trans h2.symm
      · exact h1.trans h2.symm
    rw [hll']

/-- In the structure with further members, no relation tells a further member
apart from the chosen member. This is what "stands in exactly the relations
the chosen member stands in" comes to. -/
theorem Structure.withCopies_notToldApart (M : Structure T) (m₀ : M.Member) (ι : Type)
    (j : ι) : (M.withCopies m₀ ι).NotToldApart (.inl m₀) (.inr j) := by
  have hcol : ∀ a b : M.Member ⊕ ι,
      ((M.withCopies m₀ ι).pairSetoid (.inl m₀) (.inr j)).r a b →
        M.collapse m₀ ι a = M.collapse m₀ ι b := by
    rintro a b (h | ⟨h1, h2⟩ | ⟨h1, h2⟩)
    · rw [h]
    · rw [h1, h2]
      rfl
    · rw [h1, h2]
      rfl
  constructor
  · intro a a' b b' ha hb
    show M.belongs (M.collapse m₀ ι a) (M.collapse m₀ ι b) ↔
      M.belongs (M.collapse m₀ ι a') (M.collapse m₀ ι b')
    rw [hcol a a' ha, hcol b b' hb]
  · intro V l l' h
    show M.rel V (l.map (M.collapse m₀ ι)) ↔ M.rel V (l'.map (M.collapse m₀ ι))
    have hmap : l.map (M.collapse m₀ ι) = l'.map (M.collapse m₀ ι) := by
      induction h with
      | nil => rfl
      | cons hab _ ih => rw [List.map_cons, List.map_cons, hcol _ _ hab, ih]
    rw [hmap]

/-! ### G5. What plain records settle about sameness and about "at least" -/

/-- **G5, for two tokens: plain records do not tell two tokens apart unless a
relation does** (clauses 6.2 and 6.3; the grades under ruling 6). For a body of
plain records, "`a` is not the same as `b`" is derivable exactly when, in
every structure that fits the body, some relation tells apart the members `a`
and `b` stand for. -/
theorem G5_plain_records_tell_tokens_apart_iff {B : Set (Record T)}
    (hplain : ∀ r ∈ B, r.IsPlain) (a b : T) :
    (frame T).Derivable (defaultSpace T) B (Record.notSame a b) ↔
      ∀ M : Structure T, (frame T).Fits M B →
        ¬ M.NotToldApart (M.standsFor a) (M.standsFor b) := by
  constructor
  · intro hd M hfit hnta
    have hfit' : (frame T).Fits (M.merge (M.pairSetoid (M.standsFor a) (M.standsFor b))) B :=
      fun r hr => (G4_merging M _ hnta (hplain r hr)).mpr (hfit r hr)
    have hne := hd _ (mem_defaultSpace _) hfit'
    rw [frame_itemHolds, F1_R5_notSame] at hne
    exact hne (Quotient.sound (Or.inr (Or.inl ⟨rfl, rfl⟩)))
  · intro h
    rw [derivable_default_iff]
    intro M hfit
    rw [F1_R5_notSame]
    intro heq
    apply h M hfit
    rw [heq]
    exact M.notToldApart_self _

/-- **G5, for "at least"** (clause 6.3, second sentence). For a body of plain
records, "at least `n` members belong to `K`" is derivable exactly when the
following holds in every structure that fits the body, for every equivalence
on its members that no relation tells apart: there are `n` members, no two of
them equivalent, that belong to what `K` stands for.

So plain records settle a number from below only as far as the relations tell
the members apart. -/
theorem G5_at_least_derivable_iff {B : Set (Record T)} (hplain : ∀ r ∈ B, r.IsPlain)
    (K : T) (n : ℕ) :
    (frame T).Derivable (defaultSpace T) B (Record.atLeast n K) ↔
      ∀ (M : Structure T) (s : Setoid M.Member), (frame T).Fits M B → M.NotToldApartBy s →
        ∃ t : Finset M.Member, t.card = n ∧ (∀ m ∈ t, M.belongs m (M.standsFor K)) ∧
          ∀ x ∈ t, ∀ y ∈ t, s.r x y → x = y := by
  constructor
  · intro hd M s hfit hs
    have hfit' : (frame T).Fits (M.merge s) B := fun r hr =>
      (G4_merging M s hs (hplain r hr)).mpr (hfit r hr)
    have hleast : (Record.atLeast n K).HoldsIn (M.merge s) := hd _ (mem_defaultSpace _) hfit'
    obtain ⟨t', hcard, hbel⟩ := hleast
    refine ⟨t'.map ⟨Quotient.out, Quotient.out_injective⟩, ?_, ?_, ?_⟩
    · rw [Finset.card_map, hcard]
    · intro m hm
      obtain ⟨q, hq, rfl⟩ := Finset.mem_map.mp hm
      have h1 : M.belongs q.out (Quotient.mk s (M.standsFor K)).out := hbel q hq
      exact (hs.belongs _ _ _ _ (Setoid.refl _) (Quotient.mk_out (M.standsFor K))).mp h1
    · intro x hx y hy hxy
      obtain ⟨q, -, rfl⟩ := Finset.mem_map.mp hx
      obtain ⟨q', -, rfl⟩ := Finset.mem_map.mp hy
      have hqq' : q = q' := Quotient.out_equiv_out.mp hxy
      rw [hqq']
  · intro h
    rw [derivable_default_iff]
    intro M hfit
    obtain ⟨t, hcard, hbel, -⟩ := h M ⟨Eq, eq_equivalence⟩ hfit M.notToldApartBy_eq
    exact ⟨t, hcard, hbel⟩

/-- **G5, for "at least", read the other way: plain records do not settle a
number from below where no relation tells the members apart.** If, in some
structure that fits a body of plain records, some equivalence that no relation
tells apart leaves no `n` members, no two of them equivalent, that belong to
what `K` stands for, then "at least `n` members belong to `K`" is not
derivable. -/
theorem G5_plain_records_do_not_settle_number_from_below {B : Set (Record T)}
    (hplain : ∀ r ∈ B, r.IsPlain) {K : T} {n : ℕ}
    (hsome : ∃ (M : Structure T) (s : Setoid M.Member), (frame T).Fits M B ∧
      M.NotToldApartBy s ∧
      ¬ ∃ t : Finset M.Member, t.card = n ∧ (∀ m ∈ t, M.belongs m (M.standsFor K)) ∧
        ∀ x ∈ t, ∀ y ∈ t, s.r x y → x = y) :
    ¬ (frame T).Derivable (defaultSpace T) B (Record.atLeast n K) := by
  obtain ⟨M, s, hfit, hs, hnone⟩ := hsome
  intro hd
  exact hnone ((G5_at_least_derivable_iff hplain K n).mp hd M s hfit hs)

end L1

end MeaningTheory
