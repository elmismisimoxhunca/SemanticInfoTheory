/-
L1, part two: structures, what holds in them, and L1 as a frame.

Sources: `rung_one/SPEC.md`, section 6; `lean/SPEC.md`, section 5.2 and
statement F1; `meaning_theory/RULINGS.md`, clauses 1.1, 1.2, 1.5, 1.10, 6.2.
-/
import MeaningTheory.L1.Syntax
import MeaningTheory.Abstract.Status
import Mathlib.Data.Finset.Card

namespace MeaningTheory

namespace L1

/-- An **L1 structure** (clause 1.1; `rung_one/SPEC.md`, section 6.1). It
consists of: a non-empty type of members; the member each token stands for; a
belonging relation between members; and, for each token used as a relation
word, which lists of members stand in it.

Two tokens may stand for the same member (clause 6.2), and there may be
members no token stands for (clause 1.10).

Three points of this definition are choices. They are listed in `REPORT.md`,
section 6.8, and everything in `L1/` and `Examples/` depends on them.
* Choice L1-a: the members form a type of the lowest universe, `Type`.
* Choice L1-b: no number of participants is declared for a relation word. A
  relation word is given a set of lists of members of any length.
* Choice L1-c: the lists go with the relation word, that is with the token,
  and not with the member the token stands for. Both briefs say so. It is put
  to the owner in `QUESTIONS_FOR_OWNER.md`. -/
structure Structure (T : Type) where
  /-- The members. -/
  Member : Type
  /-- There is at least one member. -/
  nonempty : Nonempty Member
  /-- The member each token stands for. -/
  standsFor : T → Member
  /-- `belongs m k`: the member `m` belongs to the member `k`. -/
  belongs : Member → Member → Prop
  /-- `rel V l`: the list of members `l` stands in the relation word `V`. -/
  rel : T → List Member → Prop

attribute [instance] Structure.nonempty

variable {T : Type}

/-- The member a term stands for, under a choice of members for the variables. -/
def Structure.value (M : Structure T) (v : ℕ → M.Member) : Term T → M.Member
  | .tok t => M.standsFor t
  | .var n => v n

/-- A token stands for the member the structure gives it. -/
@[simp] theorem Structure.value_tok (M : Structure T) (v : ℕ → M.Member) (t : T) :
    M.value v (.tok t) = M.standsFor t := rfl

/-- A variable stands for the member chosen for it. -/
@[simp] theorem Structure.value_var (M : Structure T) (v : ℕ → M.Member) (n : ℕ) :
    M.value v (.var n) = v n := rfl

/-- On tokens, what a term stands for does not depend on the choice of members
for the variables. -/
@[simp] theorem Structure.value_comp_tok (M : Structure T) (v : ℕ → M.Member) :
    M.value v ∘ Term.tok = M.standsFor := rfl

/-- A list of tokens stands for the list of the members they stand for. -/
@[simp] theorem Structure.map_value_map_tok (M : Structure T) (v : ℕ → M.Member)
    (ps : List T) : (ps.map Term.tok).map (M.value v) = ps.map M.standsFor := by
  rw [List.map_map, Structure.value_comp_tok]

/-- An atom holds in a structure, under a choice of members for the variables. -/
def Atom.HoldsIn (M : Structure T) (v : ℕ → M.Member) : Atom T → Prop
  | .belongs x k => M.belongs (M.value v x) (M.value v k)
  | .rel V args => M.rel V (args.map (M.value v))
  | .same x y => M.value v x = M.value v y

/-- A literal holds in a structure, under a choice of members for the
variables: the atom holds, or, for a denial, the atom fails. -/
def Literal.HoldsIn (M : Structure T) (v : ℕ → M.Member) : Literal T → Prop
  | .atom a => a.HoldsIn M v
  | .denial a => ¬ a.HoldsIn M v

/-- **A record holds in a structure** (`rung_one/SPEC.md`, section 6.1).

A clause holds when, for every choice of members for its variables, at least
one of its literals holds. "At least `n` `K`" holds when some `n` distinct
members belong to the member `K` stands for. "At most `n` `K`" holds when no
finite set of members that belong to it has more than `n` members.

Two points of this definition are choices. They are listed in `REPORT.md`,
section 6.8.
* Choice L1-d: variables are numbered, and a clause is read over every choice
  of a member for every number. Since there is at least one member, this says
  the same as choosing members for the variables that occur.
* Choice L1-e: "`n` distinct members" is written with a finite set of `n`
  members. -/
def Record.HoldsIn (M : Structure T) : Record T → Prop
  | .clause c => ∀ v : ℕ → M.Member, ∃ l ∈ c, l.HoldsIn M v
  | .atLeast n K => ∃ s : Finset M.Member, s.card = n ∧ ∀ m ∈ s, M.belongs m (M.standsFor K)
  | .atMost n K => ∀ s : Finset M.Member, (∀ m ∈ s, M.belongs m (M.standsFor K)) → s.card ≤ n

/-- A belonging atom holds when the member the first term stands for belongs to
the member the second stands for. -/
@[simp] theorem Atom.holdsIn_belongs (M : Structure T) (v : ℕ → M.Member) (x k : Term T) :
    (Atom.belongs x k).HoldsIn M v ↔ M.belongs (M.value v x) (M.value v k) := Iff.rfl

/-- A relation atom holds when the list of members its terms stand for is in the
set for the relation word. -/
@[simp] theorem Atom.holdsIn_rel (M : Structure T) (v : ℕ → M.Member) (V : T)
    (args : List (Term T)) :
    (Atom.rel V args).HoldsIn M v ↔ M.rel V (args.map (M.value v)) := Iff.rfl

/-- A sameness atom holds when the two terms stand for the same member. -/
@[simp] theorem Atom.holdsIn_same (M : Structure T) (v : ℕ → M.Member) (x y : Term T) :
    (Atom.same x y).HoldsIn M v ↔ M.value v x = M.value v y := Iff.rfl

/-- A literal that is an atom holds when the atom holds. -/
@[simp] theorem Literal.holdsIn_atom (M : Structure T) (v : ℕ → M.Member) (a : Atom T) :
    (Literal.atom a).HoldsIn M v ↔ a.HoldsIn M v := Iff.rfl

/-- A denial holds when its atom fails. -/
@[simp] theorem Literal.holdsIn_denial (M : Structure T) (v : ℕ → M.Member) (a : Atom T) :
    (Literal.denial a).HoldsIn M v ↔ ¬ a.HoldsIn M v := Iff.rfl

/-- A clause holds when, for every choice of members for its variables, at
least one of its literals holds. -/
theorem Record.holdsIn_clause (M : Structure T) (c : List (Literal T)) :
    (Record.clause c).HoldsIn M ↔ ∀ v : ℕ → M.Member, ∃ l ∈ c, l.HoldsIn M v := Iff.rfl

/-- A clause of one literal with no variable. -/
theorem Record.holdsIn_clause_single (M : Structure T) (l : Literal T) :
    (Record.clause [l]).HoldsIn M ↔ ∀ v : ℕ → M.Member, l.HoldsIn M v := by
  rw [Record.holdsIn_clause]
  exact forall_congr' fun v => by simp

/-- A clause of two literals. -/
theorem Record.holdsIn_clause_pair (M : Structure T) (l₁ l₂ : Literal T) :
    (Record.clause [l₁, l₂]).HoldsIn M ↔
      ∀ v : ℕ → M.Member, l₁.HoldsIn M v ∨ l₂.HoldsIn M v := by
  rw [Record.holdsIn_clause]
  exact forall_congr' fun v => by simp

/-- The opposite literal holds exactly when the literal fails. -/
theorem Literal.holdsIn_negate (M : Structure T) (v : ℕ → M.Member) (l : Literal T) :
    l.negate.HoldsIn M v ↔ ¬ l.HoldsIn M v := by
  cases l with
  | atom a => exact Iff.rfl
  | denial a => exact not_not.symm

/-- A statement about the member chosen for the first variable holds for every
choice exactly when it holds for every member. -/
theorem forall_choice_zero {α : Type} (P : α → Prop) :
    (∀ v : ℕ → α, P (v 0)) ↔ ∀ m, P m :=
  ⟨fun h m => h fun _ => m, fun h v => h (v 0)⟩

/-! ### F1. Each record form holds as `rung_one/SPEC.md`, section 6.1, says -/

/-- **F1, form R1.** `X belongs to K .` holds exactly when the member `X`
stands for belongs to the member `K` stands for. -/
theorem F1_R1_belongs (M : Structure T) (X K : T) :
    (Record.belongs X K).HoldsIn M ↔ M.belongs (M.standsFor X) (M.standsFor K) := by
  simp [Record.belongs, Record.holdsIn_clause_single]

/-- **F1, form R2.** `S V O ... .` holds exactly when the list of members the
participants stand for is in the set for `V`. -/
theorem F1_R2_occurs (M : Structure T) (V : T) (ps : List T) :
    (Record.occurs V ps).HoldsIn M ↔ M.rel V (ps.map M.standsFor) := by
  simp [Record.occurs, Record.holdsIn_clause_single]

/-- **F1, form R3**, for a belonging. `not X belongs to K .` holds exactly when
the belonging fails. -/
theorem F1_R3_notBelongs (M : Structure T) (X K : T) :
    (Record.notBelongs X K).HoldsIn M ↔ ¬ M.belongs (M.standsFor X) (M.standsFor K) := by
  simp [Record.notBelongs, Record.holdsIn_clause_single]

/-- **F1, form R3**, for an occurrence. `not S V O ... .` holds exactly when
the occurrence fails. -/
theorem F1_R3_notOccurs (M : Structure T) (V : T) (ps : List T) :
    (Record.notOccurs V ps).HoldsIn M ↔ ¬ M.rel V (ps.map M.standsFor) := by
  simp [Record.notOccurs, Record.holdsIn_clause_single]

/-- **F1, form R4.** `every K V O ... .` holds exactly when, for every member
`m` that belongs to the member `K` stands for, the list `(m, O, ...)` is in the
set for `V`. -/
theorem F1_R4_everyOccurs (M : Structure T) (K V : T) (os : List T) :
    (Record.everyOccurs K V os).HoldsIn M ↔
      ∀ m, M.belongs m (M.standsFor K) → M.rel V (m :: os.map M.standsFor) := by
  simp only [Record.everyOccurs, Record.holdsIn_clause_pair, Literal.holdsIn_atom,
    Literal.holdsIn_denial, Atom.holdsIn_belongs, Atom.holdsIn_rel, Structure.value_tok,
    Structure.value_var, List.map_cons,
    Structure.map_value_map_tok]
  rw [forall_choice_zero (fun m =>
    ¬ M.belongs m (M.standsFor K) ∨ M.rel V (m :: os.map M.standsFor))]
  exact forall_congr' fun m => imp_iff_not_or.symm

/-- **F1, form R4.** `every K belongs to J .` holds exactly when every member
that belongs to the member `K` stands for belongs to the member `J` stands for. -/
theorem F1_R4_everyBelongs (M : Structure T) (K J : T) :
    (Record.everyBelongs K J).HoldsIn M ↔
      ∀ m, M.belongs m (M.standsFor K) → M.belongs m (M.standsFor J) := by
  simp only [Record.everyBelongs, Record.holdsIn_clause_pair, Literal.holdsIn_atom,
    Literal.holdsIn_denial, Atom.holdsIn_belongs, Structure.value_tok,
    Structure.value_var]
  rw [forall_choice_zero (fun m =>
    ¬ M.belongs m (M.standsFor K) ∨ M.belongs m (M.standsFor J))]
  exact forall_congr' fun m => imp_iff_not_or.symm

/-- **F1, form R4.** `no K V O ... .` holds exactly when, for every member `m`
that belongs to the member `K` stands for, the list `(m, O, ...)` is not in the
set for `V`. -/
theorem F1_R4_noOccurs (M : Structure T) (K V : T) (os : List T) :
    (Record.noOccurs K V os).HoldsIn M ↔
      ∀ m, M.belongs m (M.standsFor K) → ¬ M.rel V (m :: os.map M.standsFor) := by
  simp only [Record.noOccurs, Record.holdsIn_clause_pair,
    Literal.holdsIn_denial, Atom.holdsIn_belongs, Atom.holdsIn_rel, Structure.value_tok,
    Structure.value_var, List.map_cons,
    Structure.map_value_map_tok]
  rw [forall_choice_zero (fun m =>
    ¬ M.belongs m (M.standsFor K) ∨ ¬ M.rel V (m :: os.map M.standsFor))]
  exact forall_congr' fun m => imp_iff_not_or.symm

/-- **F1, form R4.** `no K belongs to J .` holds exactly when no member that
belongs to the member `K` stands for belongs to the member `J` stands for. -/
theorem F1_R4_noBelongs (M : Structure T) (K J : T) :
    (Record.noBelongs K J).HoldsIn M ↔
      ∀ m, M.belongs m (M.standsFor K) → ¬ M.belongs m (M.standsFor J) := by
  simp only [Record.noBelongs, Record.holdsIn_clause_pair,
    Literal.holdsIn_denial, Atom.holdsIn_belongs, Structure.value_tok,
    Structure.value_var]
  rw [forall_choice_zero (fun m =>
    ¬ M.belongs m (M.standsFor K) ∨ ¬ M.belongs m (M.standsFor J))]
  exact forall_congr' fun m => imp_iff_not_or.symm

/-- **F1, form R5.** `X is the same as Y .` holds exactly when the two tokens
stand for the same member. -/
theorem F1_R5_same (M : Structure T) (X Y : T) :
    (Record.same X Y).HoldsIn M ↔ M.standsFor X = M.standsFor Y := by
  simp [Record.same, Record.holdsIn_clause_single]

/-- **F1, form R5.** `X is not the same as Y .` holds exactly when the two
tokens do not stand for the same member. -/
theorem F1_R5_notSame (M : Structure T) (X Y : T) :
    (Record.notSame X Y).HoldsIn M ↔ M.standsFor X ≠ M.standsFor Y := by
  simp [Record.notSame, Record.holdsIn_clause_single]

/-- **F1, form R6.** `there are at least N K .` holds exactly when some `N`
distinct members belong to the member `K` stands for. A `Finset` is a finite
set, so its members are distinct. -/
theorem F1_R6_atLeast (M : Structure T) (n : ℕ) (K : T) :
    (Record.atLeast n K).HoldsIn M ↔
      ∃ s : Finset M.Member, s.card = n ∧ ∀ m ∈ s, M.belongs m (M.standsFor K) :=
  Iff.rfl

/-- **F1, form R6.** `there are at most N K .` holds exactly when every finite
set of members that belong to the member `K` stands for has at most `N`
members. -/
theorem F1_R6_atMost (M : Structure T) (n : ℕ) (K : T) :
    (Record.atMost n K).HoldsIn M ↔
      ∀ s : Finset M.Member, (∀ m ∈ s, M.belongs m (M.standsFor K)) → s.card ≤ n :=
  Iff.rfl

/-- "At most `n`" holds exactly when "at least `n + 1`" fails. -/
theorem atMost_iff_not_atLeast_succ (M : Structure T) (n : ℕ) (K : T) :
    (Record.atMost n K).HoldsIn M ↔ ¬ (Record.atLeast (n + 1) K).HoldsIn M := by
  constructor
  · rintro h ⟨s, hcard, hs⟩
    have := h s hs
    omega
  · intro h s hs
    by_contra hlt
    obtain ⟨t, hts, htcard⟩ := Finset.exists_subset_card_eq (s := s) (n := n + 1) (by omega)
    exact h ⟨t, htcard, fun m hm => hs m (hts hm)⟩

/-- If at least `n + 1` members belong to `K`, then at least `n` do. -/
theorem atLeast_of_atLeast_succ (M : Structure T) (n : ℕ) (K : T)
    (h : (Record.atLeast (n + 1) K).HoldsIn M) : (Record.atLeast n K).HoldsIn M := by
  obtain ⟨s, hcard, hs⟩ := h
  obtain ⟨t, hts, htcard⟩ := Finset.exists_subset_card_eq (s := s) (n := n) (by omega)
  exact ⟨t, htcard, fun m hm => hs m (hts hm)⟩

/-- **F1, form R7.** `if A and A ... then H or H ... .` holds exactly when, for
every choice of members for the variables, if all the conditions hold then at
least one of the conclusions holds. -/
theorem F1_R7_rule (M : Structure T) (conditions conclusions : List (Literal T)) :
    (Record.rule conditions conclusions).HoldsIn M ↔
      ∀ v : ℕ → M.Member, (∀ a ∈ conditions, a.HoldsIn M v) →
        ∃ h ∈ conclusions, h.HoldsIn M v := by
  unfold Record.rule
  refine forall_congr' fun v => ?_
  constructor
  · rintro ⟨l, hl, hlh⟩ hall
    rcases List.mem_append.mp hl with hl | hl
    · obtain ⟨a, ha, rfl⟩ := List.mem_map.mp hl
      exact absurd (hall a ha) ((Literal.holdsIn_negate M v a).mp hlh)
    · exact ⟨l, hl, hlh⟩
  · intro h
    by_cases hall : ∀ a ∈ conditions, a.HoldsIn M v
    · obtain ⟨l, hl, hlh⟩ := h hall
      exact ⟨l, List.mem_append_right _ hl, hlh⟩
    · push Not at hall
      obtain ⟨a, ha, hna⟩ := hall
      exact ⟨a.negate, List.mem_append_left _ (List.mem_map_of_mem ha),
        (Literal.holdsIn_negate M v a).mpr hna⟩

/-- **F1, form R7 with `never`.** `if A and A ... then never .` holds exactly
when, for every choice of members for the variables, the conditions do not all
hold. -/
theorem F1_R7_never (M : Structure T) (conditions : List (Literal T)) :
    (Record.never conditions).HoldsIn M ↔
      ∀ v : ℕ → M.Member, ¬ ∀ a ∈ conditions, a.HoldsIn M v := by
  unfold Record.never
  rw [F1_R7_rule]
  refine forall_congr' fun v => ?_
  constructor
  · intro h hall
    obtain ⟨l, hl, -⟩ := h hall
    exact absurd hl List.not_mem_nil
  · intro h hall
    exact absurd hall h

/-! ### F1. L1 is a frame -/

/-- **F1. L1 is a frame** (`lean/SPEC.md`, section 5.2). The structures are the
L1 structures, the records are the L1 records, and the items are records too.
Which records count as items (clause 7.1) plays no part at this stage. -/
abbrev frame (T : Type) : Frame.{1, 0, 0} where
  Structure := Structure T
  Record := Record T
  Item := Record T
  recHolds r M := r.HoldsIn M
  itemHolds i M := i.HoldsIn M

/-- In the L1 frame, "the record holds in the structure" is the reading of
`rung_one/SPEC.md`, section 6.1. -/
@[simp] theorem frame_recHolds (r : Record T) (M : Structure T) :
    (frame T).recHolds r M ↔ r.HoldsIn M := Iff.rfl

/-- In the L1 frame, "the item holds in the structure" is the same reading, since
items are records. -/
@[simp] theorem frame_itemHolds (i : Record T) (M : Structure T) :
    (frame T).itemHolds i M ↔ i.HoldsIn M := Iff.rfl

/-- The **default space** (clause 1.5): the set of all L1 structures. It admits
no law that the records do not state. -/
def defaultSpace (T : Type) : (frame T).Space := Set.univ

/-- Every L1 structure is in the default space (clause 1.5). -/
@[simp] theorem mem_defaultSpace (M : Structure T) : M ∈ defaultSpace T :=
  Set.mem_univ M

/-- The **space under a named assumption** (`rung_one/SPEC.md`, section 6.2).
A named assumption is a set of records. Its space is the set of structures in
which those records hold. -/
def assumedSpace (A : Set (Record T)) : (frame T).Space :=
  {M | (frame T).Fits M A}

/-- A structure is in the space under an assumption exactly when the
assumption's records hold in it. -/
@[simp] theorem mem_assumedSpace (A : Set (Record T)) (M : Structure T) :
    M ∈ assumedSpace A ↔ (frame T).Fits M A := Iff.rfl

/-- The space under a named assumption is narrower than the default space. -/
theorem assumedSpace_narrower (A : Set (Record T)) :
    (frame T).Narrower (assumedSpace A) (defaultSpace T) :=
  fun M _ => mem_defaultSpace M

/-- A body agrees in the space under an assumption exactly when the body and
the assumption's records, taken together, agree in the default space. -/
theorem agrees_assumedSpace_iff (A B : Set (Record T)) :
    (frame T).Agrees (assumedSpace A) B ↔ (frame T).Agrees (defaultSpace T) (B ∪ A) := by
  constructor
  · rintro ⟨M, hMA, hMB⟩
    exact ⟨M, mem_defaultSpace M, Frame.fits_union.mpr ⟨hMB, hMA⟩⟩
  · rintro ⟨M, -, hM⟩
    obtain ⟨hMB, hMA⟩ := Frame.fits_union.mp hM
    exact ⟨M, hMA, hMB⟩

/-! ### The statuses in the default space, written out -/

/-- An item is derivable in the default space when it holds in every structure
that fits the body. -/
theorem derivable_default_iff (B : Set (Record T)) (i : Record T) :
    (frame T).Derivable (defaultSpace T) B i ↔
      ∀ M : Structure T, (frame T).Fits M B → i.HoldsIn M :=
  ⟨fun h M hfit => h M (mem_defaultSpace M) hfit, fun h M _ hfit => h M hfit⟩

/-- An item is excluded in the default space when it fails in every structure
that fits the body. -/
theorem excluded_default_iff (B : Set (Record T)) (i : Record T) :
    (frame T).Excluded (defaultSpace T) B i ↔
      ∀ M : Structure T, (frame T).Fits M B → ¬ i.HoldsIn M :=
  ⟨fun h M hfit => h M (mem_defaultSpace M) hfit, fun h M _ hfit => h M hfit⟩

/-- To show that an item is independent in the default space, exhibit one
structure that fits the body in which it holds and one in which it fails. -/
theorem independent_default_of (B : Set (Record T)) (i : Record T)
    (M₁ M₂ : Structure T) (h₁ : (frame T).Fits M₁ B) (hi₁ : i.HoldsIn M₁)
    (h₂ : (frame T).Fits M₂ B) (hi₂ : ¬ i.HoldsIn M₂) :
    (frame T).Independent (defaultSpace T) B i :=
  ⟨⟨M₁, mem_defaultSpace M₁, h₁, hi₁⟩, ⟨M₂, mem_defaultSpace M₂, h₂, hi₂⟩⟩

end L1

end MeaningTheory
