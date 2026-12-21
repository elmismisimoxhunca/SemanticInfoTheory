/-
L1, part three: exchanging tokens is a recoding.

Sources: `meaning_theory/RULINGS.md`, clause 4.2, first sentence;
`rung_one/SPEC.md`, section 7.7 ("Recoding"); `lean/SPEC.md`, statement F2.

A one-to-one exchange of tokens is a one-to-one correspondence `e : T ≃ T'`
between two types of tokens. The case `T' = T` is an exchange of the tokens of
one language among themselves.
-/
import MeaningTheory.L1.Semantics
import MeaningTheory.Abstract.Recoding

namespace MeaningTheory

namespace L1

variable {T T' : Type}

/-- A structure read through an exchange of tokens. The members, the belonging
relation and the relations are unchanged. Each new token stands for what the
token it replaces stood for, and has that token's relation. -/
abbrev Structure.recode (e : T ≃ T') (M : Structure T) : Structure T' where
  Member := M.Member
  nonempty := M.nonempty
  standsFor t := M.standsFor (e.symm t)
  belongs := M.belongs
  rel V := M.rel (e.symm V)

/-- A term stands for the same member before and after an exchange of tokens. -/
theorem Structure.value_recode (e : T ≃ T') (M : Structure T) (v : ℕ → M.Member)
    (x : Term T) : (M.recode e).value v (x.map e) = M.value v x := by
  cases x with
  | tok t =>
    show M.standsFor (e.symm (e t)) = M.standsFor t
    rw [Equiv.symm_apply_apply]
  | var n => rfl

/-- An atom holds exactly when the exchanged atom holds in the exchanged
structure. -/
theorem Atom.holdsIn_map_recode (e : T ≃ T') (M : Structure T) (v : ℕ → M.Member)
    (a : Atom T) : (a.map e).HoldsIn (M.recode e) v ↔ a.HoldsIn M v := by
  cases a with
  | belongs x k =>
    show M.belongs ((M.recode e).value v (x.map e)) ((M.recode e).value v (k.map e)) ↔
      M.belongs (M.value v x) (M.value v k)
    rw [Structure.value_recode, Structure.value_recode]
  | rel V args =>
    show M.rel (e.symm (e V)) ((args.map (Term.map e)).map ((M.recode e).value v)) ↔
      M.rel V (args.map (M.value v))
    have hval : (M.recode e).value v ∘ Term.map e = M.value v :=
      funext (Structure.value_recode e M v)
    rw [Equiv.symm_apply_apply, List.map_map, hval]
  | same x y =>
    show (M.recode e).value v (x.map e) = (M.recode e).value v (y.map e) ↔
      M.value v x = M.value v y
    rw [Structure.value_recode, Structure.value_recode]

/-- A literal holds exactly when the exchanged literal holds in the exchanged
structure. -/
theorem Literal.holdsIn_map_recode (e : T ≃ T') (M : Structure T) (v : ℕ → M.Member)
    (l : Literal T) : (l.map e).HoldsIn (M.recode e) v ↔ l.HoldsIn M v := by
  cases l with
  | atom a => exact Atom.holdsIn_map_recode e M v a
  | denial a => exact not_congr (Atom.holdsIn_map_recode e M v a)

/-- A record holds in a structure exactly when the exchanged record holds in
the exchanged structure. -/
theorem Record.holdsIn_map_recode (e : T ≃ T') (r : Record T) (M : Structure T) :
    (r.map e).HoldsIn (M.recode e) ↔ r.HoldsIn M := by
  cases r with
  | clause c =>
    show (∀ v : ℕ → M.Member, ∃ l ∈ c.map (Literal.map e), l.HoldsIn (M.recode e) v) ↔
      ∀ v : ℕ → M.Member, ∃ l ∈ c, l.HoldsIn M v
    refine forall_congr' fun v => ?_
    constructor
    · rintro ⟨l, hl, hlh⟩
      obtain ⟨l₀, hl₀, rfl⟩ := List.mem_map.mp hl
      exact ⟨l₀, hl₀, (Literal.holdsIn_map_recode e M v l₀).mp hlh⟩
    · rintro ⟨l, hl, hlh⟩
      exact ⟨l.map e, List.mem_map_of_mem hl, (Literal.holdsIn_map_recode e M v l).mpr hlh⟩
  | atLeast n K =>
    show (∃ s : Finset M.Member, s.card = n ∧
        ∀ m ∈ s, M.belongs m (M.standsFor (e.symm (e K)))) ↔
      ∃ s : Finset M.Member, s.card = n ∧ ∀ m ∈ s, M.belongs m (M.standsFor K)
    rw [Equiv.symm_apply_apply]
  | atMost n K =>
    show (∀ s : Finset M.Member,
        (∀ m ∈ s, M.belongs m (M.standsFor (e.symm (e K)))) → s.card ≤ n) ↔
      ∀ s : Finset M.Member, (∀ m ∈ s, M.belongs m (M.standsFor K)) → s.card ≤ n
    rw [Equiv.symm_apply_apply]

/-- Exchanging the tokens and exchanging them back gives the structure one
started with. -/
theorem Structure.recode_symm_recode (e : T ≃ T') (M : Structure T) :
    (M.recode e).recode e.symm = M := by
  cases M
  simp [Structure.recode]

/-- The same, in the other order. -/
theorem Structure.recode_recode_symm (e : T ≃ T') (N : Structure T') :
    (N.recode e.symm).recode e = N := by
  cases N
  simp [Structure.recode]

/-- A one-to-one exchange of tokens acts on structures as a one-to-one
correspondence. -/
def Structure.recodeEquiv (e : T ≃ T') : Structure T ≃ Structure T' where
  toFun := Structure.recode e
  invFun := Structure.recode e.symm
  left_inv := Structure.recode_symm_recode e
  right_inv := Structure.recode_recode_symm e

/-- The correspondence of structures sends a structure to the structure read
through the exchange. -/
@[simp] theorem Structure.recodeEquiv_apply (e : T ≃ T') (M : Structure T) :
    Structure.recodeEquiv e M = M.recode e := rfl

/-- **F2, first part** (clause 4.2). A one-to-one exchange of tokens gives a
recoding of the L1 frame: records and items are carried by replacing each
token, structures by reading them through the exchange. With `T' = T` this is
a recoding of the L1 frame onto itself. -/
def tokenRecoding (e : T ≃ T') : Recoding (frame T) (frame T') where
  recMap := Record.mapEquiv e
  itemMap := Record.mapEquiv e
  strMap := Structure.recodeEquiv e
  recHolds_iff r M := Record.holdsIn_map_recode e r M
  itemHolds_iff i M := Record.holdsIn_map_recode e i M

/-- The counterpart of a record is the record with each token replaced. -/
@[simp] theorem tokenRecoding_recMap (e : T ≃ T') (r : Record T) :
    (tokenRecoding e).recMap r = r.map e := rfl

/-- The counterpart of an item is the item with each token replaced. -/
@[simp] theorem tokenRecoding_itemMap (e : T ≃ T') (i : Record T) :
    (tokenRecoding e).itemMap i = i.map e := rfl

/-- The counterpart of a structure is the structure read through the exchange. -/
@[simp] theorem tokenRecoding_strMap (e : T ≃ T') (M : Structure T) :
    (tokenRecoding e).strMap M = M.recode e := rfl

/-- **F2, second part.** The recoding given by a one-to-one exchange of tokens
maps the default space onto the default space. -/
theorem F2_exchange_of_tokens_maps_default_space (e : T ≃ T') :
    (tokenRecoding e).strMap '' defaultSpace T = defaultSpace T' :=
  Set.image_univ_of_surjective (tokenRecoding e).strMap.surjective

/-- **F2, third part** (clause 4.2, first sentence). Statuses in the default
space are unchanged by recoding: an item is derivable, excluded or independent
of a body exactly when the recoded item is so of the recoded body. This is E1
applied to the recoding above. -/
theorem F2_statuses_unchanged_by_recoding (e : T ≃ T') (B : Set (Record T))
    (i : Record T) :
    ((frame T').Derivable (defaultSpace T') (Record.map e '' B) (i.map e) ↔
        (frame T).Derivable (defaultSpace T) B i) ∧
      ((frame T').Excluded (defaultSpace T') (Record.map e '' B) (i.map e) ↔
        (frame T).Excluded (defaultSpace T) B i) ∧
      ((frame T').Independent (defaultSpace T') (Record.map e '' B) (i.map e) ↔
        (frame T).Independent (defaultSpace T) B i) :=
  (tokenRecoding e).E1_recoding_preserves_statuses
    (F2_exchange_of_tokens_maps_default_space e) B i

/-- The companion to F2 for conflict: the statuses under conflict in the
default space are unchanged by recoding. This is E2 applied to the recoding
above. -/
theorem F2_statuses_under_conflict_unchanged_by_recoding (e : T ≃ T')
    (B : Set (Record T)) (i : Record T) :
    ((frame T').DerivableUnderConflict (defaultSpace T') (Record.map e '' B) (i.map e) ↔
        (frame T).DerivableUnderConflict (defaultSpace T) B i) ∧
      ((frame T').ExcludedUnderConflict (defaultSpace T') (Record.map e '' B) (i.map e) ↔
        (frame T).ExcludedUnderConflict (defaultSpace T) B i) ∧
      ((frame T').IndependentUnderConflict (defaultSpace T') (Record.map e '' B)
          (i.map e) ↔
        (frame T).IndependentUnderConflict (defaultSpace T) B i) :=
  ((tokenRecoding e).E2_recoding_preserves_conflict
    (F2_exchange_of_tokens_maps_default_space e) B).2.2 i

/-- The recoding given by a one-to-one exchange of tokens maps the space under
a named assumption onto the space under the recoded assumption. -/
theorem recode_image_assumedSpace_eq (e : T ≃ T') (A : Set (Record T)) :
    (tokenRecoding e).strMap '' assumedSpace A = assumedSpace (Record.map e '' A) := by
  apply Set.Subset.antisymm
  · rintro _ ⟨M, hM, rfl⟩
    exact ((tokenRecoding e).fits_iff M A).mpr hM
  · intro N hN
    refine ⟨N.recode e.symm, ?_, Structure.recode_recode_symm e N⟩
    have h := (tokenRecoding e).fits_iff (N.recode e.symm) A
    rw [tokenRecoding_strMap, Structure.recode_recode_symm] at h
    exact h.mp hN

/-- The companion to F2 for a named assumption: statuses under an assumption
are unchanged when the body, the item and the assumption are recoded
together. This is E1 applied to the same recoding. -/
theorem F2_statuses_under_assumption_unchanged_by_recoding (e : T ≃ T')
    (A B : Set (Record T)) (i : Record T) :
    ((frame T').Derivable (assumedSpace (Record.map e '' A)) (Record.map e '' B)
          (i.map e) ↔
        (frame T).Derivable (assumedSpace A) B i) ∧
      ((frame T').Excluded (assumedSpace (Record.map e '' A)) (Record.map e '' B)
          (i.map e) ↔
        (frame T).Excluded (assumedSpace A) B i) ∧
      ((frame T').Independent (assumedSpace (Record.map e '' A)) (Record.map e '' B)
          (i.map e) ↔
        (frame T).Independent (assumedSpace A) B i) :=
  (tokenRecoding e).E1_recoding_preserves_statuses (recode_image_assumedSpace_eq e A) B i

end L1

end MeaningTheory
