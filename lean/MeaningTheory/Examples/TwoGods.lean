/-
Decided case H2: the body `two_gods`.

Sources: `rung_one/SPEC.md`, section 9.4 (the body); the decided tables under
rulings 5 and 6 in `meaning_theory/RULINGS.md`; `lean/SPEC.md`, statement H2.
-/
import MeaningTheory.L1.Symmetry

namespace MeaningTheory

namespace L1

namespace Examples

open Record

/-- The body `two_gods` of `rung_one/SPEC.md`, section 9.4:
"g1 belongs to god. g2 belongs to god. I belongs to god. g1 on m1.
not g1 on m2. g2 on m2. not g2 on m1." -/
def twoGods : Set (Record String) :=
  {belongs "g1" "god", belongs "g2" "god", belongs "I" "god",
   occurs "on" ["g1", "m1"], notOccurs "on" ["g1", "m2"],
   occurs "on" ["g2", "m2"], notOccurs "on" ["g2", "m1"]}

/-- What it is for a structure to fit the body `two_gods`. -/
theorem fits_twoGods_iff (M : Structure String) :
    (frame String).Fits M twoGods ↔
      M.belongs (M.standsFor "g1") (M.standsFor "god") ∧
      M.belongs (M.standsFor "g2") (M.standsFor "god") ∧
      M.belongs (M.standsFor "I") (M.standsFor "god") ∧
      M.rel "on" [M.standsFor "g1", M.standsFor "m1"] ∧
      ¬ M.rel "on" [M.standsFor "g1", M.standsFor "m2"] ∧
      M.rel "on" [M.standsFor "g2", M.standsFor "m2"] ∧
      ¬ M.rel "on" [M.standsFor "g2", M.standsFor "m1"] := by
  simp [Frame.Fits, twoGods, F1_R1_belongs, F1_R2_occurs, F1_R3_notOccurs]

/-- A structure with two members, `0` and `1`. The tokens `g2` and `m2` stand
for `1`, and every other token, `I` included, for `0`. Every member belongs to
every member. A member is on itself and on nothing else. Here "I" names the
first god. -/
abbrev iAmFirstGod : Structure String where
  Member := Fin 2
  nonempty := ⟨0⟩
  standsFor t := if t = "g2" ∨ t = "m2" then 1 else 0
  belongs _ _ := True
  rel _ l := l = [0, 0] ∨ l = [1, 1]

/-- The same structure, except that `I` stands for `1`. Here "I" names the
second god. -/
abbrev iAmSecondGod : Structure String where
  Member := Fin 2
  nonempty := ⟨0⟩
  standsFor t := if t = "g2" ∨ t = "m2" ∨ t = "I" then 1 else 0
  belongs _ _ := True
  rel _ l := l = [0, 0] ∨ l = [1, 1]

/-- The structure in which "I" names the first god fits the body `two_gods`. -/
theorem iAmFirstGod_fits : (frame String).Fits iAmFirstGod twoGods := by
  rw [fits_twoGods_iff]
  simp

/-- The structure in which "I" names the second god fits the body `two_gods`. -/
theorem iAmSecondGod_fits : (frame String).Fits iAmSecondGod twoGods := by
  rw [fits_twoGods_iff]
  simp

/-- **H2.** "`g1` is the same as `g2`" is excluded: the records settle that
the gods are two. -/
theorem H2_gods_are_two :
    (frame String).Excluded (defaultSpace String) twoGods (same "g1" "g2") := by
  rw [excluded_default_iff]
  intro M hM hsame
  rw [fits_twoGods_iff] at hM
  rw [F1_R5_same] at hsame
  obtain ⟨-, -, -, h1, -, -, h4⟩ := hM
  rw [hsame] at h1
  exact h4 h1

/-- **H2.** "`I` is the same as `g1`" is independent. -/
theorem H2_I_is_g1_independent :
    (frame String).Independent (defaultSpace String) twoGods (same "I" "g1") := by
  refine independent_default_of twoGods _ iAmFirstGod iAmSecondGod iAmFirstGod_fits ?_
    iAmSecondGod_fits ?_
  · rw [F1_R5_same]
    simp
  · rw [F1_R5_same]
    simp

/-- The exchange of `g1` with `g2` and of `m1` with `m2`. -/
def exchangeGods : Equiv.Perm String :=
  (Equiv.swap "g1" "g2").trans (Equiv.swap "m1" "m2")

/-- **H2.** The exchange of `g1` with `g2` and `m1` with `m2` is a symmetry of
the body, in the sense of tokens. -/
theorem H2_exchange_is_token_symmetry : IsTokenSymmetry exchangeGods twoGods := by
  unfold IsTokenSymmetry twoGods
  simp only [Set.image_insert_eq, Set.image_singleton, map_belongs, map_occurs,
    map_notOccurs, List.map_cons, List.map_nil]
  have hg1 : exchangeGods "g1" = "g2" := by decide
  have hg2 : exchangeGods "g2" = "g1" := by decide
  have hm1 : exchangeGods "m1" = "m2" := by decide
  have hm2 : exchangeGods "m2" = "m1" := by decide
  have hI : exchangeGods "I" = "I" := by decide
  have hgod : exchangeGods "god" = "god" := by decide
  have hon : exchangeGods "on" = "on" := by decide
  rw [hg1, hg2, hm1, hm2, hI, hgod, hon]
  ext r
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff]
  tauto

/-- **H2.** The exchange is a symmetry of the body in the default space, in
the sense of frames. This is F3. -/
theorem H2_exchange_is_symmetry :
    (tokenRecoding exchangeGods).IsSymmetry (defaultSpace String) twoGods :=
  F3_token_symmetry_is_frame_symmetry H2_exchange_is_token_symmetry

/-- **H2.** "`I` is the same as `g2`" is independent. It follows from the
status of "`I` is the same as `g1`" by the symmetry, which is F4. -/
theorem H2_I_is_g2_independent :
    (frame String).Independent (defaultSpace String) twoGods (same "I" "g2") :=
  (F4_whom_I_names_same_status H2_exchange_is_symmetry (I := "I") (a := "g1") (b := "g2")
    (by decide) (by decide)).2.2.mp H2_I_is_g1_independent

/-! ### A symmetry does not force independence

A checked example for the report. Clause 5.2 says the records leave whom "I"
names open among elements that a symmetry exchanges. F4 gives that the two
items have the same status and that neither is derivable. The shared status
need not be "independent": here it is "excluded". -/

/-- The body `two_gods` with two further records: "`I` is not the same as
`g1`" and "`I` is not the same as `g2`". -/
def twoGodsAndAThird : Set (Record String) :=
  {belongs "g1" "god", belongs "g2" "god", belongs "I" "god",
   occurs "on" ["g1", "m1"], notOccurs "on" ["g1", "m2"],
   occurs "on" ["g2", "m2"], notOccurs "on" ["g2", "m1"],
   notSame "I" "g1", notSame "I" "g2"}

/-- Three members, `0`, `1` and `2`. The tokens `g2` and `m2` stand for `1`,
the token `I` for `2`, and every other token for `0`. Here "I" names a third
god. -/
abbrev iAmAThirdGod : Structure String where
  Member := Fin 3
  nonempty := ⟨0⟩
  standsFor t := if t = "g2" ∨ t = "m2" then 1 else if t = "I" then 2 else 0
  belongs _ _ := True
  rel _ l := l = [0, 0] ∨ l = [1, 1]

/-- The exchange of the two gods is still a symmetry of the enlarged body; the
body agrees; and "`I` is the same as `g1`" and "`I` is the same as `g2`" are
both excluded. So the status that a symmetry makes two such items share can be
"excluded". -/
theorem symmetry_with_both_items_excluded :
    IsTokenSymmetry exchangeGods twoGodsAndAThird ∧
      (frame String).Agrees (defaultSpace String) twoGodsAndAThird ∧
      (frame String).Excluded (defaultSpace String) twoGodsAndAThird (same "I" "g1") ∧
      (frame String).Excluded (defaultSpace String) twoGodsAndAThird (same "I" "g2") := by
  refine ⟨?_, ⟨iAmAThirdGod, mem_defaultSpace _, ?_⟩, ?_, ?_⟩
  · unfold IsTokenSymmetry twoGodsAndAThird
    simp only [Set.image_insert_eq, Set.image_singleton, map_belongs, map_occurs,
      map_notOccurs, map_notSame, List.map_cons, List.map_nil]
    have hg1 : exchangeGods "g1" = "g2" := by decide
    have hg2 : exchangeGods "g2" = "g1" := by decide
    have hm1 : exchangeGods "m1" = "m2" := by decide
    have hm2 : exchangeGods "m2" = "m1" := by decide
    have hI : exchangeGods "I" = "I" := by decide
    have hgod : exchangeGods "god" = "god" := by decide
    have hon : exchangeGods "on" = "on" := by decide
    rw [hg1, hg2, hm1, hm2, hI, hgod, hon]
    ext r
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff]
    tauto
  · simp [Frame.Fits, twoGodsAndAThird, F1_R1_belongs, F1_R2_occurs, F1_R3_notOccurs,
      F1_R5_notSame]
  · rw [excluded_default_iff]
    intro M hM hsame
    have hne : (notSame "I" "g1").HoldsIn M :=
      hM (notSame "I" "g1") (by simp [twoGodsAndAThird])
    rw [F1_R5_notSame] at hne
    rw [F1_R5_same] at hsame
    exact hne hsame
  · rw [excluded_default_iff]
    intro M hM hsame
    have hne : (notSame "I" "g2").HoldsIn M :=
      hM (notSame "I" "g2") (by simp [twoGodsAndAThird])
    rw [F1_R5_notSame] at hne
    rw [F1_R5_same] at hsame
    exact hne hsame

end Examples

end L1

end MeaningTheory
