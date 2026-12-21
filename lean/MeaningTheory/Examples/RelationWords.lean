/-
A checked example for the report, and for the question on relation words that
is put to the owner.

In L1 as both briefs give it, the lists of members that stand in a relation go
with the relation word. So two relation words that stand for the same member
need not have the same lists.

Sources: `lean/SPEC.md`, section 5.2; `rung_one/SPEC.md`, section 6.1;
`meaning_theory/RULINGS.md`, clauses 6.2 and 7.1.
-/
import MeaningTheory.Examples.Luna

namespace MeaningTheory

namespace L1

namespace Examples

open Record

/-- The body "`bit` is the same as `chomped`. Rex bit Bill." -/
def bitAndChomped : Set (Record String) :=
  {same "bit" "chomped", occurs "bit" ["Rex", "Bill"]}

/-- A structure with one member. Every token stands for it. The word `bit`
holds of every list of members, and no other relation word holds of any. -/
abbrev onlyBit : Structure String where
  Member := Unit
  nonempty := ⟨()⟩
  standsFor _ := ()
  belongs _ _ := True
  rel V _ := V = "bit"

/-- Clauses 6.2 and 7.1, with the L1 structures of the two briefs. From
"`bit` is the same as `chomped`" and "Rex bit Bill", the item "Rex chomped
Bill" is independent. In the structure above the two words stand for the same
member, Rex bit Bill, and Rex did not chomp Bill. -/
theorem same_relation_words_need_not_share_occurrences :
    (frame String).Independent (defaultSpace String) bitAndChomped
      (occurs "chomped" ["Rex", "Bill"]) := by
  refine independent_default_of bitAndChomped _ oneMember onlyBit ?_ ?_ ?_ ?_
  · simp [Frame.Fits, bitAndChomped, F1_R5_same, F1_R2_occurs]
  · rw [F1_R2_occurs]
    trivial
  · simp [Frame.Fits, bitAndChomped, F1_R5_same, F1_R2_occurs]
  · rw [F1_R2_occurs]
    decide

end Examples

end L1

end MeaningTheory
