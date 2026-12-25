# Rung one: report

Written 21 December 2026 by the assistant, working alone from `SPEC.md`.

## 1. What was done

**Every result in this report holds under the given segmentation of L1: tokens are separated by spaces and a record ends with the token `.`.** The definitions of the nine rulings were written as a program for the small language L1 and tested against every case the rulings have decided (Part A). The program was then run on the books of E19, E19b, the E2/E3 pilot and E1 (Part B). Statuses are computed twice on small bodies, by the solver z3 (engine S) and by listing structures (engine E), and the two agreed on every question both could answer. Of 119 cases with an expected answer the program agrees on 115; the four where it differs, and two matters of presentation, are written up in `DISCREPANCIES.md`. All seven properties of section 9.8 held on 300 random bodies. All the predictions of SPEC.md about the four experiments were confirmed; one prediction of Part A was corrected. Nothing outside `rung_one/` was changed.

Three things the owner may want first:

1. **The pilot's "derivable" items are derivable only under a named assumption.** In the default space every one of them is independent (section 7.3).
2. **The red-house control of E1 is not derivable in the default space, and not under the six assumptions SPEC.md proposes either.** It needs five named assumptions, one of which no sentence of the book states: that the narrator lives in "my house" (section 7.4).
3. **Four worked examples settle a world of E19 under its named assumption, and no three do.** Their load as written is 7 (section 7.1).

## 2. The decided cases

One row for each row of each decided table in `meaning_theory/RULINGS.md`. "Program" is the program's answer in the default space unless a space is named. Pointers such as D3 lead into `DISCREPANCIES.md`.

### Ruling 1

| Row of the decided table | Decided | Program | |
|---|---|---|---|
| A dog can bark | Derivable | `may dog barks`: derivable | agrees |
| Luna could bark | Derivable, witnessed by Rex | `may Luna barks`: derivable | agrees |
| Luna barks | Independent | independent | agrees |
| Luna could fly | Not content: no witness | `may Luna flies`: not_content | agrees |
| Every dog may bark, a dog the records never mention included | Derivable | `may Zed barks`, with `Zed belongs to dog .` added: derivable | agrees |
| Every dog barks | Independent | independent | agrees |
| Tom, a cat and an animal, could bark | Derivable | `may Tom barks`: derivable | agrees |
| The fresh entity's property in E19 | Derivable under a named assumption | Under `e19_rule_family`: derivable for all 2,176 fresh entities of arm R and all 2,176 of arm S. Independent in the default space | agrees |
| Which position is the narrator's in E1 | Independent | `I is the same as N`: independent for each of the eight residents, in every symmetric book | agrees |

### Clause 1.9, the case of Genoveva

| Row | Decided | Program | |
|---|---|---|---|
| There is such a planet | Derivable | derivable | agrees |
| First seen in 1697 | Independent | independent | agrees |
| First seen in 1781 | Independent | independent | agrees |
| The two planets are one | Independent | independent | agrees |
| (the table as a whole) | Three records; no structure fits all three | The conflict needs five records, and there are five largest agreeing sets | agrees on the statuses; presentation differs, D2 |

### Ruling 2

Body `rex_chillan`, span `dog bit man`. The theory file writes this body in English and does not state that the man is a man or that Bill is a proper name. The L1 body states both.

| Row | Decided | Program | |
|---|---|---|---|
| Rex belongs to the class dog | Yes | `Rex belongs to dog`: said | agrees |
| A dog can be the agent of biting | Yes | `may dog bit *`: said | agrees |
| A man can bear a proper name | Yes | `may man called propername`: said | agrees |
| Anything about Chillán | No | no item in which `Chillan` takes part | agrees |
| Biting takes a patient (worked example) | in the output | `may * bit *`: said | agrees |
| A dog can bite a man (since ruling 7) | in the output | `may dog bit man`: said | agrees |
| "A dog could fly" is among what "the dog" says (note under ruling 2) | Yes | body `flying`, span `dog`: `may dog flies` said | agrees |

The span says 19 items in all. The others are `m1 belongs to man`, two number items (`there are at least 1 dog`, `there are at least 1 man`), further may-items that W4 allows (such as `may Rex bit man`), and three universals that hold in every structure (such as `every dog belongs to dog`; see Q11).

### Ruling 3

| Row | Decided | Program | |
|---|---|---|---|
| "There is no largest prime" and "the primes are infinite" | Same load | | out of scope: needs arithmetic |
| "Rex bit the man" and "the dog bit the man" | Same load | load as written 3 and 3 | agrees |
| "Rex is a dog" and "Bill lives in Chillán" | Not by clause 3.4 | do not say the same | agrees |
| "Adaly Arcia is my wife" and "I am Adaly Arcia's husband" | Only under a named assumption | default space: do not say the same. Under `wife_husband`: say the same. With the two rules written into the body: say the same | agrees |
| A sentence said twice | The same as said once | equal load as written | agrees |
| The six independent choices of "Adaly Arcia is my wife and I love her very much" | Six | | out of scope: needs English |

### Ruling 4

| Row | Decided | Program | |
|---|---|---|---|
| "Any learner that extracts structure … arrives at the same structure" | The programme's claim | | out of scope: nothing to compute from a body |
| E19b: the same decoded records in two encodings | What the records fix is the same in both | all 13,056 statuses in the default space and all 8,704 under `e19_rule_family` coincide across the two encodings | agrees |
| An element its relations single out, across two encodings | Its counterpart is fixed | body `ana_ben_uneven`, recoded: fixed for every token | agrees |
| The eight positions of the symmetric world, across two encodings | Not fixed | body `ring`, recoded: not fixed for any resident or house (nine possible counterparts each) | agrees |

### Ruling 5

| Row | Decided | Program | |
|---|---|---|---|
| "Ana lives in house 1. Ben lives in house 2. I am Ana." | Derivable: Ana | derivable | agrees |
| The identity control of E1 | Derivable | `I is the same as nukifu`: derivable, in all three sizes | agrees |
| "… I like tea." | Independent. No symmetry is involved | independent for Ana and for Ben. A symmetry **is** involved | agrees on the status; **disagrees** on the note, D5 |
| The symmetric world of E1 | Independent; a symmetry exchanges the positions | independent; the eight residents are exchanged with one another | agrees |
| Two gods | Independent | `I is the same as g1`, `… g2`: independent | agrees |

### Ruling 6

| Row | Decided | Program | |
|---|---|---|---|
| The eight positions of the symmetric world | Eight | `there are at least 8 house`: independent. Under `distinct_names`: derivable | **disagrees** in the default space, D3 |
| 1 and −1 among the integers under addition | Two | | out of scope: about a structure, not a body |
| The two planets in the case of Genoveva | Independent | independent | agrees |
| Two gods, each on a mountain the other is not on | The records settle that they are two, and not which "I" names | `g1 is the same as g2`: excluded. Grade: told apart only as a pair. `I is the same as g1`: independent | agrees |
| "Two dogs came in." | Two: the record states it | with `there are at least 2 dog .` added: derivable | agrees |
| "Rex is a dog. Rex barks." How many dogs the records never mention | Independent | `there are at least 2 dog` and `there are at most 1 dog`: both independent | agrees |

### Ruling 7

| Row | Decided | Program | |
|---|---|---|---|
| "Rex is a dog" | An item | read as an item | agrees |
| "Rex bit Bill" | An item | read as an item | agrees |
| "A dog can bite a man" | An item | read as an item | agrees |
| "Every dog barks" | An item | read as an item | agrees |
| "The two planets are one" | An item | read as an item | agrees |
| "Rex is a dog or Bill lives in Chillán" | Not an item; a record may state it | written as a rule of form R7: accepted as a record, refused as an item | agrees |
| A dog can bite a man | Derivable | `may dog bit man`: derivable | agrees |
| A dog can bite; a man can be bitten | Derivable | `may dog bit *`, `may * bit man`: derivable | agrees |
| Fido could bite Tom | Derivable | `may Fido bit Tom`: derivable | agrees |
| A man can bite a dog | Not content | `may man bit dog`: not_content | agrees |
| Bill could bite Rex, if all four are called animals | Derivable | `may Bill bit Rex`: derivable | agrees |
| Two bodies that differ only in who does what to whom stay different | Different | `pairing_1` gives `may cat bit mouse`, `may dog bit man`; `pairing_2` gives `may cat bit man`, `may dog bit mouse` | agrees |
| Ana could be the mother of Ana | Stays, as a weak possibility | `may Ana motherof Ana`: derivable | agrees |

### Ruling 8

| Row | Decided | Program | |
|---|---|---|---|
| The named assumption of E19 | Four worked examples, one for each combination | `mini_e19`: the least subset is all four worked records, by exact search; with any one left out of the pool no subset settles the class. E19, world 0, arm R: four records settle the class, one for each combination, and no three do | agrees |
| The default space | Every such item stated outright | no subset of the worked records settles the class. With each withheld mark stated and the other denied in the pool, the least subset is all eight records | agrees |

### Ruling 9

| Row | Decided | Program | |
|---|---|---|---|
| A fable inside a larger corpus | Not a separate body | | out of scope: about which records are given |
| The same fable taken up on its own | In it a dog can talk | `fable` without `no dog talks .`: `may dog talks` derivable | agrees |
| A fable and a zoology in one body | Two worlds; "a dog can talk" is independent; the conflict is reported | conflict; `may dog talks` independent; **three** largest agreeing sets | agrees on the statuses; presentation differs, D6 |
| Dogs that bite and dogs that do not | No conflict; "every dog bites" never derivable | no conflict; `every dog bit Bill` independent | agrees |
| The novel, the astronomers and the anchor as one body | What is written alike is shared; what is written differently is one only by a record | `join`: the shared token's records combine. `apart`: independent, and derivable once a record of form R5 joins the two tokens | agrees (see also D2) |
| The planet called Genoveva, after the woman | Two elements; naming does not make them one | the sameness is not derivable. That they are two is independent in the default space; under `distinct_names` the sameness is excluded | agrees on naming; the count "two" **disagrees** in the default space, D3 |
| Two dogs both written "Rex" | One element with both histories, unless a record states that they are two | `rex_merged`: both occurrences derivable. `rex_apart`: `d1 diedin Lima` independent, `d1 is the same as d2` excluded | agrees |

### A case of section 9 that is not a row of a decided table

| Case | Expected by SPEC.md | Program | |
|---|---|---|---|
| `bite_not`: `may Fido bit Tom` | excluded | derivable | **disagrees**, D1 |

### Count

| | |
|---|---|
| Cases run in Part A | 123 |
| With an expected answer | 119 |
| Program agrees | 115 |
| Program differs | 4 (D1, D3, D4, D5) |
| Reported only, no expected answer | 4 |
| Rows out of scope | 5 |
| Undecided | 0 |

## 3. The predictions of SPEC.md

| Where | Predicted | Outcome |
|---|---|---|
| 9.1 | `genoveva` as written is not in conflict in the default space | **Confirmed.** |
| 9.4 | In `ring`, the pair (`I`, `myhouse`) is exchanged with the other pairs | **Confirmed.** Two groups of nine tokens are exchanged. |
| 9.4 | Anchors for the whole body `ring`: 8 | **Confirmed**, and exact: the upper and lower bounds meet. Without the three records about `I` and `myhouse`: 7, also exact. |
| 9.4 | `there are at least 8 house` is independent in the default space and derivable under `distinct_names` | **Confirmed.** It disagrees with the decided table (D3). |
| 9.4 | In `ring_red`, `I is the same as n3` is independent in the default space | **Confirmed.** |
| 9.4 | Two smallest combinations of the six candidates make it derivable | **Not confirmed.** No combination of the six does. With `distinct_names` weakened to leave `I` and `myhouse` open, the two predicted combinations are exactly the smallest (D4). |
| 9.4 | In `ana_ben_tea` the note "no symmetry is involved" does not hold under W7 | **Confirmed** (D5). |
| 11.1 | E19, default space: independent for both marks | **Confirmed**: 13,056 items in 51 books, all independent. |
| 11.1 | E19 under `e19_rule_family`: in arms R and S one mark derivable, the other excluded, and the derivable one is the stored target; in arm U the assumption is refuted | **Confirmed** in all 17 worlds: 2,176 derivable and 2,176 excluded in each of arms R and S; all 4,352 derivable marks are the stored targets; refuted in all 17 books of arm U. |
| 11.1 | Four worked records suffice, one for each combination, and no three do | **Confirmed** for world 0, arm R. |
| 11.2 | E19b: the statuses coincide in the two encodings | **Confirmed** on every item. |
| 11.3 | E1 `sym`: independent for all eight residents | **Confirmed** in all 24 symmetric books. |
| 11.3 | E1 `c1`: derivable for the resident the book names; excluded or independent for the others | **Confirmed**: derivable for `nukifu`. The other seven are independent in the default space, and excluded under `distinct_names_except_first_person`. Under `distinct_names` as written the assumption is refuted, because it makes `I` and `nukifu` two. |
| 11.3 | E1 `c2`: independent in the default space | **Confirmed.** |
| 11.4 | Pilot, default space: independent in both families | **Confirmed**: 17,408 items in 34 books. |
| 11.4 | Pilot under `pilot_inheritance`: the kind's colour derivable in the neptune family; both colours independent in the independent family | **Confirmed.** |
| 11.4 | Pilot under all three assumptions, consistent condition: the other colour excluded for neptune items | **Confirmed.** In the scrambled condition the assumption is refuted in all 17 books. |

## 4. The rules of the built-in relations, as implemented

These readings are the rules that clause 7.2 left to be written out. They are part of the theory's own logic and are not laws about any world. A structure has a non-empty set of members; a member for each element token; a belonging relation between members; and a set of tuples of members for each relation word.

| Record | Holds in a structure when |
|---|---|
| `X belongs to K .` | the member X stands for belongs to the member K stands for |
| `S V O … .` | the tuple of the members the participants stand for is in the set for V |
| `not …` | the corresponding belonging or occurrence fails |
| `every K V O … .` | for every member m that belongs to K's member, the tuple (m, O, …) is in the set for V |
| `every K belongs to J .` | every member that belongs to K's member belongs to J's member |
| `no K …` | for every such member, it is not so |
| `X is the same as Y .` | the two tokens stand for the same member |
| `X is not the same as Y .` | they stand for different members |
| `there are at least N K .` | at least N different members belong to K's member |
| `there are at most N K .` | at most N different members belong to K's member |
| `if A and … then H or … .` | for every choice of members for the variables, if all conditions hold then at least one conclusion holds |
| `if A and … then never .` | for no choice of members do all the conditions hold |

Three consequences that are easy to miss:

- **Different tokens need not be different elements.** Two tokens may stand for one member. That is why counts are open in the default space (D3).
- **A structure may hold members no token stands for**, in any number (clause 1.10).
- **A kind is a member like any other.** Something may belong to `Fido`; `dog` may belong to `dog`. Nothing in the default space forbids it (D1).

A structure fits a body when every record of the body holds in it. The same token is the same element wherever it occurs (clause 9.3).

## 5. The working conventions

The conventions are the assistant's and provisional. Each has a switch in `l1/status.py` (class `Conventions`). To find what depends on a convention, every case of Part A that could be touched by it was run again with the switch off. "Answers that change" counts cases whose answer became different.

| | Convention | Answers that change without it | Which |
|---|---|---|---|
| W1 | A witness is a closed occurrence that is derivable, stated or not | 0 of 26 | With only stated occurrences as witnesses, every may-item of Part A keeps its status. |
| W2 | The kinds of an element are every K it derivably belongs to | 0 of 26 | With only stated belongings giving kinds, every may-item of Part A keeps its status. |
| W3 | A place may be left out (`*`) | 4 of 26 | `may dog bit *` and `may * bit man` in `bite`; `may dog bit *` and `may * bit *` in what the span `dog bit man` says. Two rows of the ruling 2 table rest on it. |
| W4 | A place may keep its element | 0 of 26 | With no place matching by sameness, every may-item of Part A keeps its status. |
| W5 | Load as written counts element tokens, relations and marks, and only what the body shows could be otherwise | 0 of 9 answers; every number | The answers "equal" stand either way. The numbers move: the four worked records of E19 have load 7 by W5, 9 if every part is counted, 8 if a relation word also counts as an element token (Q5, Q7). |
| W6 | Occurrences of one token change together | | Built into the count. The row "a sentence said twice" rests on it. |
| W7 | A symmetry exchanges element tokens, relation words included | 1 of 10 | With relation words kept in place, a recoding that renames them can no longer be matched (`ana_ben_uneven`). Every result on symmetries, counterparts, anchors and grades rests on W7, and so does D5. |
| W8 | A kind-level place matches through its members | 1 of 26 | `may dog flies` in `flying`: without W8 it is not said. |
| W9 | What a span says leaves out closed occurrences | 0 of 8 | The required items are unchanged; the listing only grows by closed occurrences. |
| W10 | Saying the same uses only the rules the body states | 1 of 4 | Without it `Rex belongs to dog .` and `Bill livesin Chillan .` say the same, because both follow from the body. This is the collapse the ruling warns of. |

In Part B the statuses use no convention. The loads of the E19 threshold study use W5 and W6, and the symmetries of E1 use W7.

## 6. The named assumptions used

Each is a file in `assumptions/` with its statement in plain words.

| Assumption | In one sentence | What it changed |
|---|---|---|
| `distinct_names` | Different element tokens are different elements. | In `luna`, `there are at least 2 dog` goes from independent to derivable. In `ring`, eight houses become derivable. It also makes `I` different from everyone, which excludes every `I is the same as N` (D4). |
| `distinct_names_except_first_person` | The same, leaving `I` and `myhouse` open. | With it the red-house case can be settled. Added by the assistant to show what makes D4 agree. |
| `rule_family` | One rule from the marks of the first two roles to the mark of the third holds for every entity, an entity has one such mark, and the two marks are two. | In `mini_e19` each withheld mark goes from independent to derivable, and the other mark to excluded. A fifth worked entity that breaks the rule refutes it. |
| `e19_rule_family` | The same, written for one world of E19. | In arms R and S it settles all 256 withheld items of a book. In arm U it is refuted. |
| `wife_husband` | If x is the wife of y then y is the husband of x, and the other way round. | The two spans go from not saying the same to saying the same. |
| `i_lives_in_one_house` | Nothing lives in two houses. | Needed, with others, for the red-house case through the resident. |
| `one_resident_each` | No house has two residents. | Needed for the red-house case through the house. |
| `one_colour_each` | Nothing has two colours. | Needed for both ways through the red-house case. |
| `i_is_a_resident` | `I` is the same as one of the eight residents. | Needed for the way through the resident. Refuted under `distinct_names`. |
| `myhouse_is_a_house` | `myhouse` is the same as one of the eight houses. | Needed for the way through the house. Refuted under `distinct_names`. |
| `i_live_in_my_house` | `I` lives in `myhouse`. | Needed in E1, where no sentence states it. Added by the assistant. |
| `fido_and_tom_have_no_members` | Nothing belongs to Fido and nothing belongs to Tom. | `may Fido bit Tom` in `bite_not` goes from derivable to excluded. Added by the assistant to show what makes D1 agree. |
| `pilot_inheritance` | What a kind has as its mark passes to whatever belongs to the kind. | In the pilot, the kind's colour of every neptune item goes from independent to derivable. |
| `one_mark_each` | Nothing has two marks. | With `pilot_inheritance` and `distinct_names`: the other colour of a neptune item becomes excluded; in the scrambled books the three together are refuted. |
| `e1_templates` | The wordings `E1/world.py` lists for one relation state that one relation; `i`, `me` and `my` are one element; `house k` and `my house` are each one element. | It is a reading taken from outside the records. It turns a book's 47 separate relations into 15 and lets the first person be one element. |

## 7. Part B: the existing worlds

In Part B a status is computed as follows. A "cannot be fitted" is always z3's answer. A "can be fitted" is given by showing a structure and checking every record against it; where no structure can be shown that way, z3 is asked. Section 8 says why. No book of any experiment is in conflict.

### 7.1 E19

Seventeen worlds (0 to 15 and the calibration world −1), three arms, 51 books. Each book has 896 records and 522 element tokens. In each book 128 entities are withheld, which gives 256 items.

| | Arm R | Arm S | Arm U |
|---|---|---|---|
| Books | 17 | 17 | 17 |
| Books in conflict | 0 | 0 | 0 |
| Default space: independent | 4,352 of 4,352 | 4,352 of 4,352 | 4,352 of 4,352 |
| Under `e19_rule_family`: derivable | 2,176 | 2,176 | |
| Under `e19_rule_family`: excluded | 2,176 | 2,176 | |
| Books where the assumption is refuted | 0 | 0 | 17 |
| Derivable mark is the stored target | 2,176 of 2,176 | 2,176 of 2,176 | not compared |
| Derivable mark is what `compatible` gives | 2,176 of 2,176 | 2,176 of 2,176 | `compatible` finds no function in 17 of 17 books |
| Faster path against engine S, default space | 3,400 of 3,400 agree | 3,400 of 3,400 | 3,400 of 3,400 |

For arm U the stored files list targets under rules R and S. Neither is the body's own, so there is nothing to compare; the experiment's solver and the program agree that no rule of the family fits.

**The threshold, world 0, arm R.** The class is the 256 withheld items. The pool is the 128 worked third-role records. The 768 other records of the book are taken as in hand.

| | |
|---|---|
| Records found to settle the class | 4, one for each combination of the first two marks |
| Their load as written | 7: four entities, the role, the two marks |
| The premises of the four entities | 12 records, load as written 14 |
| Any one of the four left out | the class is not settled (each of the four tried) |
| All 32 worked records of one combination left out | the class is not settled (each of the four combinations tried, with the 96 other records all in) |
| Default space, the whole pool | the class is not settled |

The four were found by adding records one at a time and removing the unnecessary, so the search alone gives an upper bound. That no three records settle the class follows from the row before last: any three records miss a combination, and fewer records leave open whatever more records leave open (LEAN_NOTES.md, claim 12).

By W5 neither `has` nor belonging is counted in these loads: the book has no other relation with three participants, and none other with two (Q7). The load of the 768 records in hand is 518.

**In one sentence:** in E19 the fresh entity's mark is independent in the default space, and derivable only under the named assumption that one rule of the family holds for every entity; under that assumption four worked examples are the threshold, against the 128 the learner was given.

### 7.2 E19b

The same seventeen worlds in two encodings, 102 books. The emoji books were read into L1 bodies using the experiment's table only for the four structural tokens (`belongs`, `to`, `has`, `.`) and for pairing tokens afterwards.

| | Arm R | Arm S | Arm U |
|---|---|---|---|
| Default space: items that coincide across encodings | 4,352 of 4,352 | 4,352 of 4,352 | 4,352 of 4,352 |
| Under `e19_rule_family`: items that coincide | 4,352 of 4,352 | 4,352 of 4,352 | refuted in both encodings, in 17 of 17 worlds |
| Faster path against engine S, each encoding | 3,400 of 3,400 | 3,400 of 3,400 | 3,400 of 3,400 |

Each pair of books has the same number of records (896) and of element tokens (522).

**In one sentence:** what the records of E19b fix is the same in both encodings, item for item, as clause 4.2 says; the difference in recovery between the encodings belongs to the learner.

### 7.3 The E2/E3 pilot

Seventeen worlds, two conditions, 34 books. Each book has 1,536 records and 774 element tokens. The families were read off the text: 128 stated, 128 neptune and 128 independent entities in each book. The lines were read literally: `has mark`, `the mark of … is` and `includes` are three relations.

| Space | Family | Consistent (17 books) | Scrambled (17 books) |
|---|---|---|---|
| Default | neptune | 4,352 independent | 4,352 independent |
| | independent | 4,352 independent | 4,352 independent |
| `pilot_inheritance` | neptune | 2,176 derivable (the kind's colour), 2,176 independent (the other colour) | the same |
| | independent | 4,352 independent | 4,352 independent |
| `pilot_inheritance` + `one_mark_each` + `distinct_names` | neptune | 2,176 derivable, 2,176 excluded | assumption refuted in 17 of 17 books |
| | independent | 4,352 independent | |

In the scrambled books `pilot_inheritance` with `one_mark_each` alone is not refuted: the two colours may then be one. It takes `distinct_names` as well.

| Comparison | Consistent | Scrambled |
|---|---|---|
| Neptune: the stored colour is the one derivable under `pilot_inheritance` | 2,176 of 2,176 | 2,176 of 2,176 |
| Neptune: agrees with the experiment's `reference` | 2,176 of 2,176 | 2,176 of 2,176 |
| Independent: the stored colour is derivable | 0 of 2,176 | 0 of 2,176 |
| Independent: agrees with `reference` (nothing derived) | 2,176 of 2,176 | 2,176 of 2,176 |

**In one sentence:** the pilot's "derivable" items are not derivable in the default space; they are derivable only under the named assumption `pilot_inheritance`, which no record of the books states.

A second point follows from the literal reading. `the mark of K is C` is a relation of its own. So even under `pilot_inheritance`, a book that gave the kind's mark only in that wording would leave the entity's mark independent. Here every kind's mark is given in both wordings.

### 7.4 E1

Thirty books: eight for the symmetric condition in each of three sizes, and one each for `c1` and `c2` in each size (F5). Every line of every book is made from a template of `E1/world.py`.

**The ring part can be analysed alone.** In every book and in both readings, the part on the invented world shares no element token with the ring and the first-person sentences. This was checked. The ring part is the same for the three sizes. The results below are for the ring part.

| Size | Lines | Records, reading A | Records, reading B | Element tokens, A / B |
|---|---|---|---|---|
| S | 5,687 | 5,687 | 1,946 | 360 / 327 |
| M | 22,538 | 22,538 | 7,683 | 1,076 / 1,043 |
| L | 89,381 | 89,381 | 30,444 | 3,961 / 3,928 |

The figures are for the symmetric books. A `c1` book has three more lines and, in reading B, one more record. A `c2` book has one more element token, `red`. No book is in conflict in either reading.

**Reading B, under `e1_templates`.** The ring part has 37 records (38 in `c1`).

| Condition | `I is the same as N`, default space | Under `distinct_names_except_first_person` | Symmetries of the ring part |
|---|---|---|---|
| `sym` | independent for all eight residents | independent for all eight | the eight residents are exchanged with one another, and so are the eight houses |
| `c1` | derivable for `nukifu`; independent for the other seven | derivable for `nukifu`; excluded for the other seven | the seven other residents are exchanged, and their seven houses |
| `c2` | independent for all eight | independent for all eight | the seven residents of white houses are exchanged, and their houses |

Under `distinct_names` as written every `I is the same as N` is excluded in `sym` and `c2`, and in `c1` the assumption is refuted (Q2). No symmetry exchanges `I` with a resident: unlike the body `ring` of section 9.4, the books say things of the narrator that they say of no resident. The symmetries exchange the candidates among themselves, which is what clause 5.2 speaks of. Under W7 two groups of relation words are exchanged as well (`haswell` with `hastower`, and the four first-person relations).

**The red-house condition.** The item is `I is the same as nukifu`; `nukifu` lives in `h6`, the one red house.

| Candidates | Combinations tried | Smallest combinations under which it is derivable |
|---|---|---|
| The six of section 9.4 | 64 | none. 8 exclude it, 24 are refuted |
| The six, with `distinct_names_except_first_person` and `i_live_in_my_house` | 256 | two, of five assumptions each |

The two are:

1. `distinct_names_except_first_person`, `one_colour_each`, `myhouse_is_a_house`, `one_resident_each`, `i_live_in_my_house`;
2. `distinct_names_except_first_person`, `one_colour_each`, `i_is_a_resident`, `i_lives_in_one_house`, `i_live_in_my_house`.

**In one sentence, answering the point under ruling 5:** the red-house control of E1 is not derivable in the default space, and it becomes derivable only under five named assumptions together, one of which, that the narrator lives in "my house", no sentence of the book states.

This bears on how the E1 result was read. The record says that C2 "was not recovered by either learner", and offers two readings: the rule was never carried by the records, or the learner lacks capacity. The program shows the first holds for these books as they are written: what would settle the narrator's identity is not in the records.

**The eight books of the symmetric condition.** For each size the eight books give the same body as a set of records, in both readings, from eight different orders of lines. `c1` and `c2` have one book each.

**Reading A, literal.** A book has 47 separate relations (50 in `c1`), 17 of them in the ring part (20 in `c1`). `i`, `me` and `my` are three tokens. Nothing about whom `i` names is derivable, in any condition: `i is the same as X` is independent for every other token of the ring part. This holds in `c1` too, where "i am nukifu" is then a relation between `i` and `nukifu` and not a sameness.

## 8. What could not be computed, and why

- **Engine E on larger bodies.** Engine E answers only where its list has at most two million structures. It gave `undecided (too large)` for `ring`, `ring_red` and `mini_e19`, for every body with a rule of several variables, for most may-items with two places, and for every book of Part B. Of the 119 Part A cases with an expected answer, 35 were cross-checked by engine E in full. In the 300 random bodies, 3,000 statuses were put to both engines; engine E answered and agreed on 1,932 of them and declined the rest.
- **Engine E's "no" when many members are called for.** See F1. Engine E then answers `undecided (two further members may not be enough)`.
- **A fitting structure from z3 alone on the large books.** Under `e19_rule_family`, z3 did not find a structure for an E19 book within 60 seconds. Under `pilot_inheritance` it took 45 to 59 seconds to show that one item can fail. So these answers come from structures that are shown and checked (F3).
- **One part of one sample check.** Section 6.5 asks that the faster path be checked against engine S on 200 items for each world. In the default space this was done in full for every book: 30,600 items for E19 and E19b together and 6,800 for the pilot, with no difference. Under `pilot_inheritance` engine S was asked whether each sampled item called derivable can fail (3,938 items: it cannot, as the faster path says) and whether each item called independent can hold (2,862 items: it can). It was not asked whether those 2,862 items can fail, for the reason just given (F4).
- **Load of a number record or a rule.** W5 does not say how to count them. The answer is `undecided` (Q6).
- **Load in its world.** It cannot be computed in general. The program gives an upper bound from a search over spans of at most as many records as the given span (at most two), over the body's tokens, and says how far it searched. No row of a decided table rests on it.
- **The threshold of E19 as an exact minimum of load.** The pool has 128 records. The search gives an upper bound, and the direct checks show that no fewer than four records will do. Whether another four records have a smaller load was not searched; by the count of W5 every such four has load 7.
- **What a span says, for the books of Part B.** It is required only for bodies of at most 30 element tokens. For larger bodies the program answers `undecided (too large)`.
- **Rows out of scope.** The two sentences about primes; the six choices of the English sentence; 1 and −1 among the integers; the programme's claim about learners; and the fable inside a larger corpus.
- **Learners.** Part B reads no learner's results, as section 11.5 says.

## 9. How to reproduce

All commands are run from inside `rung_one/`, after the installation in `README.md`.

| Command | What it does | Time on this machine |
|---|---|---|
| `.venv/bin/python -m pytest` | Part A: 249 tests, of which 4 are expected failures | about 2 minutes |
| `.venv/bin/python run_part_a.py` | writes `results/part_a.json` | about 3 minutes |
| `.venv/bin/python run_worlds.py` | Part B: writes `results/e19.json`, `e19b.json`, `pilot.json`, `e1.json` | about 3 minutes |

The machine has 8 cores; `run_worlds.py` uses them all, and the other two commands use one.

| Package | Version |
|---|---|
| Python | 3.13.5 |
| z3-solver | 5.5.0.0 |
| networkx | 3.7 |
| pytest | 9.2.0 |

No other package was added.

Seeds are fixed and written into the result files: 20261221 for the random bodies, the recoding and the samples; 0 for the solver. The result files carry no clock time. Both scripts were run twice and gave identical files.

**What has changed in the repository.** Only files under `rung_one/`. The command `git diff --stat main -- . ':!rung_one'` prints nothing. The work is on the branch `rung-one`, one commit for each step of section 12. Nothing was pushed to `main` and no pull request was opened.
