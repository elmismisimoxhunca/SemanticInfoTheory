/-
Decided case H4: the body `genoveva`, the case of clause 1.9.

Sources: `rung_one/SPEC.md`, section 9.1 (the body, the two further records
and the four expected statuses); the table "How clause 1.9 decides the case of
Genoveva" in `meaning_theory/RULINGS.md`; `lean/SPEC.md`, statement H4.

The body as `rung_one/SPEC.md` writes it has five records. Two say that `P1`
and `P2` are planets. Two give the years of first sighting. One, the anchor,
takes the two planets to be one. As written it agrees. With two further
records it does not: that a first sighting has one year only, and that the two
years are two.
-/
import MeaningTheory.Abstract.Conflict
import MeaningTheory.Examples.Luna

namespace MeaningTheory

namespace L1

namespace Examples

open Record

/-! ### The records -/

/-- `P1 belongs to planet .` -/
def p1IsPlanet : Record String := belongs "P1" "planet"

/-- `P2 belongs to planet .` -/
def p2IsPlanet : Record String := belongs "P2" "planet"

/-- `P1 firstseen y1697 .` The novel's record. -/
def seenIn1697 : Record String := occurs "firstseen" ["P1", "y1697"]

/-- `P2 firstseen y1781 .` The astronomers' record. -/
def seenIn1781 : Record String := occurs "firstseen" ["P2", "y1781"]

/-- `P1 is the same as P2 .` The anchor. -/
def anchor : Record String := same "P1" "P2"

/-- `if ?p firstseen ?y and ?p firstseen ?z then ?y is the same as ?z .`
A first sighting has one year only. -/
def oneYearOnly : Record String :=
  rule [.atom (.rel "firstseen" [.var 0, .var 1]), .atom (.rel "firstseen" [.var 0, .var 2])]
    [.atom (.same (.var 1) (.var 2))]

/-- `y1697 is not the same as y1781 .` The two years are two. -/
def yearsAreTwo : Record String := notSame "y1697" "y1781"

/-- The body `genoveva` as `rung_one/SPEC.md`, section 9.1, writes it. -/
def genoveva : Set (Record String) :=
  {p1IsPlanet, p2IsPlanet, seenIn1697, seenIn1781, anchor}

/-- The body `genoveva` with the two further records. -/
def genovevaFull : Set (Record String) :=
  {p1IsPlanet, p2IsPlanet, seenIn1697, seenIn1781, anchor, oneYearOnly, yearsAreTwo}

/-! ### What each record says of a structure -/

/-- The record "`P1` belongs to planet" read in a structure (form R1). -/
@[simp] theorem p1IsPlanet_holdsIn (M : Structure String) :
    p1IsPlanet.HoldsIn M ↔ M.belongs (M.standsFor "P1") (M.standsFor "planet") :=
  F1_R1_belongs M _ _

/-- The record "`P2` belongs to planet" read in a structure (form R1). -/
@[simp] theorem p2IsPlanet_holdsIn (M : Structure String) :
    p2IsPlanet.HoldsIn M ↔ M.belongs (M.standsFor "P2") (M.standsFor "planet") :=
  F1_R1_belongs M _ _

/-- The novel's record read in a structure (form R2). -/
@[simp] theorem seenIn1697_holdsIn (M : Structure String) :
    seenIn1697.HoldsIn M ↔ M.rel "firstseen" [M.standsFor "P1", M.standsFor "y1697"] :=
  F1_R2_occurs M _ _

/-- The astronomers' record read in a structure (form R2). -/
@[simp] theorem seenIn1781_holdsIn (M : Structure String) :
    seenIn1781.HoldsIn M ↔ M.rel "firstseen" [M.standsFor "P2", M.standsFor "y1781"] :=
  F1_R2_occurs M _ _

/-- The anchor read in a structure (form R5): the two tokens stand for the same member. -/
@[simp] theorem anchor_holdsIn (M : Structure String) :
    anchor.HoldsIn M ↔ M.standsFor "P1" = M.standsFor "P2" :=
  F1_R5_same M _ _

/-- The record that the two years are two, read in a structure (form R5). -/
@[simp] theorem yearsAreTwo_holdsIn (M : Structure String) :
    yearsAreTwo.HoldsIn M ↔ M.standsFor "y1697" ≠ M.standsFor "y1781" :=
  F1_R5_notSame M _ _

/-- The record that a first sighting has one year only, read in a structure
(form R7): no member is first seen in two different years. -/
@[simp] theorem oneYearOnly_holdsIn (M : Structure String) :
    oneYearOnly.HoldsIn M ↔
      ∀ p y z : M.Member, M.rel "firstseen" [p, y] → M.rel "firstseen" [p, z] → y = z := by
  unfold oneYearOnly
  rw [F1_R7_rule]
  constructor
  · intro h p y z hy hz
    obtain ⟨l, hl, hlh⟩ := h (fun n => if n = 0 then p else if n = 1 then y else z) (by
      intro a ha
      rcases List.mem_cons.mp ha with rfl | ha
      · exact hy
      · rcases List.mem_cons.mp ha with rfl | ha
        · exact hz
        · exact absurd ha List.not_mem_nil)
    rcases List.mem_cons.mp hl with rfl | hl
    · exact hlh
    · exact absurd hl List.not_mem_nil
  · intro h v hall
    refine ⟨_, List.mem_cons_self, ?_⟩
    exact h (v 0) (v 1) (v 2) (hall _ List.mem_cons_self)
      (hall _ (List.mem_cons_of_mem _ List.mem_cons_self))

/-! ### The body as written agrees -/

/-- **H4, first part.** The body `genoveva`, as written, agrees in the default
space: the structure with one member fits it. -/
theorem H4_genoveva_agrees : (frame String).Agrees (defaultSpace String) genoveva := by
  refine ⟨oneMember, mem_defaultSpace _, ?_⟩
  simp [Frame.Fits, genoveva]

/-! ### With the two further records it does not agree -/

/-- No structure makes the two sightings, the anchor and the two further
records hold together. -/
theorem genoveva_conflict (M : Structure String) (h3 : seenIn1697.HoldsIn M)
    (h4 : seenIn1781.HoldsIn M) (h5 : anchor.HoldsIn M) (h6 : oneYearOnly.HoldsIn M)
    (h7 : yearsAreTwo.HoldsIn M) : False := by
  rw [seenIn1697_holdsIn] at h3
  rw [seenIn1781_holdsIn] at h4
  rw [anchor_holdsIn] at h5
  rw [oneYearOnly_holdsIn] at h6
  rw [yearsAreTwo_holdsIn] at h7
  rw [← h5] at h4
  exact h7 (h6 _ _ _ h3 h4)

/-- **H4, second part.** With the two further records, the body does not agree
in the default space. -/
theorem H4_genovevaFull_does_not_agree :
    ¬ (frame String).Agrees (defaultSpace String) genovevaFull := by
  rintro ⟨M, -, hM⟩
  have hmem : ∀ r, r ∈ genovevaFull → r.HoldsIn M := hM
  exact genoveva_conflict M (hmem _ (by simp [genovevaFull])) (hmem _ (by simp [genovevaFull]))
    (hmem _ (by simp [genovevaFull])) (hmem _ (by simp [genovevaFull]))
    (hmem _ (by simp [genovevaFull]))

/-! ### The five largest agreeing sets

Each leaves out one of the five records that take part in the conflict. -/

/-- The full body without the novel's sighting. -/
def withoutSeenIn1697 : Set (Record String) :=
  {p1IsPlanet, p2IsPlanet, seenIn1781, anchor, oneYearOnly, yearsAreTwo}

/-- The full body without the astronomers' sighting. -/
def withoutSeenIn1781 : Set (Record String) :=
  {p1IsPlanet, p2IsPlanet, seenIn1697, anchor, oneYearOnly, yearsAreTwo}

/-- The full body without the anchor. -/
def withoutAnchor : Set (Record String) :=
  {p1IsPlanet, p2IsPlanet, seenIn1697, seenIn1781, oneYearOnly, yearsAreTwo}

/-- The full body without the record that a first sighting has one year only. -/
def withoutOneYearOnly : Set (Record String) :=
  {p1IsPlanet, p2IsPlanet, seenIn1697, seenIn1781, anchor, yearsAreTwo}

/-- The full body without the record that the two years are two. -/
def withoutYearsAreTwo : Set (Record String) :=
  {p1IsPlanet, p2IsPlanet, seenIn1697, seenIn1781, anchor, oneYearOnly}

/-- Two members, `0` and `1`. `y1697` stands for `0`, every other token for
`1`. The one planet was first seen in 1781 and in no other year. -/
abbrev seenOnlyIn1781 : Structure String where
  Member := Fin 2
  nonempty := ⟨0⟩
  standsFor t := if t = "y1697" then 0 else 1
  belongs _ _ := True
  rel _ l := l = [1, 1]

/-- Two members, `0` and `1`. `y1781` stands for `0`, every other token for
`1`. The one planet was first seen in 1697 and in no other year. -/
abbrev seenOnlyIn1697 : Structure String where
  Member := Fin 2
  nonempty := ⟨0⟩
  standsFor t := if t = "y1781" then 0 else 1
  belongs _ _ := True
  rel _ l := l = [1, 1]

/-- Two members, `0` and `1`. `P2` and `y1781` stand for `1`, every other token
for `0`. There are two planets, each first seen in its own year. -/
abbrev twoPlanets : Structure String where
  Member := Fin 2
  nonempty := ⟨0⟩
  standsFor t := if t = "P2" ∨ t = "y1781" then 1 else 0
  belongs _ _ := True
  rel _ l := l = [0, 0] ∨ l = [1, 1]

/-- Two members, `0` and `1`. `y1781` stands for `1`, every other token for
`0`. The one planet was first seen in both years. -/
abbrev seenInBothYears : Structure String where
  Member := Fin 2
  nonempty := ⟨0⟩
  standsFor t := if t = "y1781" then 1 else 0
  belongs _ _ := True
  rel _ _ := True

/-- The structure `seenOnlyIn1781` fits the full body without the novel's sighting. -/
theorem seenOnlyIn1781_fits : (frame String).Fits seenOnlyIn1781 withoutSeenIn1697 := by
  simp [Frame.Fits, withoutSeenIn1697]

/-- The structure `seenOnlyIn1697` fits the full body without the astronomers'
sighting. -/
theorem seenOnlyIn1697_fits : (frame String).Fits seenOnlyIn1697 withoutSeenIn1781 := by
  simp [Frame.Fits, withoutSeenIn1781]

/-- The structure `twoPlanets` fits the full body without the anchor. -/
theorem twoPlanets_fits : (frame String).Fits twoPlanets withoutAnchor := by
  simp [Frame.Fits, withoutAnchor]

/-- The structure `seenInBothYears` fits the full body without the record that a
first sighting has one year only. -/
theorem seenInBothYears_fits : (frame String).Fits seenInBothYears withoutOneYearOnly := by
  simp [Frame.Fits, withoutOneYearOnly]

/-- The structure with one member fits the full body without the record that the
two years are two. -/
theorem oneMember_fits_withoutYearsAreTwo :
    (frame String).Fits oneMember withoutYearsAreTwo := by
  simp [Frame.Fits, withoutYearsAreTwo]

/-- A set between one of the five sets and the full body, if it agrees, cannot
contain the record that the smaller set leaves out. This is the step that
makes each of the five sets a largest agreeing set. -/
theorem largestAgreeing_of_leaves_out {A : Set (Record String)} {r : Record String}
    (hAB : A ⊆ genovevaFull) (hag : (frame String).Agrees (defaultSpace String) A)
    (hrest : ∀ x ∈ genovevaFull, x = r ∨ x ∈ A)
    (hfull : insert r A = genovevaFull) :
    (frame String).LargestAgreeing (defaultSpace String) genovevaFull A := by
  refine ⟨hAB, hag, ?_⟩
  intro A' hAA' hA'B hA'ag
  refine Set.Subset.antisymm ?_ hAA'
  intro x hx
  rcases hrest x (hA'B hx) with rfl | hxA
  · exfalso
    apply H4_genovevaFull_does_not_agree
    refine hA'ag.mono_body ?_
    rw [← hfull]
    exact Set.insert_subset hx hAA'
  · exact hxA

/-- The full body without the novel's sighting is a largest agreeing set
(clause 1.9). -/
theorem withoutSeenIn1697_largest :
    (frame String).LargestAgreeing (defaultSpace String) genovevaFull withoutSeenIn1697 := by
  refine largestAgreeing_of_leaves_out (r := seenIn1697) ?_
    ⟨_, mem_defaultSpace _, seenOnlyIn1781_fits⟩ ?_ ?_
  · intro x; simp only [withoutSeenIn1697, genovevaFull, Set.mem_insert_iff,
      Set.mem_singleton_iff]; tauto
  · intro x; simp only [withoutSeenIn1697, genovevaFull, Set.mem_insert_iff,
      Set.mem_singleton_iff]; tauto
  · ext x; simp only [withoutSeenIn1697, genovevaFull, Set.mem_insert_iff,
      Set.mem_singleton_iff]; tauto

/-- The full body without the astronomers' sighting is a largest agreeing set
(clause 1.9). -/
theorem withoutSeenIn1781_largest :
    (frame String).LargestAgreeing (defaultSpace String) genovevaFull withoutSeenIn1781 := by
  refine largestAgreeing_of_leaves_out (r := seenIn1781) ?_
    ⟨_, mem_defaultSpace _, seenOnlyIn1697_fits⟩ ?_ ?_
  · intro x; simp only [withoutSeenIn1781, genovevaFull, Set.mem_insert_iff,
      Set.mem_singleton_iff]; tauto
  · intro x; simp only [withoutSeenIn1781, genovevaFull, Set.mem_insert_iff,
      Set.mem_singleton_iff]; tauto
  · ext x; simp only [withoutSeenIn1781, genovevaFull, Set.mem_insert_iff,
      Set.mem_singleton_iff]; tauto

/-- The full body without the anchor is a largest agreeing set (clause 1.9). -/
theorem withoutAnchor_largest :
    (frame String).LargestAgreeing (defaultSpace String) genovevaFull withoutAnchor := by
  refine largestAgreeing_of_leaves_out (r := anchor) ?_
    ⟨_, mem_defaultSpace _, twoPlanets_fits⟩ ?_ ?_
  · intro x; simp only [withoutAnchor, genovevaFull, Set.mem_insert_iff,
      Set.mem_singleton_iff]; tauto
  · intro x; simp only [withoutAnchor, genovevaFull, Set.mem_insert_iff,
      Set.mem_singleton_iff]; tauto
  · ext x; simp only [withoutAnchor, genovevaFull, Set.mem_insert_iff,
      Set.mem_singleton_iff]; tauto

/-- The full body without the record that a first sighting has one year only is
a largest agreeing set (clause 1.9). -/
theorem withoutOneYearOnly_largest :
    (frame String).LargestAgreeing (defaultSpace String) genovevaFull withoutOneYearOnly := by
  refine largestAgreeing_of_leaves_out (r := oneYearOnly) ?_
    ⟨_, mem_defaultSpace _, seenInBothYears_fits⟩ ?_ ?_
  · intro x; simp only [withoutOneYearOnly, genovevaFull, Set.mem_insert_iff,
      Set.mem_singleton_iff]; tauto
  · intro x; simp only [withoutOneYearOnly, genovevaFull, Set.mem_insert_iff,
      Set.mem_singleton_iff]; tauto
  · ext x; simp only [withoutOneYearOnly, genovevaFull, Set.mem_insert_iff,
      Set.mem_singleton_iff]; tauto

/-- The full body without the record that the two years are two is a largest
agreeing set (clause 1.9). -/
theorem withoutYearsAreTwo_largest :
    (frame String).LargestAgreeing (defaultSpace String) genovevaFull withoutYearsAreTwo := by
  refine largestAgreeing_of_leaves_out (r := yearsAreTwo) ?_
    ⟨_, mem_defaultSpace _, oneMember_fits_withoutYearsAreTwo⟩ ?_ ?_
  · intro x; simp only [withoutYearsAreTwo, genovevaFull, Set.mem_insert_iff,
      Set.mem_singleton_iff]; tauto
  · intro x; simp only [withoutYearsAreTwo, genovevaFull, Set.mem_insert_iff,
      Set.mem_singleton_iff]; tauto
  · ext x; simp only [withoutYearsAreTwo, genovevaFull, Set.mem_insert_iff,
      Set.mem_singleton_iff]; tauto

/-- **H4, third part: the largest agreeing sets.** The full body has exactly
five largest agreeing sets. Each leaves out one of the five records that take
part in the conflict: one of the two sightings, the anchor, or one of the two
further records. By clause 9.5 these are the worlds within the body. -/
theorem H4_largest_agreeing_sets (A : Set (Record String)) :
    (frame String).LargestAgreeing (defaultSpace String) genovevaFull A ↔
      A = withoutSeenIn1697 ∨ A = withoutSeenIn1781 ∨ A = withoutAnchor ∨
        A = withoutOneYearOnly ∨ A = withoutYearsAreTwo := by
  constructor
  · rintro ⟨hAB, ⟨M, -, hM⟩, hmax⟩
    have hmem : ∀ r, r ∈ A → r.HoldsIn M := hM
    -- Some record of the conflict is left out of `A`.
    have hout : seenIn1697 ∉ A ∨ seenIn1781 ∉ A ∨ anchor ∉ A ∨ oneYearOnly ∉ A ∨
        yearsAreTwo ∉ A := by
      by_contra hall
      push Not at hall
      obtain ⟨h3, h4, h5, h6, h7⟩ := hall
      exact genoveva_conflict M (hmem _ h3) (hmem _ h4) (hmem _ h5) (hmem _ h6) (hmem _ h7)
    -- So `A` lies inside one of the five sets, and by its greatness it is that set.
    have hfull : ∀ x ∈ A, x = p1IsPlanet ∨ x = p2IsPlanet ∨ x = seenIn1697 ∨ x = seenIn1781 ∨
        x = anchor ∨ x = oneYearOnly ∨ x = yearsAreTwo := by
      intro x hx
      have := hAB hx
      simpa [genovevaFull] using this
    rcases hout with h | h | h | h | h
    · left
      refine (hmax withoutSeenIn1697 ?_ withoutSeenIn1697_largest.subset
        withoutSeenIn1697_largest.agrees).symm
      intro x hx
      have hx' := hfull x hx
      have hne : x ≠ seenIn1697 := fun hxe => h (hxe ▸ hx)
      simp only [withoutSeenIn1697, Set.mem_insert_iff, Set.mem_singleton_iff]
      tauto
    · right; left
      refine (hmax withoutSeenIn1781 ?_ withoutSeenIn1781_largest.subset
        withoutSeenIn1781_largest.agrees).symm
      intro x hx
      have hx' := hfull x hx
      have hne : x ≠ seenIn1781 := fun hxe => h (hxe ▸ hx)
      simp only [withoutSeenIn1781, Set.mem_insert_iff, Set.mem_singleton_iff]
      tauto
    · right; right; left
      refine (hmax withoutAnchor ?_ withoutAnchor_largest.subset
        withoutAnchor_largest.agrees).symm
      intro x hx
      have hx' := hfull x hx
      have hne : x ≠ anchor := fun hxe => h (hxe ▸ hx)
      simp only [withoutAnchor, Set.mem_insert_iff, Set.mem_singleton_iff]
      tauto
    · right; right; right; left
      refine (hmax withoutOneYearOnly ?_ withoutOneYearOnly_largest.subset
        withoutOneYearOnly_largest.agrees).symm
      intro x hx
      have hx' := hfull x hx
      have hne : x ≠ oneYearOnly := fun hxe => h (hxe ▸ hx)
      simp only [withoutOneYearOnly, Set.mem_insert_iff, Set.mem_singleton_iff]
      tauto
    · right; right; right; right
      refine (hmax withoutYearsAreTwo ?_ withoutYearsAreTwo_largest.subset
        withoutYearsAreTwo_largest.agrees).symm
      intro x hx
      have hx' := hfull x hx
      have hne : x ≠ yearsAreTwo := fun hxe => h (hxe ▸ hx)
      simp only [withoutYearsAreTwo, Set.mem_insert_iff, Set.mem_singleton_iff]
      tauto
  · rintro (rfl | rfl | rfl | rfl | rfl)
    · exact withoutSeenIn1697_largest
    · exact withoutSeenIn1781_largest
    · exact withoutAnchor_largest
    · exact withoutOneYearOnly_largest
    · exact withoutYearsAreTwo_largest

/-! ### The four statuses of `rung_one/SPEC.md`, section 9.1 -/

/-- **H4.** "There are at least 1 planet" is derivable under conflict: every
largest agreeing set has the record that `P1` is a planet. -/
theorem H4_at_least_one_planet_derivable :
    (frame String).DerivableUnderConflict (defaultSpace String) genovevaFull
      (atLeast 1 "planet") := by
  intro A hA
  have hp1 : p1IsPlanet ∈ A := by
    rcases (H4_largest_agreeing_sets A).mp hA with rfl | rfl | rfl | rfl | rfl <;>
      simp [withoutSeenIn1697, withoutSeenIn1781, withoutAnchor, withoutOneYearOnly,
        withoutYearsAreTwo]
  rw [derivable_default_iff]
  intro M hM
  have h1 : M.belongs (M.standsFor "P1") (M.standsFor "planet") :=
    (p1IsPlanet_holdsIn M).mp (hM _ hp1)
  rw [F1_R6_atLeast]
  refine ⟨{M.standsFor "P1"}, Finset.card_singleton _, ?_⟩
  intro m hm
  rw [Finset.mem_singleton.mp hm]
  exact h1

/-- **H4.** "`P1` firstseen `y1697`" is independent under conflict. The set
without it does not make it derivable; the set without the other sighting
does not exclude it. -/
theorem H4_seen_in_1697_independent :
    (frame String).IndependentUnderConflict (defaultSpace String) genovevaFull seenIn1697 := by
  constructor
  · intro hd
    have h := hd _ withoutSeenIn1697_largest seenOnlyIn1781 (mem_defaultSpace _)
      seenOnlyIn1781_fits
    simp at h
  · intro he
    have h := he _ withoutSeenIn1781_largest seenOnlyIn1697 (mem_defaultSpace _)
      seenOnlyIn1697_fits
    simp at h

/-- **H4.** "`P2` firstseen `y1781`" is independent under conflict. -/
theorem H4_seen_in_1781_independent :
    (frame String).IndependentUnderConflict (defaultSpace String) genovevaFull seenIn1781 := by
  constructor
  · intro hd
    have h := hd _ withoutSeenIn1781_largest seenOnlyIn1697 (mem_defaultSpace _)
      seenOnlyIn1697_fits
    simp at h
  · intro he
    have h := he _ withoutSeenIn1697_largest seenOnlyIn1781 (mem_defaultSpace _)
      seenOnlyIn1781_fits
    simp at h

/-- **H4.** "`P1` is the same as `P2`" is independent under conflict: setting
the anchor aside also restores agreement. -/
theorem H4_planets_are_one_independent :
    (frame String).IndependentUnderConflict (defaultSpace String) genovevaFull anchor := by
  constructor
  · intro hd
    have h := hd _ withoutAnchor_largest twoPlanets (mem_defaultSpace _) twoPlanets_fits
    simp at h
  · intro he
    have h := he _ withoutSeenIn1697_largest seenOnlyIn1781 (mem_defaultSpace _)
      seenOnlyIn1781_fits
    simp at h

/-! ### What each world settles

Two checked remarks for the report. A largest agreeing set that leaves a record
out does more than lack it: it excludes it. -/

/-- In the world that leaves out the novel's sighting, "`P1` firstseen
`y1697`" is excluded. The other four worlds hold it as a record. So every
largest agreeing set settles this item, and it is independent under conflict
because they settle it in opposite ways. -/
theorem seen_in_1697_excluded_where_left_out :
    (frame String).Excluded (defaultSpace String) withoutSeenIn1697 seenIn1697 := by
  rw [excluded_default_iff]
  intro M hM h
  exact genoveva_conflict M h (hM seenIn1781 (by simp [withoutSeenIn1697]))
    (hM anchor (by simp [withoutSeenIn1697]))
    (hM oneYearOnly (by simp [withoutSeenIn1697]))
    (hM yearsAreTwo (by simp [withoutSeenIn1697]))

/-- In the world that leaves out the anchor, "`P1` is the same as `P2`" is
excluded: there the two planets are two. -/
theorem planets_are_two_where_anchor_left_out :
    (frame String).Excluded (defaultSpace String) withoutAnchor anchor := by
  rw [excluded_default_iff]
  intro M hM h
  exact genoveva_conflict M (hM seenIn1697 (by simp [withoutAnchor]))
    (hM seenIn1781 (by simp [withoutAnchor])) h
    (hM oneYearOnly (by simp [withoutAnchor]))
    (hM yearsAreTwo (by simp [withoutAnchor]))

/-- The records the conflict does not touch are the two that say `P1` and `P2`
are planets (clause 1.9; C5). -/
theorem genovevaFull_commonRecords :
    (frame String).commonRecords (defaultSpace String) genovevaFull =
      {p1IsPlanet, p2IsPlanet} := by
  ext r
  constructor
  · rintro ⟨-, hr⟩
    have h1 := hr _ withoutSeenIn1697_largest
    have h2 := hr _ withoutSeenIn1781_largest
    have h3 := hr _ withoutAnchor_largest
    have h4 := hr _ withoutOneYearOnly_largest
    have h5 := hr _ withoutYearsAreTwo_largest
    simp only [withoutSeenIn1697, withoutSeenIn1781, withoutAnchor, withoutOneYearOnly,
      withoutYearsAreTwo, Set.mem_insert_iff, Set.mem_singleton_iff] at h1 h2 h3 h4 h5
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff]
    rcases h1 with rfl | rfl | rfl | rfl | rfl | rfl
    · exact Or.inl rfl
    · exact Or.inr rfl
    · rcases h2 with h | h | h | h | h | h <;> exact absurd h (by decide)
    · rcases h3 with h | h | h | h | h | h <;> exact absurd h (by decide)
    · rcases h4 with h | h | h | h | h | h <;> exact absurd h (by decide)
    · rcases h5 with h | h | h | h | h | h <;> exact absurd h (by decide)
  · intro hr
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hr
    refine ⟨?_, ?_⟩
    · rcases hr with rfl | rfl <;> simp [genovevaFull]
    · intro A hA
      rcases (H4_largest_agreeing_sets A).mp hA with rfl | rfl | rfl | rfl | rfl <;>
        rcases hr with rfl | rfl <;>
        simp [withoutSeenIn1697, withoutSeenIn1781, withoutAnchor, withoutOneYearOnly,
          withoutYearsAreTwo]

end Examples

end L1

end MeaningTheory
