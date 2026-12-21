# Lean, first stage: what the proofs mean for the theory

Written 21 December 2026 by the assistant, at the owner's request, after the report. This is the assistant's reading of the results. Nothing here is a ruling, and no clause is reworded. Each point says whether it rests on a checked theorem or on an argument in words.

Clause numbers such as "1.5" refer to `../meaning_theory/RULINGS.md`, called "the sheet" below. "Section 6" and the like refer to `../THEORY.md`. "The brief" is `SPEC.md` in this folder. "Rung one" is `../rung_one/SPEC.md`. Names in `code` are Lean theorems; `REPORT.md`, section 3, gives their statements. The questions are those of `QUESTIONS_FOR_OWNER.md`.

---

## In one paragraph

The part of section 6 that the first stage covers holds together. No clause had to be given up, and what the theory leans on most is now proved: the three statuses, the limit, recoding, symmetry and conflict. The proofs also show that this part follows from its definitions in few steps. So the weight of the theory lies in two places that the Lean does not reach: which structure space is declared, and the programme's claim about readers. Four sentences do not hold as they are worded. And where a law is written, among the records or in the space, changes how the case of Genoveva comes out.

## 1. What is now secure

Everything in this section is checked by the machine, except the last paragraph.

- **The three statuses.** When the body agrees, each item has one status and only one (`A1_one_status_and_only_one`). When it does not agree, every item is both derivable and excluded (`A2_without_agreement_statuses_collapse`). So clause 1.9 is not an addition that could be left out. Without it the statuses say nothing as soon as two records disagree.
- **The limit is a theorem, and it is exact.** No rule, whatever it computes, obtains an independent item with a guarantee (`D1_nothing_independent_with_a_guarantee`). An answer with a guarantee exists exactly when the item is settled (`guaranteed_answer_exists_iff_settled`, `independent_iff_no_guaranteed_answer`).
- **There is one limit.** Ruling 5 says self-location is a case of the limit. The proofs show it. What F4 says of "I" is E3 applied to one item (`F4_whom_I_names_same_status`). E3 in turn is the result that recoding changes no status, applied to a recoding that carries the space and the body onto themselves (`E3_symmetry_preserves_statuses`). No separate argument about "I" is needed anywhere.
- **Recoding.** What the records fix is unchanged by recoding (`E1_recoding_preserves_statuses`, `F2_statuses_unchanged_by_recoding`). This holds for every recoding of frames, not only for an exchange of tokens.
- **Counterparts.** Section 7 says the counterpart of an element is fixed "only" where no symmetry moves it. More holds: it is fixed exactly when no symmetry of the body moves it (`counterpart_fixed_iff_no_symmetry_moves`).
- **Conflict.** In a space that has a structure, a finite body has largest agreeing sets, and each item has one status under conflict and only one (`C1_largest_agreeing_exists`, `C3_one_status_and_only_one_under_conflict`). An item that was settled before further records brought conflict can be reopened and is never reversed (`C4_reopened_never_reversed`).

**A reading of the limit, in words.** Section 13.2 lists "the limit fails" among the possible endings. As ruling 5 words the limit, it cannot fail: it is proved for every frame and every rule. What an experiment can show is something else. If a learner reliably obtains an item that the declared space leaves independent, then the declared space was wider than the one the records were written in. An assumption was at work that nobody named. The experiment would then tell about the space, not about the limit.

## 2. Where the weight of the theory lies

### 2.1 The default space settles very little

All three points are checked.

- The body of Genoveva with the two sightings and the anchor agrees. One member fits it (`H4_genoveva_agrees`). It does not agree once two further records are added: that a first sighting has one year only, and that 1697 and 1781 are two years (`H4_genovevaFull_does_not_agree`).
- On the body of ruling 1, the four names may all stand for one dog. "At least 2 members belong to dog" is independent (`H1_at_least_two_dogs_independent`).
- From "`bit` is the same as `chomped`" and "Rex bit Bill", the item "Rex chomped Bill" is independent (`same_relation_words_need_not_share_occurrences`).

This is what clause 1.5 asks for: the default space admits no law the records do not state. The consequence is that almost everything of interest in a text depends on laws. So it matters a great deal where the laws are written.

### 2.2 Laws as records, or laws in the space

The sheet presents the case of Genoveva with three records and says that no structure fits all three. In the default space one does, as 2.1 says. Rung one's brief foresaw this in its section 9.1: "the decided table lists three records, and the conflict needs five". It calls this a discrepancy of presentation. The Lean confirms the count, and it shows what follows from it. There are two places for the two laws.

**Among the records.** Then each law is a record like any other, and clause 1.9 says no record is preferred.

- The full body has exactly five largest agreeing sets, each leaving out one of the five records that take part (`H4_largest_agreeing_sets`). Two of these worlds leave out a law. This is checked.
- The four decided statuses come out as the table says (`H4_at_least_one_planet_derivable`, `H4_seen_in_1697_independent`, `H4_seen_in_1781_independent`, `H4_planets_are_one_independent`). This is checked.
- The two laws are reopened as well. "1697 and 1781 are two years" is independent under conflict: four worlds state it, and the fifth excludes it. The same holds of "a first sighting has one year only". This is an argument in words, and each step of it is a checked theorem: the five worlds, `A3_stated_item_is_derivable`, and `genoveva_conflict`, which says that no structure makes all five records hold.

**In the space, as a named assumption.** Then the body agrees in the default space and does not agree under the assumption. This follows from `H4_genoveva_agrees`, `H4_genovevaFull_does_not_agree` and `agrees_assumedSpace_iff`. The sheet says, in the sentence after the table of Genoveva, that this is a failed assumption under clause 1.5 and not a conflict. So no worlds are set apart, and by A2 read in the narrower space the statuses under the assumption say nothing.

So one and the same disagreement is a conflict with five worlds, or a failed assumption with no worlds, according to where the two laws are written. Neither is the way the case is ordinarily told, where the laws stay in place and one of three things gives way: the one sighting, the other, or the anchor. That third account would need conflict to be found in the space under an assumption, and the sheet excludes it. The clauses do make this choice, so it is not among the questions. It is noted here because the consequence may not be the one intended: under clause 1.9 as it stands, a disagreement between a novel and the astronomers leaves it independent whether 1697 and 1781 are two years.

A wider remark, in words. Each law that takes part in a conflict adds a world that leaves it out. Section 3 calls real life an enormous body. In a body that states many laws, the worlds that leave out a law may outnumber the worlds that leave out a report.

### 2.3 Kinds of occurrence

Clause 7.1 says kinds of occurrence are elements like any other, and by clause 6.2 two elements may be the same. Both briefs give a structure, for each relation word, the lists of members that stand in it. So the lists go with the word and not with the element the word stands for. That is why sameness between two relation words carries no occurrence over. The ruling and the briefs do not say the same here. This is question 7.

### 2.4 What follows for the open questions

This is a reading, in words.

Open question 1 asks whether the rules of derivation are universal or carried by the structure, and ruling 1 answered in part: the structure space carries what turns instances into a rule. The first stage adds weight to what is still open there. The statuses, the limit and recoding hold for any space whatever. Which worlds a body in conflict has, and which items it settles, depend on the space and on where the laws are written. So the structure space of natural language is where the theory still has to say something that the proofs cannot say for it.

## 3. Sentences that do not hold as worded

Each row is checked, except where the third column says otherwise. None of the sentences is reworded here; the questions put the choices to the owner.

| Sentence | What holds | Checked by | Question |
|---|---|---|---|
| "The records can refute it and can never confirm it" (clause 1.5) | A body that states the law confirms it, as clause 1.7 says. The sentence can only be about records of single cases. | `A3_stated_item_is_derivable`, for a body that states the law. The statement for single cases is written down in question 1 and not yet proved. | 1 |
| "They always leave it open among elements that a symmetry of the body exchanges" (clause 5.2) | The records never settle it in favour of one of the two. They can exclude both. | `F4_whom_I_names_not_derivable`, `symmetry_with_both_items_excluded` | 3 |
| "Reopened exactly when some largest agreeing set of the records no longer settles it" | Exact as "no longer settles it as before". An item can be reopened although every largest agreeing set settles it. | `reopened_iff_of_derivable`, `reopened_iff_of_excluded`, `reopened_though_every_largest_agreeing_set_settles` | 5 |
| "Whatever the conflict does not touch keeps its ordinary status" | Holds for settled items. An item that the untouched records leave independent can be derivable under conflict. | `C5_untouched_by_conflict_stays_derivable`, `C5_untouched_by_conflict_stays_excluded`, `independent_of_untouched_records_yet_derivable_under_conflict` | 6 |

Three further points are of a nearby kind.

- **The fourth row is not a fault of clause 1.9.** That conflict can settle an item which the untouched records leave open is what "derivable from every largest agreeing set" says. The sentence after the table of Genoveva is narrower than it reads.
- **Number** (clause 6.3). "They do not settle their number unless they state it" holds for plain records (`G3_plain_records_do_not_bound_number_from_above`). But a rule that speaks of sameness states a number too, not only a number record (`a_rule_with_sameness_bounds_number`). So "state it" covers more than it seems to.
- **Finite bodies.** Clause 1.9 speaks of "every largest set of records that agree". In the abstract layer a body that is not finite can have no such set at all (`infinite_body_with_no_largest_agreeing_set`). Whether this can happen for a body of L1 records was not examined.

## 4. What the first stage does not reach

- **Sections 4 and 5.** What a span says, load, saying the same, possibility, witnesses and the threshold are not in the Lean. They belong to the second stage.
- **The axioms.** Nothing here tests them. The Lean starts from the definitions of clause 1.3.
- **Readers.** Nothing here bears on whether a learner extracts what the records fix. Since ruling 4 that is the programme's claim.
- **The size of L1.** L1 is a small language. That finite structures are enough for it is argued in words in `REPORT.md`, section 7.3, and not proved.
- **Descriptions.** Ruling 6 speaks of elements that no description singles out. G4 and G5 are stated with a notion inside one structure. The link between the two is not proved (question 4).

## 5. Which questions weigh most

This is a suggestion on order, not on the answers.

1. **Question 7.** It changes the definition of an L1 structure, so everything in `MeaningTheory/L1/` and `MeaningTheory/Examples/` is proved again after it. It is cheaper to decide before the second stage than after.
2. **Question 2.** It decides the statuses of a body that is in conflict while a named assumption is in force, and so what rung one should report there. It does not bear on the case of Genoveva as 2.2 describes it, where no assumption is named.
3. **Question 1.** It decides whether the second stage proves anything further on clause 1.5.

Questions 3, 5 and 6 are about wording. The theorems stay as they are whichever way they are answered. Question 4 asks only whether G4 and G5 are the statements that were meant.
