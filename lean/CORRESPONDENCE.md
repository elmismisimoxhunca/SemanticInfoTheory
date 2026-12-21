# Lean, first stage: correspondence

Written 21 December 2026 by the assistant. The clauses are the owner's; the Lean definitions and the sentences that tie the two together are the assistant's.

This file goes through every definition and theorem of the project, file by file. Each entry gives the Lean name, the words of the clause it writes down, and one or two sentences saying why the Lean says what the clause says.

- "Clause 1.3" and the like refer to `../meaning_theory/RULINGS.md`. "The brief" is `SPEC.md` in this folder. "Rung one" is `../rung_one/SPEC.md`.
- The quoted words stand in an indented block. Where the source is a table, they are the cells of its row.
- Where the brief gives the plain statement and no clause has those words, the brief's words are quoted.
- The Lean statements themselves are in `REPORT.md`, section 3, copied from the source.
- At the end of each file's section, a table lists the helper lemmas. A helper lemma writes down no clause. It is a step used in the proofs, and the table says in one sentence what it states.

Every declaration of the project appears here once. A script checks that.


---

## `MeaningTheory/Abstract/Status.lean`

Frames, fits, agreement, the three statuses.

### `Frame`

**Source.** The brief, section 5.1; clause 1.1.

> A **frame** consists of: a type of structures; a type of records; a type of items; a relation "this record holds in this structure"; and a relation "this item holds in this structure".

**Why the Lean says the same.** The five fields are the five parts the brief lists, in the same order. Nothing is said of what a record or an item looks like, so the same proofs serve L1 and any later language. An item fails in a structure when it does not hold there; that needs no field of its own.

### `Body`, `Space`

**Source.** The brief, section 5.1; clause 1.2.

> A **body** is a set of records. A **space** is a set of structures.

**Why the Lean says the same.** A body is Lean's `Set` of records and a space is its `Set` of structures. Clause 1.2 says a space is "given by a vocabulary and the laws every structure in it obeys"; at this level only the set that results is used.

### `Fits`

**Source.** Clause 1.2.

> A structure fits a body of records when everything the body states holds in it.

**Why the Lean says the same.** "Everything the body states" is taken record by record: every record of the body holds in the structure. That is the brief's wording of the same clause.

### `Agrees`

**Source.** Clause 1.9; the brief, section 5.1.

> Records conflict when no structure of the default space fits them all.

**Why the Lean says the same.** Agreeing is the opposite of conflicting, with the space left open as the brief asks: some structure of the space fits the body.

### `Derivable`

**Source.** Clause 1.3.

> Relative to a body and a structure space, an item is **derivable** if it holds in every structure of the space that fits the body, **excluded** if it fails in every one, and **independent** if it holds in some and fails in others.

**Why the Lean says the same.** The definition is the first part of the clause word for word: for every structure of the space, if it fits the body then the item holds in it.

### `Excluded`

**Source.** Clause 1.3.

> Relative to a body and a structure space, an item is **derivable** if it holds in every structure of the space that fits the body, **excluded** if it fails in every one, and **independent** if it holds in some and fails in others.

**Why the Lean says the same.** The second part of the clause: for every structure of the space, if it fits the body then the item does not hold in it. "Fails" is "does not hold".

### `Independent`

**Source.** Clause 1.3.

> Relative to a body and a structure space, an item is **derivable** if it holds in every structure of the space that fits the body, **excluded** if it fails in every one, and **independent** if it holds in some and fails in others.

**Why the Lean says the same.** "Holds in some and fails in others" is written as two statements: some structure of the space fits the body and the item holds in it; some structure of the space fits the body and the item fails in it.

### `Settled`

**Source.** Clause 8.1.

> ... settles every item of the class, making each derivable or excluded.

**Why the Lean says the same.** Settled is "derivable or excluded", as the clause glosses it.

### `Narrower`

**Source.** Clause 1.5.

> A narrower space is an assumption and must be named as one.

**Why the Lean says the same.** One space is narrower than another when it is contained in it. The brief words it so: "a space contained in another".

### `States`

**Source.** The brief, section 5.1; clause 5.1.

> a record states an item when, in every structure, the item holds whenever the record does

**Why the Lean says the same.** The definition is the brief's sentence. It speaks of every structure of the frame and not only of a space, so whether a record states an item does not depend on any assumption.

### `ExactlyOne`

**Source.** No clause; a helper for A1 and C3.

**Why it is here.** It lists the three cases in which one of three statements holds and the other two do not. It is not a notion of the theory.

### `independent_iff_not_settled`

**Source.** Clauses 1.3 and 1.9.

> ... and independent otherwise.

**Why the Lean says the same.** Clause 1.3 says "holds in some and fails in others"; clause 1.9 says "otherwise". The theorem shows the two ways of speaking agree: an item is independent exactly when it is neither derivable nor excluded.

### `A1_one_status_and_only_one`

**Source.** Clause 1.3; the brief, A1.

> If a body agrees in a space, then for every item exactly one of derivable, excluded, independent holds.

**Why the Lean says the same.** The hypothesis is that the body agrees in the space. The conclusion is `ExactlyOne` of the three statuses, for an item chosen freely.

### `A2_without_agreement_statuses_collapse`

**Source.** Clauses 1.3 and 1.9; the brief, A2.

> If a body does not agree in a space, every item is both derivable and excluded.

**Why the Lean says the same.** The hypothesis is that the body does not agree; the conclusion holds for every item and gives both statuses at once. With no structure that fits, "in every structure that fits" asks for nothing.

### `not_agrees_of_derivable_of_excluded`

**Source.** Clause 1.9; the converse of A2.

**Why it is here.** If one item is both derivable and excluded, the body does not agree. With A2 this says that conflict is exactly the case in which the plain statuses stop telling anything apart.

### `A3_stated_item_is_derivable`

**Source.** Clauses 1.3 and 5.2; the brief, A3.

> The records state it, so every structure that fits them agrees.

**Why the Lean says the same.** The record is in the body and states the item; the conclusion is that the item is derivable, in any space. The quoted words are from the table under ruling 5, where this step is used.

### Helper lemmas of this file

| Lean name | What it states |
|---|---|
| `Fits.mono` | A structure that fits a body fits every smaller body. |
| `fits_empty` | Every structure fits the body with no records. |
| `fits_insert` | A structure fits a body with one more record exactly when that record holds in it and it fits the body. |
| `fits_union` | A structure fits the union of two bodies exactly when it fits each. |
| `Agrees.mono_body` | If a body agrees in a space, every smaller body agrees in it. |
| `Agrees.mono_space` | If a body agrees in a space, it agrees in every wider space. |
| `agrees_empty` | The body with no records agrees in every space that has a structure. |
| `Agrees.nonempty` | A space in which some body agrees has a structure. |
| `Independent.not_derivable` | An independent item is not derivable. |
| `Independent.not_excluded` | An independent item is not excluded. |
| `Independent.not_settled` | An independent item is not settled. |
| `Independent.agrees` | If an item is independent of a body in a space, the body agrees in it. |
| `Agrees.not_derivable_and_excluded` | If a body agrees in a space, no item is both derivable and excluded. |


---

## `MeaningTheory/Abstract/Change.lean`

How statuses change as records or spaces change.

### `B1_settled_stays_settled`

**Source.** "Consequences awaiting proof", statement 1.

> While the records agree, what is settled stays settled, and open items can only close.

**Why the Lean says the same.** `B ⊆ B'` says the first body is contained in the larger one. The two implications say that derivable stays derivable and excluded stays excluded. No agreement is needed for this part.

### `B1_settled_keeps_status`

**Source.** "Consequences awaiting proof", statement 1.

> While the records agree, what is settled stays settled, and open items can only close.

**Why the Lean says the same.** With the larger body still agreeing and the item settled for the smaller, each of the three statuses holds for the smaller body exactly when it holds for the larger. That is "keeps its status".

### `B1_only_independent_can_change`

**Source.** "Consequences awaiting proof", statement 1.

> While the records agree, what is settled stays settled, and open items can only close.

**Why the Lean says the same.** "Only independent items can change" is written the other way round: if any of the three statuses differs between the two bodies, the item was independent of the smaller one. So an open item may close, and a settled one cannot open.

### `B2_narrower_space_settles_more`

**Source.** Clause 1.5; the brief, B2.

> An item derivable in a space is derivable in every narrower space, and likewise for excluded.

**Why the Lean says the same.** `F.Narrower S' S` says the first space is contained in the second. The two implications carry derivable and excluded from the wider space to the narrower.

### `B2_settled_keeps_status`

**Source.** Clause 1.5; the brief, B2.

> Hence, if the body still agrees in the narrower space, every settled item keeps its status.

**Why the Lean says the same.** With agreement in the narrower space and the item settled in the wider, each status holds in the one space exactly when it holds in the other.

### `B3_new_record_settles_open_item`

**Source.** Clause 5.1, second sentence.

> New records can move an item from independent to derivable or excluded.

**Why the Lean says the same.** `insert r B` is the body with the record added. The hypotheses are those of section 7: the item is independent and the record states it. The conclusion is that the item is derivable from the enlarged body.

### `derivable_insert_of_states`

**Source.** Clause 5.1, second sentence.

> New records can move an item from independent to derivable or excluded.

**Why the Lean says the same.** The same as B3 without the hypothesis that the item was independent. The proof of B3 never uses it.

### `B3_new_record_settles_open_item_of_agrees`

**Source.** Clause 5.1, second sentence.

> New records can move an item from independent to derivable or excluded.

**Why the Lean says the same.** "Move ... to derivable" is meant as: derivable and nothing else. That holds when the enlarged body still agrees, and the theorem says so.

### `excluded_insert_of_item_fails_under_record`

**Source.** Clause 5.1, second sentence.

> New records can move an item from independent to derivable or excluded.

**Why the Lean says the same.** The half of the clause that says "or excluded". If the item fails in every structure in which the new record holds, the item is excluded from the enlarged body.

### `TwoWays`, `smallFrame`

**Source.** The brief, B4.

> Exhibit a small frame ...

**Why the Lean says the same.** The frame has two structures. Each record and each item is named after one of the two and holds in that one only, so a single record is enough to pin a structure down.

### `B4_status_under_assumption_lasts_only_while_records_fit`

**Source.** Clause 1.5; "Consequences awaiting proof", statement 4.

> A status held under a named assumption lasts only while the records fit the assumption.

**Why the Lean says the same.** The theorem says that a frame, a body, a space, a narrower space, an item and a record exist with the five properties B4 lists, in its order. In the proof the body has no records, the narrower space holds the first structure only, and the added record is the one that holds only in the second.

### Helper lemmas of this file

| Lean name | What it states |
|---|---|
| `Derivable.mono_body` | An item derivable from a body is derivable from every larger body. |
| `Excluded.mono_body` | An item excluded from a body is excluded from every larger body. |
| `Derivable.mono_space` | An item derivable in a space is derivable in every narrower space. |
| `Excluded.mono_space` | An item excluded in a space is excluded in every narrower space. |


---

## `MeaningTheory/Abstract/Conflict.lean`

Largest agreeing sets.

### `LargestAgreeing`

**Source.** Clause 1.9; the brief, section 5.1.

> a subset of the body that agrees in the space, and that cannot be enlarged within the body without ceasing to agree

**Why the Lean says the same.** Three parts: the set is contained in the body; it agrees; and every agreeing set that lies between it and the body is the set itself. "Largest" is thus by inclusion, as the brief words it.

### `DerivableUnderConflict`, `ExcludedUnderConflict`

**Source.** Clause 1.9.

> An item is derivable if it is derivable from every largest set of records that agree among themselves, excluded if it is excluded from every one, and independent otherwise.

**Why the Lean says the same.** Derivable under conflict: derivable from every largest agreeing set of the body. Excluded under conflict: excluded from every one. Both follow the clause word for word.

### `IndependentUnderConflict`

**Source.** Clause 1.9.

> An item is derivable if it is derivable from every largest set of records that agree among themselves, excluded if it is excluded from every one, and independent otherwise.

**Why the Lean says the same.** "Independent otherwise" is written as: neither derivable under conflict nor excluded under conflict.

### `commonRecords`

**Source.** Ruling 1, after the table of Genoveva; the brief, C5.

> Whatever the conflict does not touch keeps its ordinary status.

**Why the Lean says the same.** The records the conflict does not touch are taken, as the brief says, to be the records that belong to every largest agreeing set. The notion is local to C5.

### `largestAgreeing_iff_no_record_can_be_added`

**Source.** Rung one, section 6.4.

> a set of its records that some structure of the default space fits, and to which no further record of the body can be added without losing that

**Why the Lean says the same.** The right-hand side is rung one's sentence: an agreeing subset such that adding any further record of the body loses agreement. The theorem shows it says the same as the brief's definition, so the program and the proofs speak of the same sets.

### `C1_agreeing_subset_in_largest_agreeing`

**Source.** Clause 1.9; the brief, C1.

> Every agreeing subset of a finite body is contained in a largest agreeing set of that body.

**Why the Lean says the same.** `B.Finite` says the body is finite. Given an agreeing subset, the conclusion gives a largest agreeing set of the body that contains it.

### `C1_largest_agreeing_exists`

**Source.** Clause 1.9; the brief, C1.

> In particular a finite body has at least one.

**Why the Lean says the same.** The set with no records agrees in any space that has a structure, so the first part applies to it. `S.Nonempty` is the brief's "non-empty spaces".

### `C2_with_agreement_conflict_statuses_are_plain`

**Source.** Clauses 1.9 and 1.3; the brief, C2.

> If a finite body agrees, its only largest agreeing set is itself, and the statuses under conflict coincide with the plain statuses.

**Why the Lean says the same.** The first part says a set is a largest agreeing set of the body exactly when it is the body. The second gives, for every item, the three statuses under conflict as the three plain ones.

### `C3_one_status_and_only_one_under_conflict`

**Source.** Clause 1.9; the brief, C3.

> For a finite body and a non-empty space, exactly one of derivable, excluded, independent under conflict holds.

**Why the Lean says the same.** The same shape as A1, with the statuses under conflict. The two hypotheses are the brief's: a finite body and a space that has a structure.

### `C4_reopened_never_reversed`

**Source.** "Consequences awaiting proof", statement 3.

> When a new record conflicts with the others, a settled item can be reopened but never reversed. What was derivable can become independent, never excluded, and what was excluded can become independent, never derivable. It is reopened exactly when some largest agreeing set of the records no longer settles it.

**Why the Lean says the same.** The smaller body agrees and lies inside a larger finite body. "Never excluded" is: derivable from the smaller, hence not excluded under conflict from the larger. "Never derivable" is the same with the two statuses exchanged.

### `reopened_iff_of_derivable`, `reopened_iff_of_excluded`

**Source.** "Consequences awaiting proof", statement 3, last sentence.

> When a new record conflicts with the others, a settled item can be reopened but never reversed. What was derivable can become independent, never excluded, and what was excluded can become independent, never derivable. It is reopened exactly when some largest agreeing set of the records no longer settles it.

**Why the Lean says the same.** "Reopened" is: independent under conflict from the larger body. The theorems say when that happens: exactly when some largest agreeing set does not make the item derivable (or, for an excluded item, does not exclude it). This is "no longer settles it as before"; see `QUESTIONS_FOR_OWNER.md`, question 5.

### `C5_untouched_by_conflict_stays_derivable`, `C5_untouched_by_conflict_stays_excluded`

**Source.** Ruling 1, after the table of Genoveva; the brief, C5.

> Whatever the conflict does not touch keeps its ordinary status.

**Why the Lean says the same.** If the item is derivable from the records that belong to every largest agreeing set, it is derivable under conflict; the companion says the same for excluded. The item's "ordinary status" is read as its status from the untouched records.

### `reopened_though_every_largest_agreeing_set_settles`

**Source.** "Consequences awaiting proof", statement 3, last sentence.

> When a new record conflicts with the others, a settled item can be reopened but never reversed. What was derivable can become independent, never excluded, and what was excluded can become independent, never derivable. It is reopened exactly when some largest agreeing set of the records no longer settles it.

**Why the Lean says the same.** A checked example in the small frame of B4: an item is reopened although each largest agreeing set settles it, one way or the other. It shows why the last sentence has to be read as in the two theorems above.

### `threeWaysFrame`, `independent_of_untouched_records_yet_derivable_under_conflict`

**Source.** Ruling 1, after the table of Genoveva.

> Whatever the conflict does not touch keeps its ordinary status.

**Why the Lean says the same.** A checked example with three structures and two records that conflict. The item is independent of the untouched records, of which there are none, and yet derivable under conflict. So the sentence cannot be carried over to independent items.

### `statuses_under_conflict_collapse_in_empty_space`

**Source.** Clause 1.9; the brief, section 7.3.

> Work with finite bodies and non-empty spaces.

**Why the Lean says the same.** In a space with no structure nothing agrees, a body has no largest agreeing set, and every item is both derivable and excluded under conflict. It shows that C3 needs its hypothesis on the space.

### `thresholdFrame`, `infinite_body_with_no_largest_agreeing_set`

**Source.** Clause 1.9; the brief, section 7.3.

> Work with finite bodies and non-empty spaces.

**Why the Lean says the same.** A checked example: structures, records and items are numbers, and record `n` holds in structure `M` when `n ≤ M`. The body of all records has no largest agreeing set. It shows that C1 and C3 need the body to be finite.

### Helper lemmas of this file

| Lean name | What it states |
|---|---|
| `largestAgreeing_iff_maximal` | A largest agreeing set is a greatest element, in Mathlib's sense, among the agreeing subsets of the body. |
| `LargestAgreeing.subset` | A largest agreeing set is contained in the body. |
| `LargestAgreeing.agrees` | A largest agreeing set agrees. |
| `largestAgreeing_diff_singleton` | If a body does not agree but agrees once one of its records is left out, then what is left is a largest agreeing set. |
| `largestAgreeing_iff_eq_of_agrees` | If a body agrees, its only largest agreeing set is itself. |
| `derivableUnderConflict_iff_of_agrees` | If a body agrees, derivable under conflict is derivable. |
| `excludedUnderConflict_iff_of_agrees` | If a body agrees, excluded under conflict is excluded. |
| `independentUnderConflict_iff_of_agrees` | If a body agrees, independent under conflict is independent. |
| `commonRecords_subset` | The records the conflict does not touch are records of the body. |
| `commonRecords_subset_of_largestAgreeing` | The records the conflict does not touch lie in every largest agreeing set. |
| `commonRecords_eq_of_agrees` | If a body agrees, the conflict touches none of its records. |


---

## `MeaningTheory/Abstract/Limit.lean`

The limit.

### `Answer`

**Source.** The brief, D1.

> an answer yes or no

**Why the Lean says the same.** A type with two members, `yes` and `no`.

### `D1_nothing_independent_with_a_guarantee`

**Source.** Clause 5.1, first sentence.

> Nothing independent in the structure space can be obtained from the records with a guarantee.

**Why the Lean says the same.** A rule is any function from bodies to answers. For an independent item the theorem gives a structure of the space that fits the body and in which the rule's answer for that body is wrong. So no rule's answer is safe in every structure that the records allow, which is what "with a guarantee" asks. The rule has the body as its only argument, so this is D2 as well.

### `limit_for_rule_placed_in_a_structure`

**Source.** Clause 5.1, first sentence.

> Nothing independent in the structure space can be obtained from the records with a guarantee.

**Why the Lean says the same.** The same for a rule that is handed a structure too, as a reader placed in a world would be. As long as its answer for the body is the same whatever structure it is handed, some structure that fits the body makes that answer wrong.

### `Guaranteed`

**Source.** Clause 5.1, first sentence; a local notion.

> Nothing independent in the structure space can be obtained from the records with a guarantee.

**Why the Lean says the same.** An answer comes with a guarantee when it is right in every structure of the space that fits the body. It is used only to state the two theorems below.

### `guaranteed_answer_exists_iff_settled`, `independent_iff_no_guaranteed_answer`

**Source.** Clause 5.1, first sentence; ruling 1, consequences.

> The first limit reads: nothing independent in the space can be obtained with a guarantee.

**Why the Lean says the same.** An answer with a guarantee exists exactly when the item is settled, and so an item is independent exactly when no answer comes with a guarantee. The limit is therefore exact: it bars the independent items and no others.


---

## `MeaningTheory/Abstract/Recoding.lean`

Recodings and symmetries of frames.

### `Recoding`

**Source.** Clause 4.2; the brief, section 5.1.

> one-to-one correspondences between the records, the items and the structures of two frames, under which a record or an item holds in a structure exactly when its counterpart holds in the counterpart structure

**Why the Lean says the same.** Three fields are the three one-to-one correspondences (`≃`). Two fields say that a record, and an item, holds in a structure exactly when its counterpart holds in the counterpart structure.

### `symm`

**Source.** Clause 4.2.

> What records fix is unchanged by recoding.

**Why the Lean says the same.** A recoding read backwards is a recoding. It is what lets E1 be used in both directions.

### `E1_recoding_preserves_statuses`

**Source.** Clause 4.2, first sentence.

> What records fix is unchanged by recoding.

**Why the Lean says the same.** `ρ.recMap '' B` is the counterpart body: the counterparts of the records of `B`. The hypothesis says the recoding maps the one space onto the other. The three statements say that each status holds of the item exactly when it holds of its counterpart. What records fix is their statuses, so this is the sentence of the clause.

### `E2_recoding_preserves_conflict`

**Source.** Clauses 4.2 and 1.9; the brief, E2.

> Recoding preserves largest agreeing sets and the statuses under conflict.

**Why the Lean says the same.** Three parts: a set is a largest agreeing set exactly when its counterpart is one of the counterpart body; every largest agreeing set of the counterpart body arises so; and each status under conflict holds of an item exactly when it holds of its counterpart.

### `Recoding.IsSymmetry`

**Source.** Clauses 4.2 and 5.2; the brief, section 5.1.

> a recoding of a frame onto itself that maps the body onto itself and the space onto itself

**Why the Lean says the same.** The recoding goes from a frame to the same frame. The two conditions say that the counterparts of the body's records are exactly the body's records, and the same for the structures of the space.

### `E3_symmetry_preserves_statuses`, `E3_symmetry_preserves_statuses_under_conflict`

**Source.** Clauses 4.2 and 5.2; the brief, E3.

> If a symmetry of a body in a space maps one item to another, the two items have the same status.

**Why the Lean says the same.** `ρ.itemMap i = j` says the symmetry maps the one item to the other. "The same status" is written as: each of the three statuses holds of the one exactly when it holds of the other. The companion says the same of the statuses under conflict.

### Helper lemmas of this file

| Lean name | What it states |
|---|---|
| `fits_iff` | A structure fits a body exactly when its counterpart fits the counterpart body. |
| `agrees_iff` | A body agrees in a space exactly when its counterpart agrees in the counterpart space. |
| `derivable_iff` | An item is derivable exactly when its counterpart is derivable from the counterpart body in the counterpart space. |
| `excluded_iff` | An item is excluded exactly when its counterpart is excluded from the counterpart body in the counterpart space. |
| `independent_iff` | An item is independent exactly when its counterpart is independent of the counterpart body in the counterpart space. |
| `largestAgreeing_iff` | A set of records is a largest agreeing set of a body exactly when its counterpart is a largest agreeing set of the counterpart body. |
| `largestAgreeing_image_iff` | Every largest agreeing set of the counterpart body is the counterpart of a largest agreeing set of the body. |
| `derivableUnderConflict_iff` | Derivable under conflict is preserved by a recoding. |
| `excludedUnderConflict_iff` | Excluded under conflict is preserved by a recoding. |
| `independentUnderConflict_iff` | Independent under conflict is preserved by a recoding. |
| `IsSymmetry.symm` | A symmetry read backwards is a symmetry. |


---

## `MeaningTheory/L1/Syntax.lean`

Tokens, terms, atoms, literals, records.

### `Term`

**Source.** The brief, section 5.2; rung one, section 5.1.

> A **term** is a token or a variable.

**Why the Lean says the same.** Two cases: a token of the type `T`, or a variable. Variables are numbered; rung one writes them `?x`, and the spelling plays no part.

### `Atom`

**Source.** The brief, section 5.2.

> An **atom** is one of: a belonging between two terms; a relation word applied to a list of terms; sameness of two terms.

**Why the Lean says the same.** Three cases, in the brief's order. The relation word is a token and not a term, so a variable cannot stand in its place, as in rung one.

### `Literal`

**Source.** The brief, section 5.2.

> A **literal** is an atom or its denial.

**Why the Lean says the same.** Two cases: the atom, or its denial.

### `Record`

**Source.** The brief, section 5.2.

> A **clause** is a finite list of literals. ... A **record** is a clause, or a number record: at least n members belong to K, or at most n members belong to K.

**Why the Lean says the same.** Three cases: a list of literals, "at least `n` `K`", and "at most `n` `K`". The two number records are form R6 of rung one; they need no further definition.

### `Literal.negate`

**Source.** Rung one, section 5.2, form R7.

**Why it is here.** The opposite of a literal. It is used to write a rule as a clause: "if A then H" is "not A, or H".

### `belongs`, `occurs`, `notBelongs`, `notOccurs`, `same`, `notSame`

**Source.** Rung one, section 5.2, forms R1, R2, R3 and R5; the brief, section 5.2.

> R1, R2, R3 and R5 are clauses of one literal with no variable

**Why the Lean says the same.** Each is a clause of one literal over tokens only: a belonging, a relation word applied to its participants in order, a sameness, or the denial of one of these.

### `everyOccurs`, `everyBelongs`, `noOccurs`, `noBelongs`

**Source.** Rung one, section 5.2, form R4; the brief, section 5.2.

> `every K V O` is the clause "x does not belong to K, or V holds of x and O"; `no K V O` likewise

**Why the Lean says the same.** Each is a clause of two literals with one variable `x`: "`x` does not belong to `K`", and then what is said of `x`. For `every` the second literal is an atom, for `no` its denial. The variable is put in the first place, as rung one says.

### `rule`, `never`

**Source.** Rung one, section 5.2, form R7.

> `if A and A ... then H or H ... .`, or `... then never .`

**Why the Lean says the same.** A rule is the clause made of the opposite of each condition followed by the conclusions. `never` is the rule with no conclusion, so it says the conditions cannot hold together.

### `Term.map`, `Atom.map`, `Literal.map`, `Record.map`

**Source.** Rung one, section 7.7; clause 4.2.

> Recoding a body: replace each element token by another under a one-to-one map.

**Why the Lean says the same.** Each replaces every token, the relation word included, and leaves variables and numbers as they are. Relation words are tokens (clause 7.1), so they are replaced with the rest.

### `mapEquiv`

**Source.** Clause 4.2.

> What records fix is unchanged by recoding.

**Why the Lean says the same.** A one-to-one exchange of tokens gives a one-to-one correspondence of records. This is the first of the three correspondences a recoding of frames needs.

### Helper lemmas of this file

| Lean name | What it states |
|---|---|
| `Term.map_id` | Replacing each token by itself changes no term. |
| `Term.map_map` | Replacing tokens twice in a term is replacing them once by the combined replacement. |
| `Term.map_id_fun` | The same as `Term.map_id`, said of the replacement as a whole. |
| `Atom.map_id` | Replacing each token by itself changes no atom. |
| `Atom.map_map` | Replacing tokens twice in an atom is replacing them once by the combined replacement. |
| `Literal.map_id` | Replacing each token by itself changes no literal. |
| `Literal.map_map` | Replacing tokens twice in a literal is replacing them once by the combined replacement. |
| `Literal.map_id_fun` | The same as `Literal.map_id`, said of the replacement as a whole. |
| `Record.map_id` | Replacing each token by itself changes no record. |
| `Record.map_map` | Replacing tokens twice in a record is replacing them once by the combined replacement. |
| `Literal.map_negate` | Replacing tokens and taking the opposite literal can be done in either order. |
| `map_belongs` | Replacing tokens in a record of form R1 gives the record of form R1 on the new tokens. |
| `map_occurs` | Replacing tokens in a record of form R2 gives the record of form R2 on the new tokens. |
| `map_notBelongs` | Replacing tokens in a denied belonging (form R3) gives the denied belonging on the new tokens. |
| `map_notOccurs` | Replacing tokens in a denied occurrence (form R3) gives the denied occurrence on the new tokens. |
| `map_everyOccurs` | Replacing tokens in `every K V O ... .` (form R4) gives the same form on the new tokens. |
| `map_everyBelongs` | Replacing tokens in `every K belongs to J .` (form R4) gives the same form on the new tokens. |
| `map_noOccurs` | Replacing tokens in `no K V O ... .` (form R4) gives the same form on the new tokens. |
| `map_noBelongs` | Replacing tokens in `no K belongs to J .` (form R4) gives the same form on the new tokens. |
| `map_same` | Replacing tokens in a sameness record (form R5) gives the sameness record on the new tokens. |
| `map_notSame` | Replacing tokens in a denied sameness (form R5) gives the denied sameness on the new tokens. |
| `map_atLeast` | Replacing tokens in "at least `n` `K`" (form R6) replaces `K` and keeps `n`. |
| `map_atMost` | Replacing tokens in "at most `n` `K`" (form R6) replaces `K` and keeps `n`. |
| `map_rule` | Replacing tokens in a rule (form R7) gives the rule on the replaced conditions and conclusions. |
| `map_never` | Replacing tokens in a rule with `never` (form R7) gives the same form on the replaced conditions. |
| `mapEquiv_apply` | The correspondence of records sends a record to the record with each token replaced. |


---

## `MeaningTheory/L1/Semantics.lean`

L1 structures, what holds, L1 as a frame.

### `Structure`

**Source.** Clause 1.1; rung one, section 6.1; the brief, section 5.2.

> a non-empty type of members; the member each token stands for; a belonging relation between members; and, for each token used as a relation word, which lists of members stand in it

**Why the Lean says the same.** The fields are those four parts in order. `standsFor` is any function, so two tokens may stand for one member (clause 6.2) and some members may have no token (clause 1.10).

### `Structure.value`

**Source.** Rung one, section 6.1.

**Why it is here.** The member a term stands for: for a token, what the structure gives it; for a variable, the member chosen for it.

### `Atom.HoldsIn`, `Literal.HoldsIn`

**Source.** Rung one, section 6.1, forms R1, R2, R3 and R5.

> R1: the member X stands for belongs to the member K stands for. R2: the tuple of members the participants stand for is in the set for V. R3: the corresponding R1 or R2 fails. R5: the two tokens stand for the same member, or do not.

**Why the Lean says the same.** A belonging atom holds when the first member belongs to the second; a relation atom when the list of members is among the lists for the word; a sameness atom when the two members are one. A denial holds when its atom fails.

### `Record.HoldsIn`

**Source.** The brief, section 5.2; rung one, section 6.1.

> It reads: for every choice of members for its variables, at least one of its literals holds.

**Why the Lean says the same.** A clause holds when, for every choice of members for the variables, some literal of the list holds. "At least `n`" asks for a finite set of `n` members that all belong to what `K` stands for; "at most `n`" says no such finite set has more than `n` members.

### `Record.holdsIn_clause`, `Record.holdsIn_clause_single`, `Record.holdsIn_clause_pair`

**Source.** The brief, section 5.2.

> It reads: for every choice of members for its variables, at least one of its literals holds.

**Why the Lean says the same.** The reading of a clause, and its special cases for a clause of one literal and of two.

### `F1_R1_belongs`

**Source.** Rung one, section 6.1.

> R1: the member X stands for belongs to the member K stands for.

**Why the Lean says the same.** The right-hand side is that sentence: `M.belongs (M.standsFor X) (M.standsFor K)`.

### `F1_R2_occurs`

**Source.** Rung one, section 6.1.

> R2: the tuple of members the participants stand for is in the set for V.

**Why the Lean says the same.** The right-hand side says the list of the members the participants stand for, in order, is among the lists for `V`.

### `F1_R3_notBelongs`, `F1_R3_notOccurs`

**Source.** Rung one, section 6.1.

> R3: the corresponding R1 or R2 fails.

**Why the Lean says the same.** The right-hand side of each is the denial of the right-hand side of R1 or of R2.

### `F1_R4_everyOccurs`, `F1_R4_everyBelongs`, `F1_R4_noOccurs`, `F1_R4_noBelongs`

**Source.** Rung one, section 6.1.

> R4 `every K V O ...`: for every member m that belongs to the member K stands for, the tuple (m, O, ...) is in the set for V. `no K ...`: for every such m it is not. Likewise for `belongs to J`.

**Why the Lean says the same.** Each right-hand side begins "for every member `m` that belongs to what `K` stands for" and then says what the form says of `m`. The clause with one variable has become a statement about every member.

### `F1_R5_same`, `F1_R5_notSame`

**Source.** Rung one, section 6.1.

> R5: the two tokens stand for the same member, or do not.

**Why the Lean says the same.** The right-hand sides are `M.standsFor X = M.standsFor Y` and its denial.

### `F1_R6_atLeast`, `F1_R6_atMost`

**Source.** Rung one, section 6.1.

> R6: at least, or at most, N distinct members belong to the member K stands for.

**Why the Lean says the same.** A finite set of `N` members is `N` distinct members. "At least" asks for one such set whose members all belong; "at most" says every finite set of members that belong has at most `N`.

### `atMost_iff_not_atLeast_succ`, `atLeast_of_atLeast_succ`

**Source.** Rung one, section 6.1, form R6.

**Why it is here.** Two checks that the number records behave as numbers should: "at most `n`" is the denial of "at least `n + 1`", and "at least `n + 1`" gives "at least `n`".

### `F1_R7_rule`, `F1_R7_never`

**Source.** Rung one, section 6.1.

> R7: for every choice of members for the variables, if all the conditions hold then at least one of the conclusions holds; with `never`, the conditions do not all hold.

**Why the Lean says the same.** The right-hand sides are those two sentences. The clause form, with the opposite of each condition, has been turned back into "if ... then ...".

### `frame`

**Source.** The brief, section 5.2.

> Items are records. ... Show that L1 is a frame.

**Why the Lean says the same.** The frame takes L1 structures as structures and L1 records both as records and as items, with "holds" as defined above. Which records count as items is left to the second stage, as the brief says.

### `defaultSpace`

**Source.** Clause 1.5; rung one, section 6.2.

> By default the structure space admits no law that the records do not state.

**Why the Lean says the same.** The default space is the set of all L1 structures. No structure is left out, so no law is admitted.

### `assumedSpace`, `assumedSpace_narrower`

**Source.** Clause 1.5; rung one, section 6.2.

> A **named assumption** is a named set of records ... The space under an assumption is the set of structures in which those records hold as well.

**Why the Lean says the same.** The space under an assumption is the set of structures that fit the assumption's records. The lemma says it is narrower than the default space, so it is an assumption in the sense of clause 1.5.

### `agrees_assumedSpace_iff`

**Source.** Clause 1.5; rung one, section 6.2.

> If structures of the default space fit the body but none of the space under a named assumption does, report **assumption refuted** for that assumption.

**Why the Lean says the same.** A body agrees under an assumption exactly when the body and the assumption's records together agree in the default space. So "refuted" is: the body agrees alone and not together with the assumption.

### Helper lemmas of this file

| Lean name | What it states |
|---|---|
| `Structure.value_tok` | A token stands for the member the structure gives it. |
| `Structure.value_var` | A variable stands for the member chosen for it. |
| `Structure.value_comp_tok` | On tokens, what a term stands for does not depend on the choice of members for the variables. |
| `Structure.map_value_map_tok` | A list of tokens stands for the list of the members they stand for. |
| `Atom.holdsIn_belongs` | A belonging atom holds when the member the first term stands for belongs to the member the second stands for. |
| `Atom.holdsIn_rel` | A relation atom holds when the list of members its terms stand for is in the set for the relation word. |
| `Atom.holdsIn_same` | A sameness atom holds when the two terms stand for the same member. |
| `Literal.holdsIn_atom` | A literal that is an atom holds when the atom holds. |
| `Literal.holdsIn_denial` | A denial holds when its atom fails. |
| `Literal.holdsIn_negate` | The opposite literal holds exactly when the literal fails. |
| `forall_choice_zero` | A statement about the member chosen for the first variable holds for every choice exactly when it holds for every member. |
| `frame_recHolds` | In the L1 frame, "the record holds in the structure" is the reading of `rung_one/SPEC.md`, section 6.1. |
| `frame_itemHolds` | In the L1 frame, "the item holds in the structure" is the same reading, since items are records. |
| `mem_defaultSpace` | Every L1 structure is in the default space (clause 1.5). |
| `mem_assumedSpace` | A structure is in the space under an assumption exactly when the assumption's records hold in it. |
| `derivable_default_iff` | An item is derivable in the default space when it holds in every structure that fits the body. |
| `excluded_default_iff` | An item is excluded in the default space when it fails in every structure that fits the body. |
| `independent_default_of` | To show that an item is independent in the default space, exhibit one structure that fits the body in which it holds and one in which it fails. |


---

## `MeaningTheory/L1/Recoding.lean`

Exchanging tokens.

### `Structure.recode`

**Source.** Clause 4.2; rung one, section 7.7.

> What records fix is unchanged by recoding.

**Why the Lean says the same.** A structure read through an exchange of tokens: the members and relations are the same, each new token stands for what the token it replaces stood for, and each new relation word has the lists of the word it replaces.

### `Record.holdsIn_map_recode`

**Source.** Clause 4.2.

> What records fix is unchanged by recoding.

**Why the Lean says the same.** A record holds in a structure exactly when the exchanged record holds in the exchanged structure. This is the condition a recoding of frames asks for, and F2 rests on it.

### `Structure.recodeEquiv`

**Source.** Clause 4.2.

**Why it is here.** Reading structures through a one-to-one exchange of tokens is a one-to-one correspondence of structures: reading back through the opposite exchange undoes it.

### `tokenRecoding`

**Source.** Clause 4.2; the brief, F2.

> A one-to-one exchange of tokens gives a recoding of the L1 frame onto itself ...

**Why the Lean says the same.** The three correspondences are: replace the tokens of a record, replace the tokens of an item, read a structure through the exchange. The two conditions are the lemma above.

### `F2_exchange_of_tokens_maps_default_space`

**Source.** Clause 4.2; the brief, F2.

> ... that maps the default space onto itself.

**Why the Lean says the same.** The counterparts of all structures are all structures. This is the hypothesis E1 needs.

### `F2_statuses_unchanged_by_recoding`

**Source.** Clause 4.2, first sentence.

> What records fix is unchanged by recoding.

**Why the Lean says the same.** `Record.map e '' B` is the recoded body and `i.map e` the recoded item. Each of the three statuses holds of the recoded item and body exactly when it holds of the original ones, in the default space.

### `F2_statuses_under_conflict_unchanged_by_recoding`

**Source.** Clauses 4.2 and 1.9.

> What records fix is unchanged by recoding.

**Why the Lean says the same.** The same for the statuses under conflict; it is E2 applied to the exchange of tokens.

### `recode_image_assumedSpace_eq`, `F2_statuses_under_assumption_unchanged_by_recoding`

**Source.** Clauses 4.2 and 1.5.

> What records fix is unchanged by recoding.

**Why the Lean says the same.** The exchange maps the space under an assumption onto the space under the recoded assumption. So statuses under an assumption are unchanged when the assumption is recoded together with the body and the item.

### Helper lemmas of this file

| Lean name | What it states |
|---|---|
| `Structure.value_recode` | A term stands for the same member before and after an exchange of tokens. |
| `Atom.holdsIn_map_recode` | An atom holds exactly when the exchanged atom holds in the exchanged structure. |
| `Literal.holdsIn_map_recode` | A literal holds exactly when the exchanged literal holds in the exchanged structure. |
| `Structure.recode_symm_recode` | Exchanging the tokens and exchanging them back gives the structure one started with. |
| `Structure.recode_recode_symm` | The same, in the other order. |
| `Structure.recodeEquiv_apply` | The correspondence of structures sends a structure to the structure read through the exchange. |
| `tokenRecoding_recMap` | The counterpart of a record is the record with each token replaced. |
| `tokenRecoding_itemMap` | The counterpart of an item is the item with each token replaced. |
| `tokenRecoding_strMap` | The counterpart of a structure is the structure read through the exchange. |


---

## `MeaningTheory/L1/Symmetry.lean`

Symmetries of a body, whom "I" names, counterparts.

### `IsTokenSymmetry`

**Source.** Clauses 4.2 and 5.2; rung one, W7.

> A symmetry of a body is a way of exchanging element tokens, relation words included, that maps the set of the body's records onto itself ...

**Why the Lean says the same.** A one-to-one exchange of tokens (`Equiv.Perm T`) such that the exchanged records are exactly the body's records. Reserved words are not tokens in Lean, so they are never exchanged. W7's condition on the number of participants is discussed in `REPORT.md`, section 6.6.

### `F3_token_symmetry_is_frame_symmetry`

**Source.** Clauses 4.2 and 5.2; the brief, F3.

> If a one-to-one exchange of tokens maps the records of a body onto themselves, it is a symmetry of that body in the default space.

**Why the Lean says the same.** The hypothesis is the symmetry in the sense of tokens. The conclusion is the symmetry in the sense of frames, for the default space: the body is mapped onto itself by hypothesis and the space by F2.

### `recode_image_assumedSpace`, `F3_token_symmetry_is_frame_symmetry_under_assumption`

**Source.** Rung one, W7; the brief, F3.

> Under a named assumption, the assumption's records must be mapped onto themselves as well.

**Why the Lean says the same.** If the exchange also maps the assumption's records onto themselves, it maps the space under the assumption onto itself, and so it is a symmetry of the body in that space.

### `F4_whom_I_names_same_status`

**Source.** Clause 5.2.

> "I" is a name like any other. The records settle whom it names when every structure that fits them agrees, and leave it open otherwise. They always leave it open among elements that a symmetry of the body exchanges.

**Why the Lean says the same.** The symmetry leaves `I` in place and carries `a` to `b`, so it carries the item "`I` is the same as `a`" to "`I` is the same as `b`". By E3 the two items have the same status: the records cannot treat the two elements differently.

### `F4_whom_I_names_not_derivable`

**Source.** Clause 5.2, third sentence.

> "I" is a name like any other. The records settle whom it names when every structure that fits them agrees, and leave it open otherwise. They always leave it open among elements that a symmetry of the body exchanges.

**Why the Lean says the same.** If the records settled that "I" names `a`, then by the first part they would settle that it names `b` as well, and `a` and `b` would be derivably the same. So unless they are, the records do not settle it for `a`: they leave it open between the two.

### `F4_whom_I_names_default`

**Source.** Clause 5.2.

> "I" is a name like any other. The records settle whom it names when every structure that fits them agrees, and leave it open otherwise. They always leave it open among elements that a symmetry of the body exchanges.

**Why the Lean says the same.** F4 for a symmetry in the sense of tokens, in the default space. It joins F3 and the two parts of F4.

### `Record.map_trans_image`

**Source.** Clause 4.2.

**Why it is here.** Exchanging tokens twice is exchanging them once by the combined exchange. It is the step F5 needs.

### `F5_counterpart_not_fixed`

**Source.** Clause 4.2, second sentence.

> Which element answers to which across two encodings is fixed only for elements that no symmetry of the body moves.

**Why the Lean says the same.** `e` is the recoding and `Record.map e '' B` the recoded body. The theorem gives two exchanges that both carry the body's records onto the recoded body's records and send `a` to different tokens: the recoding itself, and the symmetry followed by the recoding. So nothing in the two bodies says which is the counterpart of `a`.

### `counterpart_fixed_iff_no_symmetry_moves`

**Source.** Clause 4.2, second sentence; rung one, section 7.7.

> a token's counterpart is fixed when every one-to-one map of tokens that carries the first body's records onto the second's sends the token to the same place. It is fixed exactly for tokens that no symmetry moves

**Why the Lean says the same.** The left-hand side is rung one's definition of "fixed". The right-hand side says no symmetry of the body moves the token. The theorem is the clause's "fixed only for" together with its converse.

### Helper lemmas of this file

| Lean name | What it states |
|---|---|
| `IsTokenSymmetry.symm` | A symmetry in the sense of tokens, read backwards, is one too. |


---

## `MeaningTheory/L1/Counting.lean`

Members not told apart, number.

### `Atom.IsPlain`, `Literal.IsPlain`, `Record.IsPlain`

**Source.** The brief, section 7.7; ruling 6, consequences.

> Call a record **plain** if it is a clause with no sameness atom. Number records are not plain.

**Why the Lean says the same.** An atom is plain when it is a belonging or a relation; a literal when its atom is; a record when it is a clause all of whose literals are. These are the "sentences that do not speak of sameness" of ruling 6.

### `G1_core_lemma`

**Source.** Ruling 6, consequences; the brief, G1.

> Let a map from the members of one L1 structure onto the members of another carry what each token stands for to what it stands for, and let belonging and every relation hold of members exactly when they hold of their images. Then every plain record holds in the first structure exactly when it holds in the second.

**Why the Lean says the same.** The four hypotheses are the four conditions, in order: the map is onto; it carries what each token stands for; belonging holds of two members exactly when it holds of their images; a relation holds of a list exactly when it holds of the list of images. The conclusion is for any plain record.

### `Structure.collapse`, `Structure.withCopies`, `Structure.withCopy`

**Source.** Ruling 6, consequences; the brief, G2.

> An element can be replaced by any number of elements not told apart from it without changing any sentence that does not speak of sameness. Read the other way, elements not told apart can be merged into one without changing any such sentence.

**Why the Lean says the same.** The new structure has the old members and further ones. Belonging and the relations are read after sending each further member to the chosen member, so each further member stands in exactly the relations the chosen one stands in. `withCopy` adds one such member, `withCopies` any number.

### `G2_copies_change_nothing_plain`, `copies_change_nothing_plain`

**Source.** Ruling 6, consequences; the brief, G2.

> An element can be replaced by any number of elements not told apart from it without changing any sentence that does not speak of sameness. Read the other way, elements not told apart can be merged into one without changing any such sentence.

**Why the Lean says the same.** Every plain record holds in the structure with the further member exactly when it holds in the original. The second theorem says the same for any number of further members, which is the ruling's "any number of elements".

### `G3_plain_records_do_not_bound_number_from_above`

**Source.** Clause 6.3.

> How many elements there are is an item like any other. Where the records do not tell elements apart, they do not settle their number unless they state it.

**Why the Lean says the same.** The body is plain and, in some structure that fits it, something belongs to what `K` stands for. Then no item "at most `n` members belong to `K`" is derivable: that member can be given more copies than `n`, and by G2 the body still fits. The records "do not settle their number" from above.

### `Structure.NotToldApartBy`

**Source.** Ruling 6, consequences and the table of grades.

> Not told apart at all: Nothing in the records differs between them

**Why the Lean says the same.** An equivalence on the members is one that no relation tells apart when belonging and every relation hold of members exactly when they hold of equivalent members, place by place. It says in one structure what "nothing differs between them" says of the records.

### `Structure.merge`

**Source.** Ruling 6, consequences.

> An element can be replaced by any number of elements not told apart from it without changing any sentence that does not speak of sameness. Read the other way, elements not told apart can be merged into one without changing any such sentence.

**Why the Lean says the same.** The merged structure has one member for each class of the equivalence. Each token stands for the class of the member it stood for, and belonging and the relations are read off one member of each class. Since no relation tells the class's members apart, it does not matter which.

### `G4_merging`

**Source.** Ruling 6, consequences; the brief, G4.

> An element can be replaced by any number of elements not told apart from it without changing any sentence that does not speak of sameness. Read the other way, elements not told apart can be merged into one without changing any such sentence.

**Why the Lean says the same.** If no relation tells apart the members that the equivalence takes together, every plain record holds in the merged structure exactly when it holds in the original. This is the ruling's sentence read "the other way".

### `Structure.pairSetoid`, `Structure.NotToldApart`

**Source.** Ruling 6, the table of grades.

> Not told apart at all: Nothing in the records differs between them

**Why the Lean says the same.** For two members: the equivalence that takes just these two together is one that no relation tells apart. In plain words, putting either in place of the other, at any places, never changes whether belonging or a relation holds.

### `G5_plain_records_tell_tokens_apart_iff`

**Source.** Clauses 6.2 and 6.3; the brief, G5.

> Plain records do not tell two tokens apart unless a relation does.

**Why the Lean says the same.** For a body of plain records: "`a` is not the same as `b`" is derivable exactly when, in every structure that fits the body, some relation tells apart the members the two tokens stand for. Left to right is "unless a relation does"; right to left says a relation is enough.

### `G5_at_least_derivable_iff`

**Source.** Clause 6.3, second sentence.

> How many elements there are is an item like any other. Where the records do not tell elements apart, they do not settle their number unless they state it.

**Why the Lean says the same.** For a body of plain records: "at least `n` members belong to `K`" is derivable exactly when, in every structure that fits the body and for every equivalence that no relation tells apart, `n` members of `K` remain with no two of them equivalent. So the records settle a number from below exactly as far as relations tell the members apart, and no further.

### `G5_plain_records_do_not_settle_number_from_below`

**Source.** Clause 6.3, second sentence.

> How many elements there are is an item like any other. Where the records do not tell elements apart, they do not settle their number unless they state it.

**Why the Lean says the same.** The same read the other way, in the clause's own direction: where some structure that fits the body has an equivalence, which no relation tells apart, that leaves fewer than `n` members of `K`, "at least `n`" is not derivable.

### `Structure.withCopies_notToldApart`

**Source.** Ruling 6, consequences; the brief, G2.

> one further member that stands in exactly the relations the chosen member stands in

**Why the Lean says the same.** In the structure with copies, no relation tells a further member apart from the chosen one. This ties the construction of G2 to the notion used in G4 and G5.

### Helper lemmas of this file

| Lean name | What it states |
|---|---|
| `Structure.value_comp` | If the map carries what each token stands for to what it stands for, it carries what each term stands for to what it stands for. |
| `Atom.holdsIn_iff_of_map` | A plain atom holds in the first structure exactly when it holds in the second, at the images of the members chosen for the variables. |
| `Literal.holdsIn_iff_of_map` | The same for a plain literal. |
| `Structure.notToldApartBy_eq` | No relation tells apart members that are taken together only with themselves. |
| `Structure.notToldApart_self` | No relation tells a member apart from itself. |


---

## `MeaningTheory/Examples/Luna.lean`

Decided case H1.

### `luna`

**Source.** Ruling 1, "How it decides the cases discussed"; rung one, section 9.1.

> Rex is a dog. Rex barks. Fido is a dog. Fido barks. Toby is a dog. Toby barks. Luna is a dog.

**Why the Lean says the same.** The seven records, in the L1 forms rung one gives: four of form R1 and three of form R2.

### `oneMember`, `lunaSilent`

**Source.** Clauses 1.1, 1.10 and 6.2.

**Why it is here.** Two structures that fit the body. In the first there is one member and every token stands for it. In the second Luna is a second member that does not bark.

### `H1_luna_barks_independent`

**Source.** Ruling 1, table.

> Luna barks: Independent

**Why the Lean says the same.** The item is the record "Luna barks". It holds in the first structure and fails in the second, and both fit the body.

### `H1_every_dog_barks_independent`

**Source.** Ruling 1, table.

> Every dog barks: Independent (clause 1.10)

**Why the Lean says the same.** The item is `every dog barks .` of form R4. The same two structures show it.

### `H1_at_least_one_dog_derivable`

**Source.** Clause 6.3; rung one, section 9.4.

> `there are at least 1 dog`: derivable

**Why the Lean says the same.** In every structure that fits the body, what Rex stands for belongs to what dog stands for, so one member does.

### `H1_at_least_two_dogs_independent`

**Source.** Clause 6.3; rung one, section 9.4.

> `there are at least 2 dog`: independent in the default space

**Why the Lean says the same.** In the structure with one member only one member belongs; in the second structure two do. Different names need not stand for different members (clause 6.2).

### `no_rule_obtains_luna_barks`, `luna_barks_derivable_once_stated`

**Source.** Ruling 5, after its table.

> "Luna barks" is independent in the body of ruling 1, so no reader can obtain it with a guarantee, though a reader may guess. A new record that states it makes it derivable.

**Why the Lean says the same.** The first theorem is D1 applied to this body and item, the second is B3. Together they are the two sentences quoted.

### `luna_plain`, `luna_does_not_bound_the_dogs`, `luna_does_not_tell_rex_from_fido`

**Source.** Clauses 6.2 and 6.3; ruling 6, table.

> "Rex is a dog. Rex barks." How many dogs there are that the records never mention: Independent

**Why the Lean says the same.** Every record of the body is plain. So by G3 no "at most `n` dogs" is derivable, and by G5 "Rex is not the same as Fido" is not derivable: in the structure with one member no relation tells them apart.

### Helper lemmas of this file

| Lean name | What it states |
|---|---|
| `fits_luna_iff` | What it is for a structure to fit the body `luna`. |
| `oneMember_fits_luna` | The structure with one member fits the body `luna` (clause 1.2). |
| `lunaSilent_fits_luna` | The structure in which Luna does not bark fits the body `luna` (clause 1.2). |


---

## `MeaningTheory/Examples/TwoGods.lean`

Decided case H2.

### `twoGods`

**Source.** Rung one, section 9.4.

> `g1 belongs to god .`, `g2 belongs to god .`, `I belongs to god .`, `g1 on m1 .`, `not g1 on m2 .`, `g2 on m2 .`, `not g2 on m1 .`

**Why the Lean says the same.** The seven records as written there.

### `iAmFirstGod`, `iAmSecondGod`

**Source.** Clause 5.2.

> "I" is a name like any other. The records settle whom it names when every structure that fits them agrees, and leave it open otherwise. They always leave it open among elements that a symmetry of the body exchanges.

**Why the Lean says the same.** Two structures that fit the body, with two members each. They differ only in whether `I` stands for the first god or the second.

### `H2_gods_are_two`

**Source.** Ruling 6, table.

> Two gods, each on a mountain the other is not on: The records settle that they are two.

**Why the Lean says the same.** "`g1` is the same as `g2`" is excluded: `g1` is on `m1` and `g2` is not, so no structure that fits the body makes them one member.

### `H2_I_is_g1_independent`, `H2_I_is_g2_independent`

**Source.** Clause 5.2; ruling 6, table.

> They do not settle which of them "I" names (clause 5.2).

**Why the Lean says the same.** Each item is independent. The first is shown by the two structures. The second follows from the first by the symmetry, which is F4.

### `exchangeGods`, `H2_exchange_is_token_symmetry`, `H2_exchange_is_symmetry`

**Source.** Clause 5.2; the brief, H2.

> The exchange of `g1` with `g2` and `m1` with `m2` is a symmetry of the body.

**Why the Lean says the same.** The exchange is written as two swaps of tokens. The first theorem says it maps the seven records onto themselves; the second, by F3, that it is a symmetry in the sense of frames in the default space.

### `twoGodsAndAThird`, `iAmAThirdGod`, `symmetry_with_both_items_excluded`

**Source.** Clause 5.2, third sentence.

> "I" is a name like any other. The records settle whom it names when every structure that fits them agrees, and leave it open otherwise. They always leave it open among elements that a symmetry of the body exchanges.

**Why the Lean says the same.** A checked example. With two further records saying that "I" is neither god, the exchange is still a symmetry and the body agrees, yet both items are excluded. So a symmetry gives the two items one status, and that status need not be "independent".

### Helper lemmas of this file

| Lean name | What it states |
|---|---|
| `fits_twoGods_iff` | What it is for a structure to fit the body `two_gods`. |
| `iAmFirstGod_fits` | The structure in which "I" names the first god fits the body `two_gods`. |
| `iAmSecondGod_fits` | The structure in which "I" names the second god fits the body `two_gods`. |


---

## `MeaningTheory/Examples/AnaBen.lean`

Decided case H3.

### `anaBenStated`

**Source.** Ruling 5, table; rung one, section 9.4.

> Ana lives in house 1. Ben lives in house 2. I am Ana.

**Why the Lean says the same.** The three records as rung one writes them: two of form R2 and one of form R5.

### `H3_I_is_Ana_derivable`, `anaBenStated_agrees`, `H3_I_is_Ana_derivable_only`

**Source.** Ruling 5, table; clause 5.4.

> Derivable: Ana. The records state it, so every structure that fits them agrees.

**Why the Lean says the same.** The body holds the record "`I` is the same as `Ana`", which states the item, so A3 gives that it is derivable. The body agrees, so the item is derivable and nothing else.


---

## `MeaningTheory/Examples/Genoveva.lean`

Decided case H4.

### `p1IsPlanet`, `p2IsPlanet`, `seenIn1697`, `seenIn1781`, `anchor`, `genoveva`

**Source.** Ruling 1, "How clause 1.9 decides the case of Genoveva"; rung one, section 9.1.

> Three records: the novel has the planet first seen in 1697; the astronomers have it first seen in 1781; an anchor takes the two planets to be one.

**Why the Lean says the same.** The five lines of rung one's body: that `P1` and `P2` are planets, the two sightings, and the anchor "`P1` is the same as `P2`".

### `oneYearOnly`, `yearsAreTwo`, `genovevaFull`

**Source.** Rung one, section 9.1.

> `if ?p firstseen ?y and ?p firstseen ?z then ?y is the same as ?z .` `y1697 is not the same as y1781 .`

**Why the Lean says the same.** The two further records, of forms R7 and R5, and the body of seven records that has them.

### `H4_genoveva_agrees`

**Source.** Clause 1.9; rung one, section 9.1.

> as written, this body is not in conflict in the default space, because no record states that a first sighting is unique or that the two years are two

**Why the Lean says the same.** The body of five records agrees: the structure with one member fits it.

### `genoveva_conflict`, `H4_genovevaFull_does_not_agree`

**Source.** Clause 1.9.

> Records conflict when no structure of the default space fits them all.

**Why the Lean says the same.** With the anchor the one planet is first seen in both years; the rule makes the two years one; the last record says they are two. So no structure fits the seven records.

### `withoutSeenIn1697`, `withoutSeenIn1781`, `withoutAnchor`, `withoutOneYearOnly`, `withoutYearsAreTwo`, `seenOnlyIn1781`, `seenOnlyIn1697`, `twoPlanets`, `seenInBothYears`

**Source.** Clauses 1.9 and 9.5.

> Inside a body, worlds are set apart by disagreement alone: they are its largest agreeing sets of records.

**Why the Lean says the same.** Five sets of six records, each leaving out one of the five records that take part in the conflict, and for each a small structure that fits it (the fifth is fitted by the structure with one member).

### `largestAgreeing_of_leaves_out`, `H4_largest_agreeing_sets`

**Source.** Clauses 1.9 and 9.5; the brief, H4.

> list its largest agreeing sets

**Why the Lean says the same.** A set of records is a largest agreeing set of the full body exactly when it is one of the five. So the list is complete.

### `H4_at_least_one_planet_derivable`

**Source.** Ruling 1, table of Genoveva.

> There is such a planet: Derivable. Every largest agreeing set has it.

**Why the Lean says the same.** Every one of the five sets holds the record that `P1` is a planet, so "at least 1 member belongs to planet" is derivable from each, and hence derivable under conflict.

### `H4_seen_in_1697_independent`, `H4_seen_in_1781_independent`

**Source.** Ruling 1, table of Genoveva.

> First seen in 1697: Independent. Some agreeing sets have it, some do not. First seen in 1781: Independent. The same.

**Why the Lean says the same.** Each sighting is independent under conflict: the set that leaves it out does not make it derivable, and a set that holds it does not exclude it.

### `H4_planets_are_one_independent`

**Source.** Ruling 1, table of Genoveva; clause 6.2.

> The two planets are one: Independent. Setting the anchor aside also restores agreement.

**Why the Lean says the same.** The item is the anchor itself. The set without the anchor does not make it derivable, and the sets that hold it do not exclude it.

### `seen_in_1697_excluded_where_left_out`, `planets_are_two_where_anchor_left_out`

**Source.** "Consequences awaiting proof", statement 3.

> When a new record conflicts with the others, a settled item can be reopened but never reversed. What was derivable can become independent, never excluded, and what was excluded can become independent, never derivable. It is reopened exactly when some largest agreeing set of the records no longer settles it.

**Why the Lean says the same.** Two checked remarks. The world that leaves out the novel's sighting excludes it, and the world that leaves out the anchor excludes that the planets are one. So each world settles these items; they are open because the worlds disagree.

### `genovevaFull_commonRecords`

**Source.** Ruling 1, after the table of Genoveva.

> Whatever the conflict does not touch keeps its ordinary status.

**Why the Lean says the same.** The records that belong to all five sets are the two that say `P1` and `P2` are planets. These are what the conflict does not touch.

### Helper lemmas of this file

| Lean name | What it states |
|---|---|
| `p1IsPlanet_holdsIn` | The record "`P1` belongs to planet" read in a structure (form R1). |
| `p2IsPlanet_holdsIn` | The record "`P2` belongs to planet" read in a structure (form R1). |
| `seenIn1697_holdsIn` | The novel's record read in a structure (form R2). |
| `seenIn1781_holdsIn` | The astronomers' record read in a structure (form R2). |
| `anchor_holdsIn` | The anchor read in a structure (form R5): the two tokens stand for the same member. |
| `yearsAreTwo_holdsIn` | The record that the two years are two, read in a structure (form R5). |
| `oneYearOnly_holdsIn` | The record that a first sighting has one year only, read in a structure (form R7): no member is first seen in two different years. |
| `seenOnlyIn1781_fits` | The structure `seenOnlyIn1781` fits the full body without the novel's sighting. |
| `seenOnlyIn1697_fits` | The structure `seenOnlyIn1697` fits the full body without the astronomers' sighting. |
| `twoPlanets_fits` | The structure `twoPlanets` fits the full body without the anchor. |
| `seenInBothYears_fits` | The structure `seenInBothYears` fits the full body without the record that a first sighting has one year only. |
| `oneMember_fits_withoutYearsAreTwo` | The structure with one member fits the full body without the record that the two years are two. |
| `withoutSeenIn1697_largest` | The full body without the novel's sighting is a largest agreeing set (clause 1.9). |
| `withoutSeenIn1781_largest` | The full body without the astronomers' sighting is a largest agreeing set (clause 1.9). |
| `withoutAnchor_largest` | The full body without the anchor is a largest agreeing set (clause 1.9). |
| `withoutOneYearOnly_largest` | The full body without the record that a first sighting has one year only is a largest agreeing set (clause 1.9). |
| `withoutYearsAreTwo_largest` | The full body without the record that the two years are two is a largest agreeing set (clause 1.9). |


---

## `MeaningTheory/Examples/Assumption.lean`

B4 once more, in L1.

### `rexAndLuna`, `everyDogBarks`, `lunaDoesNotBark`

**Source.** Ruling 1, "How the ruling was reached".

> an early illustration declared that all dogs bark or none do, and so concluded that one barking dog settles that Luna barks. The fault was a space the records did not supply.

**Why the Lean says the same.** A body in which Rex is a dog and barks and Luna is a dog; the named assumption `every dog barks .`; and the record `not Luna barks .`

### `luna_barks_independent_without_assumption`, `luna_barks_derivable_under_assumption`

**Source.** Clause 1.5.

> A narrower space is an assumption and must be named as one.

**Why the Lean says the same.** In the default space "Luna barks" is independent of this body. Under the named assumption it is derivable. The status comes from the assumption and not from the records.

### `rexAndLuna_agrees_under_assumption`, `enlarged_body_agrees_in_default_space`, `enlarged_body_does_not_agree_under_assumption`, `B4_in_L1`

**Source.** Clause 1.5; "Consequences awaiting proof", statement 4.

> A status held under a named assumption lasts only while the records fit the assumption.

**Why the Lean says the same.** The body agrees under the assumption. After the record "not Luna barks" is added it still agrees in the default space and no longer agrees under the assumption. `B4_in_L1` puts the five parts of B4 together for this case.


---

## `MeaningTheory/Examples/Number.lean`

A rule with sameness bounds a number.

### `oneDogOnly`, `oneDogOnly_holdsIn`, `oneDogOnly_not_plain`, `a_rule_with_sameness_bounds_number`

**Source.** Clause 6.3.

> How many elements there are is an item like any other. Where the records do not tell elements apart, they do not settle their number unless they state it.

**Why the Lean says the same.** A checked example of "unless they state it". The one rule "any two members that belong to dog are the same" is a clause and not a number record, and from it "at most 1 member belongs to dog" is derivable. The rule is not plain, which is why G3 does not apply to it.


---

## `MeaningTheory/Examples/RelationWords.lean`

Two relation words that stand for the same member.

### `bitAndChomped`, `onlyBit`, `same_relation_words_need_not_share_occurrences`

**Source.** Clauses 6.2 and 7.1; the brief, section 5.2.

> for each token used as a relation word, which lists of members stand in it

**Why the Lean says the same.** A checked example of what those words of the brief bring with them. The lists go with the token. So from "`bit` is the same as `chomped`" and "Rex bit Bill", the item "Rex chomped Bill" is independent. Whether that is intended is question 7 for the owner.
