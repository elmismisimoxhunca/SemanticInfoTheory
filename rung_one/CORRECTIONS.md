# Rung one, corrections: complete instructions for doing them unattended

Written 25 December 2026 by the assistant at the owner's request, and corrected the same day after a pass for errors and the adoption of ruling 12. This document is the complete brief for correcting the program of rung one. Follow it exactly. Where it says MUST, there is no discretion. Where something here is impossible or ambiguous, do what section 11 says. Never improvise a ruling.

You are an AI agent working alone in this repository. You have no memory of the conversations in which the theory was decided. Everything you need is in this file and in the files it tells you to read.

---

## 1. What this is

The program of rung one was written to `rung_one/SPEC.md` and lives on the branch `rung-one`. Since it ran, the owner has adopted rulings 10 and 11, and seven corollaries have been entered in `meaning_theory/RULINGS.md`. Three of the definitions in `SPEC.md` were also found to be wrong. They were the assistant's, not the owner's.

This brief corrects the program, runs it again, and reports exactly what changed. There are six changes.

| Change | What | Source |
|---|---|---|
| 1 | A relation goes with the element its word stands for, not with the word | Corollary 2 |
| 2 | Time and place, and records about an element they do not name | Ruling 11; corollary 1 |
| 3 | A place in a may-item names one element, or a member of a kind | Ruling 11 (the case of Fido); clauses 1.6 and 1.11 |
| 4 | A possibility with no witness is independent | Corollary 4 |
| 5 | Load: every part counted for each place it fills unless forced; relation words, numbers, rules and tense | Corollary 5, as rewritten |
| 6 | Pointing at records | Ruling 10 |

Ruling 12 (the mesh) bears on L1 only in one way. L1 has no words that move the knot, so a body of L1 stands at one knot: `I`, `here` and `now` stand for its speaker, place and time, as element tokens do now. Nothing else of ruling 12 is in scope.

Everything `SPEC.md` says and this file does not change still holds.

## 2. Read these first, in this order

1. `THEORY.md`, whole.
2. `meaning_theory/RULINGS.md`, whole. Read with particular care rulings 10 and 11 and the section "Corollaries".
3. `meaning_theory/GLOSSARY.md`.
4. `rung_one/SPEC.md`, whole. It still governs everything this file does not change.
5. On the branch: `rung_one/REPORT.md`, `rung_one/DISCREPANCIES.md`, `rung_one/QUESTIONS_FOR_OWNER.md` and `rung_one/LEAN_NOTES.md`.

## 3. Hard rules

All the hard rules of section 3 of `SPEC.md` hold, with these changes to the rule on git.

1. **The branch.** Create a branch named `rung-one-corrections` from `origin/rung-one`. Then merge `origin/main` into it. That brings this file and the rulings as they now stand. The merge MUST complete without conflicts; if it does not, stop and report.
2. **Write only inside `rung_one/`.** Do not change `SPEC.md` or this file.
3. **Never push to `main`**, never force-push, never rewrite history, never open a pull request. Push the branch `rung-one-corrections`. The owner merges.
4. **The expected answers in section 8 are fixed in advance.** They are the assistant's reading of the rulings and corollaries. Never change one to make a test pass. A difference is a finding: look first for an error in the program, and if there is none, write it up as `SPEC.md` section 13 says.
5. **Load follows corollary 5 as rewritten on 25 December 2026.** The values in section 8.6 are what its count gives. A difference is a finding, to be reported.

## 4. The corrected structure

Changes 1 and 2 alter what a structure is. Make both at once, so that nothing is built twice.

### 4.1 What a structure is

A structure consists of:

- a non-empty set of members;
- for every element token, the member it stands for. **Relation words are element tokens and always stand for a member** (clause 7.1). Two tokens may stand for the same member;
- a belonging relation between members;
- for every member `v` and every number `n`, a set of **occurrences of `v` with `n` participants**. An occurrence has its participants `a1` to `an`, in order, and **may** have a time `t` and a place `p`, each a member. An occurrence with neither, with one, or with both is allowed. Giving every occurrence a time or a place would be a law that no record states (clause 11.2).

There may be members no token stands for (clause 1.10). The time and the place of an occurrence, where it has them, are members like any other. No law makes them moments or places, or makes them differ from the participants.

### 4.2 Relation words

`#relations bit/2` still declares the number of participants of a relation word. Time and place are not counted in it.

**The occurrences belong to the member, not to the word.** If `bit` and `chomped` stand for the same member, they have the same occurrences. That is corollary 2.

### 4.3 What holds in a structure

As in `SPEC.md` section 6.1, with these changes. Write `[V]` for the member the token `V` stands for.

- **R2, with no time or place**: `S V O … .` holds when some occurrence of `[V]` has the participants `[S], [O], …`, with or without a time and a place.
- **R2 with a time, a place or both**: `S V O … at T in P .` holds when some occurrence of `[V]` has those participants, the time `[T]` and the place `[P]`. Either part may be written without the other.
- **R3**: `not S V O … .` holds when no such occurrence exists. With no time written, that covers every time. With `at T`, it covers only `[T]`.
- **R4**: `every K V O … .` holds when, for every member `m` that belongs to `[K]`, the R2 record with `m` in the first place holds; likewise `no K …` with R3. `at` and `in` may be written as in R2.
- **R7**: the patterns of a rule may carry `at` and `in`, with tokens or variables.
- **R8, new**: `some ?x ?y … : A and A … .` holds when there is a choice of members for its variables under which every `A` holds. Each `A` is a pattern of form R1, R2, R3 or R5, and may carry `at` and `in`.

Two consequences follow, and the tests check both:

- **Clause 11.3 holds by construction.** If `Rex bit Bill at tuesday .` holds, so does `Rex bit Bill .`.
- **A denial with no time excludes every time.** So the two gods stay two (ruling 11, its decided table), and `not Fido bit Tom .` excludes every occurrence of Fido biting Tom.

### 4.4 Records about an element they do not name

An R8 record is one record, however many patterns it has. Corollary 1 says that pieces sharing an element the text does not name are not cut apart. When conflict is computed (clause 1.9), an R8 record is kept or left out whole.

**Its patterns MUST be connected through its variables.** Corollary 1 joins only the pieces that share the unnamed element. A record whose patterns fall into groups that share no variable is refused by the reader, with a message to write it as several records, one for each group.

**Tense is written with R8.** "Rex bit Bill", in the past tense, is:

```
some ?t : ?t before now and Rex bit Bill at ?t .
```

`before` is an ordinary relation word, declared `before/2`. `now` is an ordinary element token, like `I`.

### 4.5 Reserved words

Add `some`, `:`, `in` and `a` to the reserved words of `SPEC.md` section 5.1. `at` is reserved already. `a` is used only in may-items (change 3).

**Check first.** Before reserving them, search every body in `rung_one/bodies/` and every adapter in `rung_one/worlds/` for these four tokens used as element tokens. The E1 templates contain "a", "in" and "at". If an adapter reads a book through the parser of L1, rename those tokens inside the adapter's own reading, say so in the report, and check that Part B gives the same bodies as before up to that renaming.

### 4.6 Items

An item of form R2 or R3 may carry `at` and `in`. An R8 record is accepted as an item. That is a working convention, **W11**: list it in the report with the results that depend on it. A rule of form R7 is still not an item.

## 5. The engines

### 5.1 Engine S

- One sort of members.
- For each number `n` that a body uses, four functions from members to yes or no: occurrences with a time and a place, `occ_tp_n(v, a1, …, an, t, p)`; with a time only, `occ_t_n(v, a1, …, an, t)`; with a place only, `occ_p_n(v, a1, …, an, p)`; and with neither, `occ_n(v, a1, …, an)`.
- Relation words are constants of the sort like any other token.
- An R2 record with no time and no place holds when any of the four has the participants. With a time `T`, when `occ_tp_n` has them with some place, or `occ_t_n` has them, at `[T]`. With a place, likewise. With both, when `occ_tp_n` has them at `[T]` and `[P]`.
- An R8 record is an existential formula.

### 5.2 Engine E

Relation words now need a member always, so they are grouped with the other tokens.

**When nothing mentions a time, a place or an R8 record** (the body, the assumptions and the item), use one occurrence per tuple of participants: enumerate the yes-or-no choices for `(v, a1, …, an)` and leave time and place out. This gives the same statuses, because a record without a time sees only whether some occurrence exists. Record that claim in `LEAN_NOTES.md`.

**Otherwise**, include time and place among the choices, over the same members.

The bound of two million structures stays. Count the Part A tests that lose the check by engine E because of the larger groupings, and report the number.

### 5.3 The faster path

Key what holds by the class of the relation word, `find(V)`, instead of by the word. R8 records and records with a time or place are outside the faster path's class.

## 6. The possibility layer (changes 3 and 4)

### 6.1 Two kinds of place

A place of a may-item is now one of three things:

| Place | Written | Means |
|---|---|---|
| Plain | `Fido` | that element itself |
| Kind | `a dog` | some member of the kind |
| Left out | `*` | anything |

So:

- `may a dog bit a man .` reads "a dog can bite a man";
- `may Fido bit Tom .` reads "Fido could bite Tom";
- `may dog bit man .` reads "the element `dog` could bite the element `man`".

Convention W4 is replaced by the plain place.

### 6.2 Witnesses

A may-item is **witnessed** when, for some choice of what each place allows, it is derivable in the space that **some members so allowed stand in `V`**, with or without a time and place. What a place allows:

- **a plain place `p`**: the member `[p]` itself, or any member of a kind that `p` derivably belongs to. The second is clauses 1.6 and 1.11: a possibility for a kind passes to each of its members;
- **a kind place `a K`**: any member of `K`, or any member of a kind that some element derivably belonging to `K` also derivably belongs to (W8);
- **`*`**: any member.

This covers witnesses the records name (`Rex bit Bill .`) and witnesses they do not (`some ?x : ?x belongs to dog and ?x bit Bill .`). By clause 11.3, `Rex bit Bill at tuesday .` and the past-tense R8 record each witness `may a dog bit a man` as well.

*Corrected 25 December 2026.* The first version of this section admitted only named witnesses, so "A dog bit Bill" witnessed nothing.

### 6.3 Exclusion

A may-item is excluded when "some elements, taken as the places say, stand in `V`, with or without a time and place," is excluded in the space. Taken as the places say means:

- for a plain place `p`: `[p]` itself, and nothing else;
- for `a K`: some member that belongs to `[K]`;
- for `*`: any member.

This corrects discrepancy D1 of the previous report. Under the old reading, "Fido" could stand for something belonging to Fido, so "Fido did not bite Tom" excluded nothing.

### 6.4 Statuses (corollary 4)

A may-item is:

- **excluded** if it is excluded;
- otherwise **derivable** if it is witnessed;
- otherwise **independent**.

`not_content` is no longer a status. Where an item is independent for want of a witness, the result file records `witness: none` beside it. Under conflict, a may-item has a status if it has that status in every largest agreeing set, and is independent otherwise.

### 6.5 What a span says

As `SPEC.md` section 7.4 says, with may-items built from plain places, kind places and `*`. Only derivable items are listed.

## 7. Load and pointing (changes 5 and 6)

### 7.1 Load as written, corrected (corollary 5, as rewritten)

For a span made of records, count these parts. Each counts only where the body shows it could have been otherwise, by W5's test: the body has another part of the same sort (another element token; another relation word or built-in relation with the same number of participants; another numeral; another mark; another tense, or a record with none).

1. **Each occurrence of an element token** in a participant or kind place: 1. A name repeated in a span counts each time it occurs.
2. **Each occurrence of a relation word or of a built-in relation** (`belongs to`, `is the same as`): 1.
3. **Variables**: 0. They point back.
4. **Each numeral**: 1.
5. **The mark of each record**: 1. The marks are `plain`, `not`, `every`, `no`, `at least`, `at most`, `if` and `some`.
6. **`I`, `here` and `now`**: once each in a span, however often they occur. They reach the one knot of an L1 body (ruling 12), as "my" and "I" do in the decided count of ruling 3.
7. **Tense.** A record of the form `some ?t : ?t before now and P at ?t .` (or `after`) is `P` in the past (or the future). Its tense counts 1, in place of the mark `some`, the relation `before` and the token `now`. The parts of `P` count as usual, with `P`'s own mark.

Remove `load_if_relation_words_also_count_as_elements`. Question 5 of the previous report is answered by corollary 5.

### 7.2 Load in its world

As `SPEC.md` section 7.5 says: the smallest load as written among spans that say the same, searched within a stated bound and reported as an upper bound. Report it beside every load as written. A span said twice MUST have the same load in its world as the span said once.

### 7.3 The body of the proposed cases

Write this body as `rung_one/bodies/load_cases.txt`:

```
#relations bit/2 sees/2 barks/1 bites/1 before/2
Rex belongs to dog .
Fido belongs to dog .
Toby belongs to dog .
Bill belongs to man .
Tom belongs to man .
Rex bit Bill .
not Fido bit Tom .
Toby sees Tom .
Rex barks .
Fido bites .
every dog barks .
there are at most 5 man .
if ?x bit ?y then ?y belongs to man .
some ?t : ?t before now and Toby sees Bill at ?t .
```

In this body every part of the spans below could have been otherwise. It has untimed records, so the tense of a past-tense span could have been otherwise too.

### 7.4 Pointing (ruling 10)

`pointed(body, records, space)`:

- **The worlds selected** are the largest agreeing sets of the body that contain every record pointed at.
- **If there are none**, report `no world selected`, with no status.
- **Otherwise**, an item is derivable if it is derivable in every world selected, excluded if it is excluded in every one, and independent otherwise. May-items follow section 6.4.

## 8. The tests: what is expected

Each row below becomes a test. **Changed** marks a row of `SPEC.md` section 9 whose expected answer changes; **new** marks a new row. Every other row of section 9 keeps its expected answer.

### 8.1 Rows of `SPEC.md` section 9 that change

| Body and item | Expect | Why |
|---|---|---|
| `luna`: `may a dog barks` (in place of `may dog barks`) | derivable | Kind place (6.1) |
| `luna`: `may Luna flies` | independent, `witness: none` | Corollary 4 |
| `luna`: `may Luna barks`, `may Zed barks`, `may Tom barks` | derivable, as before | Plain place, through the kind (6.2) |
| `rex_chillan`, span `dog bit man`: must contain `may a dog bit *`, `may * bit *`, `may a dog bit a man`, `may a man called a propername` | as stated | Kind places |
| `flying`, span `dog`: `may a dog flies` among what it says | as stated | W8 on a kind place |
| `bite`: `may a dog bit a man`, `may a dog bit *`, `may * bit a man` | derivable | Kind places |
| `bite`: `may Fido bit Tom` | derivable, as before | Plain places, through the kinds |
| `bite`: `may a man bit a dog` | independent, `witness: none` | Corollary 4 |
| `bite` with the four called animals: `may Bill bit Rex` | derivable, as before | |
| `mother`: `may Ana motherof Ana` | derivable, as before | |
| `bite_not`: `may Fido bit Tom` | **excluded**. This was D1 and should now agree | 6.3; ruling 11: no time stated |
| `bite_not`: `may a dog bit a man` | derivable | |
| `fable`: `may a dog talks` | independent, as before | |

### 8.2 New: corollary 2

| Body | Item | Expect |
|---|---|---|
| `bit_chomped`: `#relations bit/2 chomped/2`, `bit is the same as chomped .`, `Rex bit Bill .` | `Rex chomped Bill` | derivable |
| `barks_bites`: `#relations barks/1 bites/1`, `Rex barks .`, `not Rex bites .` | `barks is the same as bites` | excluded |
| `bit_alone`: `#relations bit/2 chomped/2`, `Rex bit Bill .` | `Rex chomped Bill` | independent |

### 8.3 New: ruling 11

| Body | Item or question | Expect |
|---|---|---|
| `door_past`: `#relations open/1 before/2`, `some ?t : ?t before now and door open at ?t .`, `some ?t : ?t before now and not door open at ?t .` | conflict? | no conflict |
| `door_untimed`: `#relations open/1`, `door open .`, `not door open .` | conflict? | conflict, with two largest agreeing sets |
| `tuesday`: `#relations bit/2`, `Rex bit Bill at tuesday .` | `Rex bit Bill` | derivable (11.3) |
| `tuesday` | `Rex bit Bill at monday` | independent |
| `tuesday` | `not Rex bit Bill` | excluded |
| `two_gods`, unchanged | every row of `SPEC.md` section 9.4 for it | as before |
| `bite_past_not`: `bite`, with `#relations bit/2 before/2`, and `some ?t : ?t before now and not Fido bit Tom at ?t .` | `may Fido bit Tom` | derivable |
| `bite_never_past`: `bite`, with `before/2`, and `if Fido bit Tom at ?t and ?t before now then never .` | `may Fido bit Tom` | derivable |
| `no_dog_bites`: `Rex belongs to dog .`, `Fido belongs to dog .`, `Bill belongs to man .`, `Tom belongs to man .`, `if ?x belongs to dog and ?x bit ?y then never .` | `may Fido bit Tom` | excluded |
| `no_dog_bites` with `Rex bit Bill .` added | conflict? | conflict. Report the largest agreeing sets |
| `park`: `#relations bit/2`, `Rex bit Bill in park .` | `Rex bit Bill` | derivable |
| "Ana was a child" | | out of scope: belonging carries no time in this L1. List it |

### 8.4 New: ruling 10, on the body `genoveva` with its two further records

These rows were read off the five worlds by the assistant and are not yet checked by machine. That is what this test is for.

| Pointed at | Expect |
|---|---|
| nothing | the five largest agreeing sets and the four statuses of `SPEC.md` section 9.1, as before |
| `P1 firstseen y1697 .` | four worlds; `P1 firstseen y1697` derivable |
| `P2 firstseen y1781 .` | four worlds; `P2 firstseen y1781` derivable |
| the rule that a first sighting has one year, and `y1697 is not the same as y1781 .` | three worlds; `y1697 is not the same as y1781` derivable; `P1 firstseen y1697`, `P2 firstseen y1781` and `P1 is the same as P2` independent |
| all five records of the conflict | `no world selected` |

### 8.5 New: corollary 3

The rows "eight" (ruling 6) and "two elements" (ruling 9) of the decided tables were reported as discrepancies. By corollary 3 they hold under `distinct_names` and are open in the default space. Report them as agreeing, with that reason. No computation changes.

### 8.6 New: load (corollary 5)

These spans are computed in the body `load_cases` of section 7.3. The values are what the count of section 7.1 gives; a difference means an error in the program or in this table, and is to be reported.

| Span | Load as written |
|---|---|
| `Rex bit Bill .` | 4 |
| `Rex bit Bill . Bill bit Rex .` | 8 |
| `Rex barks . Fido barks . Toby barks .` | 9 |
| `Rex bit Bill . Rex bit Tom .` | 8 |
| `Rex bit Bill . Rex bit Bill .` | 8 as written; 4 in its world |
| `there are at least 3 dog .` | 3 |
| `every dog barks .` | 3 |
| `if ?x belongs to dog and ?x bit ?y then ?y belongs to man .` | 6 |
| `some ?t : ?t before now and Rex bit Bill at ?t .` | 5 |

Also report, for E19:

- the four worked records (previously 7). **Expected: 12.** Each counts its entity, its role and its mark. Every record of the book is plain, and `has` is the only relation with three participants, so neither the mark of a record nor `has` counts;
- the premises of their entities, 12 records (previously 14). **Expected: 32**, that is 2 for each `E belongs to K .` and 3 for each `K has ROLE MARK .`;
- the 768 records in hand (previously 518). No value is predicted; report it.

The threshold of section 11.1 of `SPEC.md` keeps its subset of four records; only its load changes.

### 8.7 New properties, on random small bodies

Add these to `SPEC.md` section 9.8, with bodies that may carry times and places:

8. **Clause 11.3.** Whenever an occurrence with a time or place is derivable, the same occurrence without it is derivable.
9. **Pointing in a body without conflict changes no status.**
10. **Pointing never reverses.** An item that is derivable under conflict is never excluded when a world is selected, and the reverse.
11. **Two relation words stated to be the same have the same occurrences.** In a body **without conflict** that states that two relation words are the same, replacing one by the other in any item changes no status. Under conflict a largest agreeing set may leave the statement out, so the property is not to be checked there.

The seven properties already in section 9.8 MUST still hold.

## 9. Part B again

Run `run_worlds.py` on all four experiments.

**Expected: every status in Part B is unchanged.** No book states that two relation words are the same, none has a time or a place, and relation words occur in them only as relation words. Report any status that changes, with the world, the item and both values, at the head of the report.

Report the loads of section 8.6 for E19.

Results go to `results/`, overwriting the old files. The report gives the difference against the previous results, computed from git.

## 10. Order of work

1. Read the files of section 2. Create the branch, merge `origin/main`, and set up the environment. Run the existing tests and record how many pass.
2. Reserved words and the parser: R8, `at`, `in`, the kind place `a`. The check of section 4.5.
3. The corrected structure in `structures.py`. Then engine E, then engine S, then their agreement on small bodies.
4. The faster path and conflict, with R8 records kept whole.
5. The possibility layer: sections 6.1 to 6.4.
6. What a span says.
7. Load: sections 7.1 and 7.2.
8. Pointing.
9. The tests of section 8, then the full suite, then the properties.
10. Part B.
11. The documents of section 12. Final commit and push.

Commit after each step, with a message that says what was done. After each step, run the whole suite. Do not go on with a failing test you have not either fixed or written up.

## 11. When something does not work

As `SPEC.md` section 13 says, with one addition. **If a change of this file cannot be made without changing a result this file says stays the same**, report it at the head of `CORRECTIONS_REPORT.md` with the smallest body that shows it, and go on.

**Stop altogether, and report, if:**

- the merge of `origin/main` has conflicts;
- engines S and E disagree and you cannot find why;
- one of the eleven properties fails and you cannot find an error;
- any step would require writing outside `rung_one/`.

## 12. The documents

**`CORRECTIONS_REPORT.md`**, new, in this order, in plain words:

1. One paragraph: what was done, and that every result holds under the given segmentation of L1.
2. **Section 8, row by row.** The expected answer, the program's answer, and one of *agrees*, *disagrees* (with a pointer into `DISCREPANCIES.md`) or *undecided*.
3. **Every other row of `SPEC.md` section 9.** Whether its answer stayed the same.
4. **Part B.** Unchanged, or every change.
5. **Load.** The table of section 8.6 as computed, and the E19 figures.
6. **The working conventions now in force.** W1 to W11, with W4 replaced and W5 corrected, and which results depend on each.
7. **What could not be done**, and why.
8. **How to reproduce.**

**`DISCREPANCIES.md`, `QUESTIONS_FOR_OWNER.md`, `LEAN_NOTES.md`.** Add a section headed "Corrections, 25 December 2026" to each. Do not delete what is there. Where an earlier entry is resolved, say so in the new section and name the corollary or ruling that resolves it.

In `LEAN_NOTES.md`, list at least:

- that one occurrence per tuple is enough when nothing mentions a time, a place or an R8 record (section 5.2);
- that, for bodies whose relation words occur only as relation words and in which no sameness between two relation words is derivable, giving relation words members changes no status. A body whose rules make every two elements the same is a case where it does;
- that finite structures are enough for L1 with times and places that may be absent.

**`REPORT.md`.** Add one line at its head: "Superseded where `CORRECTIONS_REPORT.md` says otherwise."

## 13. Done means

- The suite runs to the end; every failing test is marked and written up.
- Engines S and E agree wherever both apply.
- The eleven properties hold, or their failure is at the head of `DISCREPANCIES.md`.
- `run_worlds.py` has produced a result file for each experiment of Part B.
- `CORRECTIONS_REPORT.md` exists and follows section 12.
- Nothing outside `rung_one/` has changed: `git diff --stat origin/main -- . ':!rung_one'` prints nothing.
- The branch `rung-one-corrections` is pushed.

Then stop. Do not begin Lean, the charters of the experiments, or anything else.
