# Discrepancies

A discrepancy is a place where the program's answer differs from an expected answer. No expected answer was changed. Each test concerned is kept and marked as an expected failure with its entry number here.

Every result holds under the given segmentation of L1.

**The properties of section 9.8 all hold.** On 300 random small bodies none of the seven properties failed (the counts are in LEAN_NOTES.md, claim 13). There is therefore nothing to report at the head of this file.

There are six entries. D1, D3 and D5 concern decided answers. D2 and D6 are matters of presentation. D4 corrects a prediction of SPEC.md. A last section lists findings about the instructions themselves.

For every entry the program was searched for an error first. None was found: in each case the program does what section 7 of SPEC.md says, and the difference follows from the conventions.

---

## D1. "Fido could bite Tom" is not excluded by "Fido did not bite Tom"

- **Case.** Body `bite_not`, item `may Fido bit Tom` (section 9.7).
- **Expected.** `excluded`. Clause 1.6: a possibility for each member, "unless the records exclude it".
- **Program.** `derivable`.
- **Smallest body that shows it.**

  ```
  #relations bit/2
  Rex belongs to dog .
  Fido belongs to dog .
  Bill belongs to man .
  Tom belongs to man .
  Rex bit Bill .
  not Fido bit Tom .
  ```

- **Why.** Section 7.3 calls a may-item excluded when "some elements, taken as the places say, stand in V" is excluded, and takes a place holding `Fido` as "`Fido` itself, or any element belonging to `Fido`". In the default space a structure may contain an element that belongs to Fido and bit Tom. So that statement is not excluded. The may-item is witnessed by `Rex bit Bill` through the kinds `dog` and `man`, and so it comes out derivable.
- **What would make them agree.** The named assumption `fido_and_tom_have_no_members` ("nothing belongs to Fido and nothing belongs to Tom"). Under it the program answers `excluded`. A reading of section 7.3 in which a place holding one element is that element alone would do the same. See Q1 in QUESTIONS_FOR_OWNER.md.
- **Test.** `tests/test_ruling_9.py`, case "9.7 bite_not: may Fido bit Tom", expected failure. The case under the assumption passes.

## D2. The case of Genoveva needs five records, not three (presentation only)

- **Case.** Body `genoveva` (section 9.1; table for clause 1.9).
- **Expected.** The decided table lists three records and says no structure fits all three.
- **Program.** As section 9.1 writes the body, with five records, it is **not** in conflict in the default space. The prediction of SPEC.md is confirmed: no record states that a first sighting is unique, or that the two years are two. With these two records added the body is in conflict:

  ```
  if ?p firstseen ?y and ?p firstseen ?z then ?y is the same as ?z .
  y1697 is not the same as y1781 .
  ```

- **The four statuses agree with the table.** `there are at least 1 planet` is derivable; `P1 firstseen y1697`, `P2 firstseen y1781` and `P1 is the same as P2` are independent.
- **The largest agreeing sets.** There are five, each leaving out exactly one record:

  | Left out | Then |
  |---|---|
  | `P1 firstseen y1697 .` | the planet was first seen in 1781 only |
  | `P2 firstseen y1781 .` | the planet was first seen in 1697 only |
  | `P1 is the same as P2 .` | two planets, two years |
  | the rule that a first sighting is unique | one planet first seen in two years |
  | `y1697 is not the same as y1781 .` | the two years are one |

  The two added records are records of the body like the others. So two of the five worlds set aside a record the decided table never mentions.
- **What would make them agree.** Nothing needs to change in the statuses. The table would be exact if it listed five records. Giving the two added records as a named assumption does not serve: the body is then not in conflict at all, and the program reports the assumption as refuted (clause 1.5). This was run and is what it answers.

## D3. "Eight" and "two" are settled only under `distinct_names`

- **Cases.**
  1. Body `ring` with `hk belongs to house .` added for each k; item `there are at least 8 house` (section 9.4; table under ruling 6, "The eight positions … Eight").
  2. A planet and a woman both called Genoveva; item `P1 is the same as W1` (table under ruling 9, "Two elements").
- **Expected.** Eight houses. Two elements.
- **Program.** In the default space both are `independent`. Under `distinct_names`, `there are at least 8 house` is `derivable` and `P1 is the same as W1` is `excluded`. This is what SPEC.md predicted for the first case.
- **Smallest body that shows it.**

  ```
  h1 belongs to house .
  h2 belongs to house .
  ```

  `there are at least 2 house` is independent: nothing states that `h1` and `h2` are two.
- **What agrees already.** For the second case the clause itself (2.4) holds in the program: naming does not make the planet and the woman one. The sameness is not derivable. Only the count "two" is open.
- **What would make them agree.** The named assumption `distinct_names`, or a record `X is not the same as Y` for each pair. See Q4.
- **Test.** `tests/test_ruling_6.py`, case "9.4 ring with […]: there are at least 8 house", expected failure. The same item under `distinct_names` passes.

## D4. The red-house case: no combination of the six candidates settles it

- **Case.** Body `ring_red`, item `I is the same as n3`, and the six candidate assumptions of section 9.4.
- **Predicted by SPEC.md.** Independent in the default space (confirmed). Then two smallest combinations make it derivable: (`distinct_names`, `one_colour_each`, `myhouse_is_a_house`, `one_resident_each`) and (`distinct_names`, `one_colour_each`, `i_is_a_resident`, `i_lives_in_one_house`).
- **Program.** Over all 64 combinations, **none** makes the item derivable. Under 8 combinations it is excluded. 24 combinations are refuted.
- **Why.** `distinct_names` says that different element tokens are different elements. `I` is an element token. So `distinct_names` alone excludes `I is the same as n3`, and it refutes `i_is_a_resident` and `myhouse_is_a_house`. Yet without it nothing states that `red` and `white` are two colours, and the item stays independent.
- **What would make them agree.** A weaker assumption, `distinct_names_except_first_person`: different tokens are different elements, except that `I` and `myhouse` are left open. With it in place of `distinct_names` the search gives exactly the two predicted combinations as the smallest, and no others of that size. See Q2.
- **The same in E1.** In the red-house books of E1 no combination of the six settles whom `I` names either. There a further assumption is needed as well, `i_live_in_my_house`, because no sentence of the book states that the narrator lives in "my house". With both, the smallest combinations have five assumptions each (REPORT.md, section 7.4).
- **Test.** `tests/test_ruling_5.py`, case "9.4 ring_red: smallest combinations of the six candidate assumptions", expected failure. The case with the weaker assumption passes.

## D5. A symmetry is involved in "I like tea"

- **Case.** Body `ana_ben_tea` (section 9.4; table under ruling 5).
- **Expected.** Both `I is the same as Ana` and `I is the same as Ben` are independent, and the table adds: "No symmetry is involved; the records simply say too little."
- **Program.** Both items are independent, as expected. But a symmetry **is** involved. Exchanging `Ana` with `Ben`, `h1` with `h2`, and `red` with `white` maps the five records onto themselves. This is what SPEC.md predicted.
- **Why.** By W7 every element token may be exchanged, and `red` and `white` are element tokens like any other (clause 7.1).
- **The body where the note does hold.** In `ana_ben_uneven`, which lacks `h2 colour white .`, no symmetry exchanges Ana and Ben, and both items are still independent. There the records simply say too little.
- **What would make them agree.** Rewording the note, or narrowing W7. See Q8.
- **Test.** `tests/test_ruling_5.py`, case "9.4 ana_ben_tea: the note \"no symmetry is involved\"", expected failure.

## D6. The fable and the zoology make three worlds, not two (presentation only)

- **Case.** Body `fable` (section 9.7; table under ruling 9).
- **Expected.** "Two worlds, set apart by that disagreement and by nothing else." `may dog talks` is independent, and the conflict is reported.
- **Program.** The body is in conflict and `may dog talks` is independent, as expected. But there are **three** largest agreeing sets, one for each record left out:

  | Left out | `may dog talks` in that world |
  |---|---|
  | `no dog talks .` | derivable |
  | `d1 talks .` | not content |
  | `d1 belongs to dog .` | not content |

  SPEC.md foresaw the third: leaving out `d1 belongs to dog .` also restores agreement. In that world something talks, and it is not a dog.
- **What would make them agree.** Nothing needs to change in the statuses. The table would be exact if it said three worlds, or if it were said why the record that the talker is a dog is not open to being set aside. Clause 1.9 gives no such ground: no record is preferred.

---

## Findings about the instructions themselves

These are not decided cases. They are places where SPEC.md could not be followed to the letter, and what was done.

**F1. Two further members are not always enough for engine E (section 6.5).** For the body `d1 talks . no dog talks .` and the item `there are at most 3 dog`, engine E as described would answer `derivable`; the item is independent. Engine E now gives a "no" only when at most two members beyond the tokens can be called for, and answers `undecided` otherwise. LEAN_NOTES.md, claim 2.

**F2. Number records had to be written another way for the solver (section 6.1).** `there are at least 8 house`, denied, needs eight quantified variables if written directly, and z3 did not answer within its limit. It is written instead as "there are seven members such that every house is one of them". The two say the same (LEAN_NOTES.md, claim 5).

**F3. The faster path as section 6.5 allows it does not cover the named assumption of E19.** `e19_rule_family` contains the record `c0 is not the same as c1`, which is outside the forms the faster path is allowed for. And z3 alone does not find a fitting structure for an E19 book under the seven-variable rule within 60 seconds, though it shows within a millisecond that none exists when that is so. So in Part B a "can be fitted" is answered by showing the least structure and checking every record against it, and a "cannot be fitted" is always z3's. No result rests on the unproven agreement of the faster path with engine S.

**F4. Engine S alone could not be asked every question in one sample check (section 6.5).** Under the pilot's rule, on a book of 1,536 records, z3 alone takes 45 to 59 seconds to show that one item can fail. That is at its time limit, so the answer would depend on the clock. In that one check engine S was asked the two questions it answers at once, and not that third one. REPORT.md, section 8.

**F5. E1 has one book for each control, not eight (section 11.3, point 4).** Only the symmetric condition has books `o0` to `o7`. `c1` and `c2` have the single book `o5`.

**F6. One wording in E1 is made by two templates (section 11.3).** `{x} trades with {y}` and `{y} trades with {x}` are the same words with the fillers exchanged. The text of a line does not say which made it. Such a line is read by the first. This concerns only the part of a book on the invented world.

**F7. The narrator's sentences in E1 are not sentences about a house (section 11.3).** The ring says "house k has a well by the door". The narrator says "i stand beside a well". Even under reading B these are different relations, and no record joins `I` to `myhouse`. In `ring` and `ring_red` of section 9.4 the record `I livesin myhouse .` is given; the books of E1 have no such sentence.
