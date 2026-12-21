# Lean, first stage: questions for the owner

Written 21 December 2026 by the assistant. The rulings are the owner's. Nothing here is a ruling, and no clause has been reworded.

No required statement failed. Every statement of section 7 of `SPEC.md` is proved, so no question stands at the head of this list under section 11 of the brief. None of the questions below blocks the work. Each says which reading the Lean took meanwhile.

Names in `code` are Lean theorems; `REPORT.md`, section 3, gives their statements.

---

## 1. Clause 1.5, second sentence: "The records can refute it and can never confirm it"

Section 7.9 of the brief asks for the most faithful exact statement that can be found, and for what stands in its way, without a proof. The question for the owner is at the end.

### The exact statement found

Let the assumption be a set of records A, and let B be a body.

**Refute.** B *refutes* A when B agrees in the default space and does not agree in the space under A. This is what rung one, section 6.2, calls "assumption refuted".

- R1. Once refuted, always refuted. If B refutes A, so does every larger body that still agrees in the default space.
- R2. Whatever narrows the space can be refuted. If some structure lies outside the space under A, then some body refutes A, provided the tokens allow the members that show it to be named.

**Never confirm.** Call a record an *instance record* when it is a clause with no variable: the forms R1, R2, R3 and R5, and a rule of form R7 in which no variable occurs. Call one structure an *enlargement* of another when it has the same members and further ones that no token stands for, with everything among the old members as before.

- N1. An instance record holds in a structure exactly when it holds in each of its enlargements.
- N2. Hence a record is derivable from a body of instance records only if it holds in every enlargement of every structure that fits the body.
- N3. Hence, from a body of instance records that agrees, no record `every K V O ... .` and no record `no K V O ... .` is derivable. However many dogs are recorded as barking, "every dog barks" is not derivable.

In one sentence: records can show that an assumption fails, and that showing is final; records of single cases cannot show that a law about every member holds, because a structure may always contain members the records never mention (clause 1.10).

### What stands in its way

1. **Read word for word, "can never confirm" does not hold.** A body that states the assumption's records makes them derivable (A3). Clause 1.7 says so itself: rules stated outright are the case in which no further assumption is needed. So the sentence must be about some bodies and not others, and the clause does not say which. The statement above takes it to be about instance records. That is a choice the clause does not make.
2. **Some records with variables are confirmed by instance records.** From "K is the same as J", the record "every K belongs to J" is derivable. From "Rex barks", the rule "if `?x` belongs to dog then Rex barks" is derivable. So N3 cannot be widened to every record that has a variable. Which assumptions count as laws has to be said by form, as N3 does, or by the condition of N2.
3. **Number records confirm some laws.** From "there are at most 0 dog", "every dog barks" is derivable. So number records cannot be counted among the records of single cases.
4. **R2 needs its proviso.** With very few tokens and no number records, a body may be unable to name the member that shows the assumption to fail.
5. **None of it is proved**, as the brief instructs. R1 follows at once from a lemma that is proved (`Agrees.mono_body`). N1 is of the same kind as G2 and looks provable by the same method. The examples in points 2 and 3 are arguments in words.

What is proved already is one example of each half. Under the named assumption that every dog barks, "Luna barks" is derivable, while without the assumption it is independent: the assumption is not confirmed by the dog that barks (`luna_barks_derivable_under_assumption`, `luna_barks_independent_without_assumption`). After the record "not Luna barks", the body agrees in the default space and not under the assumption: the assumption is refuted (`B4_in_L1`).

### The question

Which reading of "can never confirm" is meant?

- **(a) The reading above.** "The records" are instance records, and what cannot be confirmed is a law about every member, as in N2 and N3. Then the second stage can prove R1, R2 and N1 to N3. The owner would need to say that instance records are what is meant, and whether laws are picked out by form or by N2.
- **(b) A weaker reading.** A status reached under an assumption is not thereby a status in the default space. The Luna example above already shows it, and nothing further would be proved.
- **(c) No exact statement.** The sentence stays as a gloss on the rest of clause 1.5. Nothing is added to the proofs.

---

## 2. Conflict under a named assumption: one space or two?

Clause 1.9 finds conflict in the default space. When a named assumption is in force as well, are the statuses inside each largest agreeing set computed in the default space or in the assumed one? The brief's abstract layer uses one space for both. Rung one, section 6.4, uses two.

- **(a) One space.** Once a body is in conflict, the assumption plays no part. C1 to C5 as proved cover this, with the default space as the space. *This is what the Lean took.*
- **(b) Two spaces, as rung one says.** C1, C2 and C5 stand as they are. C3 and C4 each need one more hypothesis: that a largest agreeing set agrees under the assumption (for C4, the one that contains the smaller body). Where no largest agreeing set agrees under the assumption, every item comes out both derivable and excluded. The second stage would add this form and prove C3 and C4 for it.
- **(c) Two spaces, leaving out the largest agreeing sets that do not agree under the assumption.** Then C3 holds whenever one set is left. A body where none is left would be reported as "assumption refuted" and given no status.

What is said here of (b) and (c) is argued in words and not checked by the machine.

---

## 3. Clause 5.2: does "leave it open" mean "independent"?

Clause 5.2 says the records "always leave it open among elements that a symmetry of the body exchanges". F4 proves that the two items have the same status and that neither is derivable, unless the two elements are derivably the same. It does not prove that they are independent, and they need not be: both can be excluded (`symmetry_with_both_items_excluded`, where the records say that "I" is neither of the two gods).

- **(a) "Open" means: not settled in favour of either.** Then the clause stands as it is and F4 is its proof. *This is what the Lean took.*
- **(b) "Open" means: independent.** Then the clause needs a proviso, such as "unless the records exclude both". F4 would gain a short further part: where the item is not excluded, it is independent. That follows at once from A1.

---

## 4. Are G4 and G5 the statements that ruling 6 means?

Section 7 of the brief asks for these two statements to be found. They rest on one notion that is not in the rulings: *no relation tells two members apart* when putting either in place of the other, at any places, never changes whether belonging or a relation holds.

- G4, as proved: merge any members that no relation tells apart; every plain record holds exactly as before (`G4_merging`).
- G5 for two tokens, as proved: for a body of plain records, "`a` is not the same as `b`" is derivable exactly when, in every structure that fits the body, some relation tells apart the members that `a` and `b` stand for (`G5_plain_records_tell_tokens_apart_iff`).
- G5 for "at least", as proved: for a body of plain records, "at least N members belong to K" is derivable exactly when, in every structure that fits the body, and under every merging of members that no relation tells apart, N members of K remain apart (`G5_at_least_derivable_iff`).

The options:

- **(a) These are the statements meant.** Nothing changes.
- **(b) The statements should speak of descriptions, as the three grades under ruling 6 do.** Then "description" has to be defined in Lean and tied to the notion above. That is a larger piece of work, for the second stage. The theorems proved here would stay as steps towards it.
- **(c) The statements should speak of symmetries of the body.** A symmetry exchanges tokens, while the notion above compares members inside one structure. The two would have to be tied together; the remark under ruling 6 says this holds in a finite body. Also work for the second stage.

---

## 5. "Reopened exactly when some largest agreeing set of the records no longer settles it"

This is the last sentence of statement 3 under "Consequences awaiting proof". Read word for word it is not exact: an item can be reopened although every largest agreeing set settles it, when they settle it in opposite ways (`reopened_though_every_largest_agreeing_set_settles`; in the case of Genoveva, `seen_in_1697_excluded_where_left_out`). What is proved is: an item that was derivable is reopened exactly when some largest agreeing set does not make it derivable, and likewise for excluded (`reopened_iff_of_derivable`, `reopened_iff_of_excluded`).

- **(a) Read "no longer settles it" as "no longer settles it as before".** The sentence stands and the two theorems are its proof. *This is what the Lean took.*
- **(b) Reword the sentence in the sheet.** That is for the owner; the theorems are the same either way.

---

## 6. "Whatever the conflict does not touch keeps its ordinary status": for which items?

The sentence follows the table of Genoveva under ruling 1. C5 proves it for items that are derivable from the records the conflict does not touch, and its companion for excluded ones. For independent items it does not hold: an item can be independent of the untouched records and still be derivable under conflict, when each largest agreeing set makes it derivable by a different record (`independent_of_untouched_records_yet_derivable_under_conflict`).

- **(a) The sentence is about settled items.** Then C5 and its companion are its proof. *This is what the Lean took.*
- **(b) The sentence is about all three statuses.** Then it needs a different exact statement, and the checked example shows that "independent of the untouched records" cannot be the hypothesis.

---

## 7. Does a relation go with its word, or with the element the word stands for?

Both briefs give a structure, for each relation word, the lists of members that stand in it. So the lists go with the token. Clause 7.1 says kinds of occurrence are elements like any other, and by clause 6.2 two elements may be the same.

- **(a) With the word.** *This is what the Lean took, following both briefs.* Then from "`bit` is the same as `chomped`" and "Rex bit Bill" it does not follow that Rex chomped Bill: the item is independent (`same_relation_words_need_not_share_occurrences`).
- **(b) With the element.** Then two relation words that stand for the same element have the same occurrences, and "Rex chomped Bill" is derivable. In Lean this changes the definition of an L1 structure and of when a relation atom holds. The abstract layer is untouched. F1 to F5, G1 to G5 and the decided cases would be proved again; no obstacle is expected, except that merging (G4) would also have to respect the members that relation words stand for. Rung one's structures (its section 6.1) would change in the same way.
