/-
Decided case H3: the body `ana_ben_stated`.

Sources: `rung_one/SPEC.md`, section 9.4 (the body); the first row of the
decided table under ruling 5 in `meaning_theory/RULINGS.md`; `lean/SPEC.md`,
statement H3.
-/
import MeaningTheory.Examples.Luna

namespace MeaningTheory

namespace L1

namespace Examples

open Record

/-- The body `ana_ben_stated` of `rung_one/SPEC.md`, section 9.4:
"Ana livesin h1. Ben livesin h2. I is the same as Ana." -/
def anaBenStated : Set (Record String) :=
  {occurs "livesin" ["Ana", "h1"], occurs "livesin" ["Ben", "h2"], same "I" "Ana"}

/-- **H3.** "`I` is the same as `Ana`" is derivable. The body states it, so
this is A3. -/
theorem H3_I_is_Ana_derivable :
    (frame String).Derivable (defaultSpace String) anaBenStated (same "I" "Ana") :=
  Frame.A3_stated_item_is_derivable (r := same "I" "Ana") (by simp [anaBenStated])
    (fun _ h => h)

/-- The body `ana_ben_stated` agrees in the default space: the structure with
one member fits it. So the status in H3 is not the collapsed one of A2. -/
theorem anaBenStated_agrees : (frame String).Agrees (defaultSpace String) anaBenStated := by
  refine ⟨oneMember, mem_defaultSpace _, ?_⟩
  simp [Frame.Fits, anaBenStated, F1_R2_occurs, F1_R5_same]

/-- **H3**, in full. "`I` is the same as `Ana`" is derivable, and it is neither
excluded nor independent. -/
theorem H3_I_is_Ana_derivable_only :
    (frame String).Derivable (defaultSpace String) anaBenStated (same "I" "Ana") ∧
      ¬ (frame String).Excluded (defaultSpace String) anaBenStated (same "I" "Ana") ∧
      ¬ (frame String).Independent (defaultSpace String) anaBenStated (same "I" "Ana") :=
  ⟨H3_I_is_Ana_derivable,
    fun he => anaBenStated_agrees.not_derivable_and_excluded _ ⟨H3_I_is_Ana_derivable, he⟩,
    fun hi => hi.not_derivable H3_I_is_Ana_derivable⟩

end Examples

end L1

end MeaningTheory
