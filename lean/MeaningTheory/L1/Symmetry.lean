/-
L1, part four: symmetries of a body, whom "I" names, and counterparts.

Sources: `meaning_theory/RULINGS.md`, clauses 4.2 and 5.2;
`rung_one/SPEC.md`, section 7.1 (W7) and section 7.7;
`lean/SPEC.md`, statements F3, F4 and F5.
-/
import MeaningTheory.L1.Recoding

namespace MeaningTheory

namespace L1

variable {T T' : Type}

/-- A **symmetry of a body in the sense of tokens** (`rung_one/SPEC.md`, W7).
A one-to-one exchange of tokens, relation words included, that maps the set of
the body's records onto itself. -/
def IsTokenSymmetry (π : Equiv.Perm T) (B : Set (Record T)) : Prop :=
  Record.map π '' B = B

/-- A symmetry in the sense of tokens, read backwards, is one too. -/
theorem IsTokenSymmetry.symm {π : Equiv.Perm T} {B : Set (Record T)}
    (h : IsTokenSymmetry π B) : IsTokenSymmetry π.symm B := by
  have h1 : (Record.mapEquiv π).symm '' (Record.mapEquiv π '' B) = B :=
    (Record.mapEquiv π).symm_image_image B
  have h2 : Record.mapEquiv π '' B = B := h
  rw [h2] at h1
  exact h1

/-! ### F3. A symmetry in the sense of tokens is a symmetry in the sense of frames -/

/-- **F3, first part.** If a one-to-one exchange of tokens maps the records of
a body onto themselves, it is a symmetry of that body in the default space. -/
theorem F3_token_symmetry_is_frame_symmetry {π : Equiv.Perm T} {B : Set (Record T)}
    (hB : IsTokenSymmetry π B) :
    (tokenRecoding π).IsSymmetry (defaultSpace T) B :=
  ⟨hB, F2_exchange_of_tokens_maps_default_space π⟩

/-- An exchange of tokens that maps the records of a named assumption onto
themselves maps the space under that assumption onto itself. -/
theorem recode_image_assumedSpace {π : Equiv.Perm T} {A : Set (Record T)}
    (hA : IsTokenSymmetry π A) :
    (tokenRecoding π).strMap '' assumedSpace A = assumedSpace A := by
  have hfits : ∀ M : Structure T,
      (frame T).Fits (M.recode π) A ↔ (frame T).Fits M A := by
    intro M
    have h := (tokenRecoding π).fits_iff M A
    have hA' : (tokenRecoding π).recMap '' A = A := hA
    rw [hA'] at h
    exact h
  apply Set.Subset.antisymm
  · rintro _ ⟨M, hM, rfl⟩
    exact (hfits M).mpr hM
  · intro N hN
    refine ⟨N.recode π.symm, ?_, Structure.recode_recode_symm π N⟩
    have h := hfits (N.recode π.symm)
    rw [Structure.recode_recode_symm] at h
    exact h.mp hN

/-- **F3, second part.** If the exchange also maps the records of a named
assumption onto themselves, it is a symmetry of the body in the assumed space. -/
theorem F3_token_symmetry_is_frame_symmetry_under_assumption {π : Equiv.Perm T}
    {A B : Set (Record T)} (hB : IsTokenSymmetry π B) (hA : IsTokenSymmetry π A) :
    (tokenRecoding π).IsSymmetry (assumedSpace A) B :=
  ⟨hB, recode_image_assumedSpace hA⟩

/-! ### F4. Whom "I" names -/

/-- **F4, first part** (clause 5.2, second sentence). Let a symmetry of a body
leave the token `I` in place and carry the token `a` to the token `b`. Then
"`I` is the same as `a`" and "`I` is the same as `b`" have the same status.

The space may be the default space or the space under an assumption: by F3 the
hypothesis holds in either case for a symmetry in the sense of tokens. -/
theorem F4_whom_I_names_same_status {π : Equiv.Perm T} {S : (frame T).Space}
    {B : Set (Record T)} (hsym : (tokenRecoding π).IsSymmetry S B) {I a b : T}
    (hI : π I = I) (hab : π a = b) :
    ((frame T).Derivable S B (Record.same I a) ↔
        (frame T).Derivable S B (Record.same I b)) ∧
      ((frame T).Excluded S B (Record.same I a) ↔
        (frame T).Excluded S B (Record.same I b)) ∧
      ((frame T).Independent S B (Record.same I a) ↔
        (frame T).Independent S B (Record.same I b)) := by
  apply (tokenRecoding π).E3_symmetry_preserves_statuses hsym
  show (Record.same I a).map π = Record.same I b
  rw [Record.map_same, hI, hab]

/-- **F4, second part** (clause 5.2: the records "always leave it open among
elements that a symmetry of the body exchanges"). If moreover "`a` is the same
as `b`" is not derivable, then "`I` is the same as `a`" is not derivable. -/
theorem F4_whom_I_names_not_derivable {π : Equiv.Perm T} {S : (frame T).Space}
    {B : Set (Record T)} (hsym : (tokenRecoding π).IsSymmetry S B) {I a b : T}
    (hI : π I = I) (hab : π a = b)
    (hne : ¬ (frame T).Derivable S B (Record.same a b)) :
    ¬ (frame T).Derivable S B (Record.same I a) := by
  intro hIa
  have hIb := (F4_whom_I_names_same_status hsym hI hab).1.mp hIa
  apply hne
  intro M hM hfit
  have h1 : M.standsFor I = M.standsFor a := (F1_R5_same M I a).mp (hIa M hM hfit)
  have h2 : M.standsFor I = M.standsFor b := (F1_R5_same M I b).mp (hIb M hM hfit)
  exact (F1_R5_same M a b).mpr (h1.symm.trans h2)

/-- F4 in the default space, for a symmetry in the sense of tokens. -/
theorem F4_whom_I_names_default {π : Equiv.Perm T} {B : Set (Record T)}
    (hB : IsTokenSymmetry π B) {I a b : T} (hI : π I = I) (hab : π a = b) :
    (((frame T).Derivable (defaultSpace T) B (Record.same I a) ↔
          (frame T).Derivable (defaultSpace T) B (Record.same I b)) ∧
        ((frame T).Excluded (defaultSpace T) B (Record.same I a) ↔
          (frame T).Excluded (defaultSpace T) B (Record.same I b)) ∧
        ((frame T).Independent (defaultSpace T) B (Record.same I a) ↔
          (frame T).Independent (defaultSpace T) B (Record.same I b))) ∧
      (¬ (frame T).Derivable (defaultSpace T) B (Record.same a b) →
        ¬ (frame T).Derivable (defaultSpace T) B (Record.same I a)) :=
  ⟨F4_whom_I_names_same_status (F3_token_symmetry_is_frame_symmetry hB) hI hab,
    F4_whom_I_names_not_derivable (F3_token_symmetry_is_frame_symmetry hB) hI hab⟩

/-! ### F5. Counterparts -/

/-- Exchanging tokens twice is exchanging them once by the combined exchange. -/
theorem Record.map_trans_image {T'' : Type} (e : T ≃ T') (e' : T' ≃ T'')
    (B : Set (Record T)) :
    Record.map (e.trans e') '' B = Record.map e' '' (Record.map e '' B) := by
  rw [← Set.image_comp]
  congr 1
  funext r
  simp

/-- **F5. Counterparts** (clause 4.2, second sentence). Let a body and a
recoding of it be given, and let a symmetry of the body move the token `a`.
Then there are two one-to-one exchanges of tokens, each carrying the records
of the body onto the records of the recoded body, that send `a` to different
tokens. So the counterpart of `a` is not fixed. -/
theorem F5_counterpart_not_fixed (e : T ≃ T') (B : Set (Record T))
    {σ : Equiv.Perm T} (hσ : IsTokenSymmetry σ B) {a : T} (ha : σ a ≠ a) :
    ∃ e₁ e₂ : T ≃ T',
      Record.map e₁ '' B = Record.map e '' B ∧
        Record.map e₂ '' B = Record.map e '' B ∧ e₁ a ≠ e₂ a := by
  refine ⟨e, σ.trans e, rfl, ?_, ?_⟩
  · have hσ' : Record.map σ '' B = B := hσ
    rw [Record.map_trans_image, hσ']
  · intro h
    apply ha
    have h' : e a = e (σ a) := h
    exact (e.injective h').symm

/-- The converse of F5. If no symmetry of the body moves the token `a`, then
every one-to-one exchange of tokens that carries the records of the body onto
the records of the recoded body sends `a` to the same token. So the
counterpart of `a` is fixed exactly when no symmetry of the body moves it. -/
theorem counterpart_fixed_iff_no_symmetry_moves (e : T ≃ T') (B : Set (Record T))
    (a : T) :
    (∀ e₁ e₂ : T ≃ T', Record.map e₁ '' B = Record.map e '' B →
        Record.map e₂ '' B = Record.map e '' B → e₁ a = e₂ a) ↔
      ∀ σ : Equiv.Perm T, IsTokenSymmetry σ B → σ a = a := by
  constructor
  · intro h σ hσ
    by_contra ha
    obtain ⟨e₁, e₂, h₁, h₂, hne⟩ := F5_counterpart_not_fixed e B hσ ha
    exact hne (h e₁ e₂ h₁ h₂)
  · intro h e₁ e₂ h₁ h₂
    have hsym : IsTokenSymmetry (e₂.trans e₁.symm) B := by
      show Record.map (e₂.trans e₁.symm) '' B = B
      rw [Record.map_trans_image, h₂, ← h₁]
      exact (Record.mapEquiv e₁).symm_image_image B
    have h' : e₁.symm (e₂ a) = a := h _ hsym
    have h'' := congrArg e₁ h'
    rw [Equiv.apply_symm_apply] at h''
    exact h''.symm

end L1

end MeaningTheory
