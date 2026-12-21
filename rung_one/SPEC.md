# Rung one: complete instructions for implementing and running it unattended

Written 21 December 2026 by the assistant at the owner's request. This document is the complete brief for rung one of the formal construction. Follow it exactly. Where it says MUST, there is no discretion. Where something here is impossible or ambiguous, do what section 13 says: record it and go on, or stop. Never improvise a ruling.

You are an AI agent working alone in this repository. You have no memory of the conversations in which the theory was decided. Everything you need is in this file and in the three files it tells you to read.

---

## 1. What rung one is

The theory in `THEORY.md` says what a body of records fixes: which items are derivable, which are excluded and which are independent; what a span says; how much load a span carries; and how much text settles a class of items. Nine rulings in `meaning_theory/RULINGS.md` define those notions in words. No program has yet computed any of them.

Rung one is that program, for the simplest case: a small controlled language whose units are given by construction. It has two parts.

- **Part A.** Write the program, and test it against every case the rulings have decided.
- **Part B.** Run the program on the invented worlds of the experiments already in this repository (E19, E19b, E1 and the E2/E3 pilot), and compare what it says with what those experiments assumed.

The product is a tested program, a set of result files, and a report that says plainly where the program agrees with the rulings, where it does not, and what it could not decide. **A disagreement between the program and a decided case is a finding to report. It is never something to hide, and never a reason to change the expected answer.**

Rung one involves no training, no GPU and no learner. It runs on a CPU.

## 2. Read these first, in this order

1. `THEORY.md`, whole. It is the authoritative summary.
2. `meaning_theory/RULINGS.md`, whole. It holds the nine rulings, the cases each decides, the consequences awaiting proof, and the hypothesis of the programme. Clause numbers such as "1.5" or "7.3" in this file refer to it.
3. `meaning_theory/GLOSSARY.md`.

Then read, as needed for Part B: `E19/reference.py`, `E19b/reference.py`, `E19b/build.py`, `E1/world.py`, `E1/E1_IMPLEMENTATION_SPEC.md`, `E23_pilot/generate.py`, and the `SPEC.md` or `README.md` of each of those folders.

## 3. Hard rules

1. **Write only inside `rung_one/`.** You MUST NOT create, change or delete any file outside it. In particular `THEORY.md`, `meaning_theory/`, every experiment folder (`E1/`, `E1a/`, `E1a_long/`, `E19/`, `E19b/`, `E23_pilot/`), the `REVB_*` files and the files at the repository root are read-only. The experiment folders are frozen and bound by recorded hashes. You may read them and import their Python modules; you MUST NOT run any of their scripts that write files (`build.py`, `freeze.py`, `run.py`, `launch.py`, `make_books.py`, `analyze.py`).
2. **The rulings are the owner's.** You do not make rulings, reword clauses or adopt new terms. Where the clauses do not decide a case, apply the working conventions of section 7. They are the assistant's, provisional, and each one MUST be listed in your report with the results that depend on it. Where neither the clauses nor the conventions decide, mark the case `undecided` and add it to `QUESTIONS_FOR_OWNER.md`.
3. **Never change an expected answer to make a test pass.** The expected answers in section 9 come from the decided tables. If the program disagrees, first look for an error in the program. If you find none, keep the test, mark it as an expected failure with a reference, and write the case up in `DISCREPANCIES.md`. Section 9 itself predicts some disagreements; confirm or refute each prediction.
4. **Every measurement is mechanical.** No judgment of yours enters a result. No language model writes any data or decides any status. Everything is computed by the program from the text of a body.
5. **No guessing.** If a computation times out or exceeds its bounds, the result is `undecided`, with the reason. It is never filled in.
6. **Deterministic.** Fixed seeds everywhere, recorded in the result files. Two runs MUST give identical result files.
7. **Vocabulary.** The theory uses no truth terms and no factive verbs. In every document you write (`README.md`, `REPORT.md` and the others), do not use "true", "false", "truth", "fact", "know" or "grounding". Say that an item *holds* or *fails* in a structure, that a structure *fits* a body, that a record *states* something, that an item is *derivable*, *excluded* or *independent*. Python's `True` and `False` in code are unaffected. The retired terms listed in section 10 of `THEORY.md` MUST NOT be used.
8. **Plain wording.** The owner has asked for clear wording. Write short sentences. Define a term before using it. Prefer an example to an abstraction.
9. **Git.** Work on a branch named `rung-one`, created from `main`. Commit as you complete each numbered step of section 12, with a message that says what was done. Push the branch. You MUST NOT push to `main`, force-push, rewrite history or open a pull request. The owner merges.

## 4. Environment

- Python 3.10 or later. CPU only.
- Packages: `z3-solver`, `networkx`, `pytest`. Install with `pip`. Record exact versions in `rung_one/requirements.txt`. Nothing else is required; do not add packages without need, and list any you add in the report with the reason.
- If `z3-solver` cannot be installed, stop and report (section 13). Do not write a solver of your own in its place.
- Every solver call has a time limit of 60 seconds. On expiry the result is `undecided (time limit)`.
- The whole test suite of Part A should run in under ten minutes. If it does not, report the slow cases; do not remove them.

## 5. The language of rung one (L1)

Rung one works on bodies written in a small language, L1. **Its units are given by construction: tokens are separated by spaces, and a record ends with the token `.`** This is an assumption in the sense of clause 1.5 (see the notes on segmentation under ruling 9). Every result of rung one holds under this given segmentation, and your report MUST say so at its head.

### 5.1 Tokens

- **Reserved words**, which are not elements: `belongs`, `to`, `every`, `no`, `not`, `is`, `the`, `same`, `as`, `there`, `are`, `at`, `least`, `most`, `if`, `and`, `then`, `or`, `never`, `may`, `*`, `.`
- **Variables**, used only inside rules: tokens beginning with `?`, such as `?x`.
- **Numerals**, used only in number records: decimal digits, such as `2`.
- **Element tokens**: every other token. By clause 7.1 kinds, names and kinds of occurrence are elements like any other, so a word such as `dog`, a name such as `Rex` and a relation word such as `bit` are all element tokens.
- **Relation words** are the element tokens declared as relations, each with its number of participants, in a directive line at the head of the body file: `#relations barks/1 bit/2 has/3`. Lines beginning with `#` are otherwise ignored.

By clause 9.3, the same token is the same element wherever it occurs in a body. Two different tokens may or may not be the same element: that is an item (clause 6.2), and in the default space it is open unless the records settle it. **Do not assume that different tokens are different elements.** That assumption is available as the named assumption `distinct_names` (section 6.3).

### 5.2 Records

One record per line. `X`, `Y`, `K`, `J`, `S`, `O` stand for element tokens, `V` for a relation word, `N` for a numeral.

| Form | Written | Reads |
|---|---|---|
| R1 belonging | `X belongs to K .` | X belongs to the kind K |
| R2 occurrence | `S V O ... .` | the relation V among S and the other participants, in order. With one participant: `Rex barks .` |
| R3 denial | `not X belongs to K .` and `not S V O ... .` | the belonging or occurrence fails |
| R4 universal | `every K V O ... .`, `every K belongs to J .`, `no K V O ... .`, `no K belongs to J .` | for every element belonging to K, put in the first place |
| R5 sameness | `X is the same as Y .`, `X is not the same as Y .` | |
| R6 number | `there are at least N K .`, `there are at most N K .` | how many elements belong to K |
| R7 rule | `if A and A ... then H or H ... .`, or `... then never .` | a rule stated outright (clause 1.7). Each `A` and `H` is a pattern of form R1, R2, R3 or R5 that may contain variables. Every variable is read as "for every element". `then never` means the conditions cannot hold together |

A record of any form is a record of the body, and counts as one when conflict is computed (clause 1.9).

### 5.3 Items

An item is what receives a status (clause 7.1). The items of L1 are:

- a closed pattern of form R1, R2 or R5 (closed means without variables), and its denial;
- a pattern of form R4;
- a pattern of form R6;
- a **may-item**, written `may P V P ... .`, where each place `P` is an element token or `*`. `*` means the place is left out. `may dog bit man .` reads "a dog can bite a man"; `may dog bit * .` reads "a dog can bite"; `may Fido bit Tom .` reads "Fido could bite Tom". May-items cannot be stated as records in L1. They are computed (section 7.3).

A rule of form R7 is not an item. A record may state it, and it then bears on which structures fit, but it is not given a status (see the table under ruling 7).

### 5.4 Spans

A span is any sequence of tokens. Its elements are its element tokens.

## 6. What the program computes: structures and statuses

### 6.1 Structures

A structure is one complete way things could be (clause 1.1). For L1 it consists of:

- a non-empty set of members;
- for each element token, the member it stands for. Two tokens may stand for the same member;
- a belonging relation between members;
- for each relation word with n participants, a set of n-tuples of members.

A structure may contain members that no token stands for (clause 1.10).

A record holds in a structure as follows.

- R1: the member X stands for belongs to the member K stands for.
- R2: the tuple of members the participants stand for is in the set for V.
- R3: the corresponding R1 or R2 fails.
- R4 `every K V O ...`: for every member m that belongs to the member K stands for, the tuple (m, O, ...) is in the set for V. `no K ...`: for every such m it is not. Likewise for `belongs to J`.
- R5: the two tokens stand for the same member, or do not.
- R6: at least, or at most, N distinct members belong to the member K stands for.
- R7: for every choice of members for the variables, if all the conditions hold then at least one of the conclusions holds; with `never`, the conditions do not all hold.

These readings of belonging, sameness, `every` and `no` are the rules of the built-in relations that clause 7.2 left to be written out. They are part of the theory's own logic, not laws about any world. List them in your report as written here.

A structure **fits** a body when every record of the body holds in it (clause 1.2).

### 6.2 Spaces and statuses

The **default space** is the set of all structures. It admits no law the records do not state (clause 1.5).

A **named assumption** is a named set of records, usually rules of form R7, kept in a file under `rung_one/assumptions/`. The space under an assumption is the set of structures in which those records hold as well.

For a body, a space and an item of form R1 to R6 (clause 1.3):

- **derivable**: the item holds in every structure of the space that fits the body;
- **excluded**: it fails in every one;
- **independent**: it holds in some and fails in others.

If no structure of the default space fits the body, the body is in **conflict**; section 6.4 applies. If structures of the default space fit the body but none of the space under a named assumption does, report **assumption refuted** for that assumption. That is a failed assumption and not a conflict.

### 6.3 Standard named assumptions

Provide these, and any others Part B needs, each in its own file with a one-line statement in plain words:

- `distinct_names`: different element tokens are different elements. Generated per body.
- Others as section 11 specifies.

Every result MUST record the space it was computed in: `default`, or the list of named assumptions.

### 6.4 Conflict (clause 1.9)

When the body is in conflict, find every **largest agreeing set**: a set of its records that some structure of the default space fits, and to which no further record of the body can be added without losing that. No record is discarded and none is preferred. Then:

- an item is derivable if it is derivable from every largest agreeing set;
- excluded if it is excluded from every one;
- independent otherwise.

Report the conflict itself: the largest agreeing sets, and for each the records it leaves out. By clause 9.5 these sets are the worlds within the body.

The bodies of Part A are small. A search over subsets of the records that take part in the conflict is enough. Records that belong to every largest agreeing set need not be searched over. If a body has more than 20 records taking part in a conflict, report `undecided (conflict too large)`.

Under a named assumption, conflict is still computed in the default space; within each largest agreeing set, statuses are then computed in the assumed space.

### 6.5 Two engines that check each other

Implement the status computation twice, independently.

- **Engine S (solver).** Translate the body, the assumptions and the item into formulas over one unbounded sort of members, with the rules as universally quantified clauses, and ask `z3` whether body with the item denied can be fitted, and whether body with the item asserted can be fitted. Derivable: the first cannot. Excluded: the second cannot. Independent: both can.
- **Engine E (exhaustive).** For bodies small enough, enumerate structures and read the statuses off directly. Take as members one member for each group of tokens made the same, over every way of grouping the tokens, plus zero, one and two further members. A relation word needs a member only if the body uses it as a participant, as a kind or in a sameness record. Enumerate only the yes-or-no choices that the body, the assumptions and the item can depend on: the closed patterns they contain, and, for each universal record or rule, its instances over the members. Use engine E where this gives at most two million structures; elsewhere it reports `undecided (too large)`.

Every Part A test on a body small enough for engine E MUST be run on both engines, and the two MUST agree. A disagreement is a bug in one of them; find it.

A faster path is allowed for large bodies in Part B: when a body and its assumptions contain only records of forms R1, R2, R5 (sameness only) and rules of form R7 with a single conclusion, compute what is derivable by applying the rules repeatedly until nothing new follows, treating sameness with a union of classes. Check this path against engine S on a sample of at least 200 items per world, and report the agreement.

Record in `LEAN_NOTES.md` every general claim the program relies on without proof, each as one plain sentence. At least: that finite structures are enough for L1; that two further unnamed members are enough for engine E on the tests; that the faster path gives the same statuses as engine S for the bodies it is used on.

## 7. Working conventions

The rulings deferred some points to rung one. The conventions below fill them so that the program can be written. **They are the assistant's and provisional.** Implement each behind a named switch where that is practical, list each in the report, and say which results would change without it.

### 7.1 The list

- **W1. What counts as a witness.** A witness is a closed occurrence (form R2) that is derivable in the space, whether stated or not.
- **W2. The kinds of an element.** The kinds of an element are every K such that "the element belongs to K" is derivable in the space (clause 1.11).
- **W3. Leaving a place out.** In a may-item a place may be left out (`*`). "A dog can bite" is `may dog bit *`. The worked example's "biting takes a patient" is read as `may * bit *`.
- **W4. A place may keep its element.** In a may-item a place may hold the element itself. `may dog bit Bill` reads "a dog can bite Bill".
- **W5. Load as written** (clauses 3.2 and 3.3) is counted for spans made of records or record-shaped patterns, as the number of the following parts:
  1. each distinct element token in the span, counted once however often it occurs;
  2. each distinct relation in the span, whether a relation word or the built-in belonging or sameness, counted once;
  3. the mark of each record (plain, `not`, `every`, `no`), counted once per distinct mark, and only if the body contains records with a different mark.
  A part is counted only if the body shows it could have been otherwise, which is taken to mean that the body contains at least one other token of the same sort: another element token, or another relation with the same number of participants. Force and affect are not represented in L1 and are not counted.
- **W6. Forced changes.** In L1 the only parts that must change together are occurrences of the same token. No other dependence between parts is computed.
- **W7. A symmetry of a body** is a way of exchanging element tokens, relation words included, that maps the set of the body's records onto itself and maps each relation word to one with the same number of participants. Reserved words are never exchanged. Under a named assumption, the assumption's records must be mapped onto themselves as well.
- **W8. A possibility for a kind through its members.** A kind-level place matches a witness's participant if the participant belongs to that kind, or if some element that derivably belongs to that kind shares a kind with the participant. This gives "a dog could fly" in a body where a dog is an animal and some animal flies, as the note under ruling 2 requires.
- **W9. What a span says leaves out closed occurrences.** Section 4 of `THEORY.md` says the output is modal, not episodic. So what a span says contains belongings, sameness and difference, universals, numbers and may-items, and never a closed occurrence of form R2.
- **W10. Saying the same** (clause 3.4). Two spans, each made of records, say the same in a body when, in every structure in which the *rules* the body states hold (its records of forms R4 and R7 only, leaving out all others), the records of the one all hold exactly when the records of the other all hold.

### 7.2 The values a result can take

- For an item of form R1 to R6: `derivable`, `excluded`, `independent`.
- For a may-item: `derivable`, `excluded`, `not_content`, and, under conflict, `independent`.
- For anything the program could not settle: `undecided`, always with its reason in brackets.
- Alongside any of these, where they apply: `conflict` (with the largest agreeing sets) and `assumption refuted` (with the name of the assumption).

### 7.3 The possibility layer (clauses 1.6, 1.10, 1.11, 7.3)

For a may-item `may P1 V P2 ... Pn` and a witness `a1 V a2 ... an` (for one participant, `a1 V`):

- a place `*` matches any participant;
- a place holding a token `p` matches the participant `a` if any of these holds:
  1. `p` and `a` are derivably the same element;
  2. `a` derivably belongs to `p` (the place names a kind of the participant);
  3. `p` and `a` share a kind (the place names another member of a kind of the participant);
  4. some element that derivably belongs to `p` shares a kind with `a` (W8).

The may-item is **witnessed** if some witness matches it in every place.

The may-item is **excluded** if the statement "some elements, taken as the places say, stand in V" is excluded in the space. For a place holding a token `p`, "taken as the place says" means: `p` itself, or any element belonging to `p`. For `*`, any element.

Status of a may-item:

- `excluded` if it is excluded;
- otherwise `derivable` if it is witnessed;
- otherwise `not_content` (clause 1.6: a possibility with no witness is not content).

Under conflict, a may-item is derivable, excluded or not content if it has that status in every largest agreeing set, and independent otherwise.

No exception is made for the same element filling two places (see "Weak possibilities that are accepted" under ruling 7).

### 7.4 What a span says (ruling 2)

Given a body, a space and a span: list every item that is derivable (for may-items: derivable), is of a kind W9 allows, and in which at least one element of the span takes part, whether as a participant, as a kind or as the relation word. Candidates are built from the element tokens of the body and `*`. Number items are tried for N from 1 to 3.

This is required only for bodies with at most 30 element tokens. For larger bodies report `undecided (too large)`.

A chain through an element the span does not contain never appears, because every item is a single relation (clause 2.3). Check this on the worked example.

### 7.5 Load (ruling 3)

- **Load as written**: by W5.
- **Saying the same**: by W10, decided with engine S.
- **Load in its world** (clause 3.5): the smallest load as written among spans that say the same. Search spans made of at most as many records as the given span, over the body's tokens, and report the result as an upper bound, with the bound of the search stated. In general this quantity cannot be computed; never report it as exact unless the search was exhaustive within a stated class.

### 7.6 The threshold (ruling 8)

The threshold of a class of items in a space is the least load of text that settles every item of the class. Compute it relative to a **pool**: a given list of records from which the text is drawn.

`threshold(pool, class, space, given)` returns the least load as written, by W5, of a subset of the pool under which, together with the records in `given`, every item of the class is derivable or excluded in the space. It returns one such subset as well. `given` is a list of records taken as already in hand; it may be empty. Report the load and the number of records of the subset, and separately those of `given`. If no subset of the pool settles the class, report that. Exact search is required for pools of at most 20 records; for larger pools report a subset found by adding records one at a time and removing any that prove unnecessary, and call the result an upper bound.

Which load is meant when thresholds are compared, as written or in its world, is open (see ruling 8). Use load as written and say so.

### 7.7 Symmetry, counterparts and anchors (rulings 4, 5 and 6)

- **Symmetries** of a body, by W7. For small bodies find all of them; report the groups of tokens that symmetries exchange.
- **Recoding** a body: replace each element token by another under a one-to-one map. Statuses MUST be unchanged by recoding (clause 4.2); section 9 tests this.
- **Counterparts**: given a body and a recoding of it, a token's counterpart is fixed when every one-to-one map of tokens that carries the first body's records onto the second's sends the token to the same place. It is fixed exactly for tokens that no symmetry moves; check that the two computations agree.
- **Anchors**: the least number of tokens that, once their counterparts are given, leave every other counterpart fixed. Exact for bodies with at most 12 tokens exchanged by symmetries; otherwise an upper bound.
- **Grades of a pair of tokens** (table under ruling 6): `one` if "the same" is derivable; `told apart` if it is excluded; `not told apart` if it is independent. For a pair told apart, also report whether a symmetry exchanges them: if so they are told apart only as a pair.
- **Whom "I" names** (clause 5.2): `I` is an element token like any other. For each candidate, report the status of `I is the same as X`.
- **Number** (clause 6.3): the status of `there are at least N K` and `there are at most N K`.

### 7.8 Bodies (ruling 9)

- A body is a set of records. The order of records plays no part. Check that reordering a body changes no result.
- `join(A, B)` takes two bodies as one: the union of their records. What they write alike is thereby the same element (clauses 9.3 and 9.4).
- `apart(A, B)` keeps them as two: every element token of each is marked with the name of its body, so that nothing is shared. Records of form R5 between tokens of the two can then be added as joining records.

## 8. What to deliver

All inside `rung_one/`.

```
rung_one/
  SPEC.md                  this file; do not change it
  README.md                how to install and run, in plain words
  requirements.txt
  l1/                      the program
    language.py            tokens, reader for body files, records, items, spans
    structures.py          structures and what holds in them
    engine_solver.py       engine S
    engine_exhaustive.py   engine E
    closure.py             the faster path of section 6.5
    status.py              statuses, spaces, named assumptions
    conflict.py            largest agreeing sets
    possibility.py         the possibility layer
    span.py                what a span says
    load.py                load as written, saying the same, load in its world
    threshold.py
    symmetry.py            symmetries, recoding, counterparts, anchors, grades
    bodies.py              join, apart, reordering
  assumptions/             named assumptions, one file each
  bodies/                  the L1 bodies of section 9, one file each
  tests/                   pytest; one file per ruling, plus properties
  worlds/                  Part B: one adapter per experiment
  run_worlds.py            runs Part B and writes results/
  results/                 JSON result files
  REPORT.md
  DISCREPANCIES.md
  QUESTIONS_FOR_OWNER.md
  LEAN_NOTES.md
```

You may split or merge modules if the code is clearer for it. Every public function has a docstring that names the clause it implements. Keep the code plain: no cleverness that a reader would have to decode.

## 9. Part A: the tests

Write each body below as a file in `rung_one/bodies/` and each case as a test. "Expect" gives the answer from the decided tables. "Predicted" marks a place where the assistant expects the program, in the default space, to differ from a decided table; confirm or refute it and write it up. Unless a space is named, the space is the default. Where a body is given without its `#relations` line, write one that declares each relation word the body uses, with the number of participants its records show.

### 9.1 Ruling 1

Body `luna`:

```
#relations barks/1 flies/1
Rex belongs to dog .
Rex barks .
Fido belongs to dog .
Fido barks .
Toby belongs to dog .
Toby barks .
Luna belongs to dog .
```

| Item | Expect |
|---|---|
| `may dog barks` | derivable |
| `may Luna barks` | derivable |
| `Luna barks` | independent |
| `may Luna flies` | not_content |
| `every dog barks` | independent |
| after adding `Zed belongs to dog .`: `may Zed barks` | derivable (a dog the body said nothing else about) |
| after adding `Rex belongs to animal .`, `Tom belongs to cat .`, `Tom belongs to animal .`: `may Tom barks` | derivable |
| after adding `Luna barks .`: `Luna barks` | derivable (clause 5.1: a new record settles it) |

Body `genoveva`, the case of clause 1.9:

```
#relations firstseen/2
P1 belongs to planet .
P2 belongs to planet .
P1 firstseen y1697 .
P2 firstseen y1781 .
P1 is the same as P2 .
```

**Predicted:** as written, this body is not in conflict in the default space, because no record states that a first sighting is unique or that the two years are two. Confirm. Then add the two records

```
if ?p firstseen ?y and ?p firstseen ?z then ?y is the same as ?z .
y1697 is not the same as y1781 .
```

and expect a conflict, with:

| Item | Expect |
|---|---|
| `there are at least 1 planet` | derivable |
| `P1 firstseen y1697` | independent |
| `P2 firstseen y1781` | independent |
| `P1 is the same as P2` | independent |

Report the largest agreeing sets. Note that the two added records are records of the body like the others, so some largest agreeing sets leave one of them out. Report this as a discrepancy of presentation: the decided table lists three records, and the conflict needs five.

### 9.2 Ruling 2

Body `rex_chillan`, the worked example of section 4 of `THEORY.md`:

```
#relations bit/2 called/2 livesin/2
Rex belongs to dog .
m1 belongs to man .
Bill belongs to propername .
Rex bit m1 .
m1 called Bill .
Bill livesin Chillan .
```

The theory file writes this body in English and does not state that the man is a man or that Bill is a proper name. The L1 body states both. Say so in the report.

Span: `dog bit man`. What the span says MUST contain `Rex belongs to dog`, `m1 belongs to man`, `may dog bit *`, `may * bit *`, `may dog bit man`, `may man called propername`. It MUST NOT contain any item in which `Chillan` takes part.

Body `flying`: `Rex belongs to dog .`, `Rex belongs to animal .`, `Tweety belongs to animal .`, `Tweety flies .`, with `#relations flies/1`. Span: `dog`. Expect `may dog flies` among what the span says (W8).

### 9.3 Ruling 3

| Case | Expect |
|---|---|
| In `rex_chillan`, load as written of the span `Rex bit m1` and of the span `dog bit man` | equal |
| In `rex_chillan`, spans `Rex belongs to dog .` and `Bill livesin Chillan .` | do not say the same |
| Body `wife`: `#relations wifeof/2 husbandof/2`, `Adaly wifeof I .`; spans `Adaly wifeof I .` and `I husbandof Adaly .` | do not say the same in the default space |
| The same, under a named assumption `wife_husband` holding `if ?x wifeof ?y then ?y husbandof ?x .` and its converse | say the same |
| The same two rules written into the body as records | say the same, with no assumption |
| A span and the same span written twice | equal load as written |

Out of scope for L1, to be listed as such in the report: the two sentences about primes (they need arithmetic), and the count of six independent choices in "Adaly Arcia is my wife and I love her very much" (it needs English).

### 9.4 Rulings 4, 5 and 6

Body `ring`: eight residents `n1`…`n8`, eight houses `h1`…`h8`, relations `livesin/2`, `haswell/1`, `colour/2`. For each k: `nk livesin hk .`, `hk haswell .`, `hk colour white .`. Then `I livesin myhouse .`, `myhouse haswell .`, `myhouse colour white .`

| Case | Expect |
|---|---|
| `I is the same as nk`, for each k | independent |
| Symmetries | every exchange of whole pairs (nk, hk) is one; `n1`…`n8` are all exchanged with one another. **Predicted:** the pair (`I`, `myhouse`) is exchanged with them too, since the body says of it exactly what it says of each other pair |
| Counterparts under a random recoding | not fixed for any `nk` or `hk` |
| Anchors, for the body without its three records about `I` and `myhouse` | 7 |
| Anchors, for the whole body | **Predicted:** 8 |
| After adding `I is the same as n3 .`: `I is the same as n3` | derivable |
| `there are at least 8 house`, after adding `hk belongs to house .` for each k | **Predicted:** independent in the default space, derivable under `distinct_names`. The table under ruling 6 says "eight". Confirm and report |

Body `ring_red`: as `ring`, but `h3 colour red .` in place of white, and `myhouse colour red .` Expect `I is the same as n3` to be independent in the default space (**predicted**). Then search over the following candidate assumptions, alone and combined, and report every smallest combination under which it becomes derivable. **Predicted:** there are two such combinations, one through the house (`distinct_names`, `one_colour_each`, `myhouse_is_a_house`, `one_resident_each`) and one through the resident (`distinct_names`, `one_colour_each`, `i_is_a_resident`, `i_lives_in_one_house`). Confirm or correct.

- `distinct_names`;
- `i_lives_in_one_house`: nothing lives in two houses;
- `one_resident_each`: no house has two residents;
- `one_colour_each`: nothing has two colours;
- `i_is_a_resident`: `I` is the same as one of `n1`…`n8`;
- `myhouse_is_a_house`: `myhouse` is the same as one of `h1`…`h8`.

Body `ana_ben_stated`: `Ana livesin h1 .`, `Ben livesin h2 .`, `I is the same as Ana .` Expect `I is the same as Ana` derivable.

Body `ana_ben_tea`: `Ana livesin h1 .`, `h1 colour red .`, `Ben livesin h2 .`, `h2 colour white .`, `I likes tea .` Expect `I is the same as Ana` and `I is the same as Ben` both independent. The table under ruling 5 adds that no symmetry is involved here. **Predicted:** that note does not hold under W7. Exchanging Ana with Ben, `h1` with `h2` and `red` with `white` maps the records onto themselves, because `red` and `white` are element tokens like any other. Confirm and report.

Body `ana_ben_uneven`: the same without `h2 colour white .` Expect both items independent, and no symmetry exchanging Ana and Ben: the records simply say too little.

Body `two_gods`: `g1 belongs to god .`, `g2 belongs to god .`, `I belongs to god .`, `g1 on m1 .`, `not g1 on m2 .`, `g2 on m2 .`, `not g2 on m1 .`

| Item | Expect |
|---|---|
| `g1 is the same as g2` | excluded (the records settle that they are two) |
| `I is the same as g1`, `I is the same as g2` | independent |
| Grade of the pair g1, g2 | told apart, and exchanged by a symmetry: told apart only as a pair |

Number, in body `luna`:

| Item | Expect |
|---|---|
| `there are at least 1 dog` | derivable |
| `there are at least 2 dog` | independent in the default space; derivable under `distinct_names` |
| `there are at least 5 dog` | independent in both |
| after adding the record `there are at least 2 dog .`: the same item | derivable |

Out of scope, to be listed: "1 and −1 among the integers under addition" (it is a statement about a structure, not about a body).

### 9.5 Ruling 7

Body `bite`: `#relations bit/2`, `Rex belongs to dog .`, `Fido belongs to dog .`, `Bill belongs to man .`, `Tom belongs to man .`, `Rex bit Bill .`

| Item | Expect |
|---|---|
| `may dog bit man` | derivable |
| `may dog bit *`, `may * bit man` | derivable |
| `may Fido bit Tom` | derivable |
| `may man bit dog` | not_content |
| after adding that all four belong to `animal`: `may Bill bit Rex` | derivable |

Bodies `pairing_1` and `pairing_2`: a dog bit a man and a cat bit a mouse; a dog bit a mouse and a cat bit a man. Expect the sets of derivable may-items with kinds in both places to differ between the two bodies.

Body `mother`: `Ana belongs to person .`, `Ben belongs to person .`, `Ana motherof Ben .` Expect `may Ana motherof Ana` derivable.

Reader: a rule of form R7 is accepted as a record and refused as an item.

### 9.6 Ruling 8

Body `mini_e19`: two roles `ra`, `rb` with two marks each, a third role `rc` with marks `c0`, `c1`; eight entities, each belonging to its own kind, with the kind's marks for `ra` and `rb` stated as `K has ra M .`; four entities "worked", one for each combination of the marks, with `E has rc C .` stated; four "withheld", one for each combination, with nothing stated for `rc`. Use `#relations has/3`.

Named assumption `rule_family`:

```
if ?x belongs to ?k and ?k has ra ?a and ?k has rb ?b and ?x has rc ?c and ?y belongs to ?j and ?j has ra ?a and ?j has rb ?b then ?y has rc ?c .
if ?x has rc ?c and ?x has rc ?d then ?c is the same as ?d .
c0 is not the same as c1 .
```

| Case | Expect |
|---|---|
| Each withheld entity's `rc` mark, default space | independent |
| The same, under `rule_family` | derivable, with the mark of the worked entity that has the same combination |
| Remove one worked entity's `rc` record | the withheld entity with that combination becomes independent |
| Threshold of the four withheld items under `rule_family`; pool = the four worked `rc` records; given = every other record of the body | the subset is all four worked `rc` records; report its load and its number of records |
| The same with any one of the four left out of the pool | no subset of the pool settles the class |
| Threshold in the default space, same pool and given | no subset of the pool settles the class |
| Add a fifth worked entity with the same combination of marks as one of the four and the other `rc` mark | assumption refuted |

### 9.7 Ruling 9

| Body | Expect |
|---|---|
| `fable`: `#relations talks/1`, `d1 belongs to dog .`, `d1 talks .`, `no dog talks .` | conflict; `may dog talks` independent; report the largest agreeing sets. Note that leaving out `d1 belongs to dog .` also restores agreement |
| `bite_not`: `bite` with `not Fido bit Tom .` added | no conflict; `may dog bit man` derivable; `may Fido bit Tom` excluded; `every dog bit Bill` independent |
| `rex_merged`: `Rex belongs to dog .`, `Rex bornin Chillan .`, `Rex diedin Lima .` | both occurrences derivable of the one element `Rex` |
| `rex_apart`: `d1 called Rex .`, `d1 bornin Chillan .`, `d2 called Rex .`, `d2 diedin Lima .`, `d1 is not the same as d2 .` | `d1 diedin Lima` independent; `d1 is the same as d2` excluded |
| `join` of two bodies that share a token, against `apart` of the same two | under `join` the shared token's records combine; under `apart` they do not, until a record of form R5 joins them |

### 9.8 Properties, on random small bodies with fixed seeds

Generate at least 300 small bodies (at most 6 element tokens, at most 8 records, relations with one or two participants). Check:

1. Whenever some structure fits, exactly one of derivable, excluded, independent holds for each item of form R1 to R6.
2. **While the records agree, what is settled stays settled:** adding a record that leaves the body without conflict never changes a derivable or excluded item of form R1 to R6.
3. **Reopened, never reversed:** adding a record to a body without conflict, so as to produce a conflict, never turns a derivable item into an excluded one, nor an excluded one into a derivable one.
4. **A narrower space settles more:** under any named assumption that is not refuted, every item derivable or excluded in the default space keeps its status.
5. **Recoding changes nothing:** every status is the same after a random one-to-one recoding of the tokens.
6. **Order plays no part:** every status is the same after shuffling the records.
7. Engines S and E agree wherever E applies.

These are the first, third and fourth statements under "Consequences awaiting proof" in the rulings sheet, with clause 4.2 and the section 4 statement on order. A failure of any of them is a serious finding: recheck the program, then report it at the head of `DISCREPANCIES.md`.

## 10. What every result file records

Each file in `results/` is JSON, with keys sorted. Each result carries: the body's name and the SHA-256 of its file; the space; the item or span; the status or value; which engine or path produced it; whether it was cross-checked; the working conventions it depends on; the seed, where one was used; and the versions in `requirements.txt`.

## 11. Part B: the existing worlds

Write one adapter per experiment in `rung_one/worlds/`. An adapter reads the experiment's own files and produces L1 bodies in memory. It MUST read the book as text and MUST NOT take any answer from the experiment's stored targets or generator metadata when building the body. Stored targets are used only afterwards, for comparison. Before writing each adapter, open the files and check their format yourself; the descriptions below are the assistant's reading and may be incomplete.

For every world report: the number of records, of element tokens, and whether the body is in conflict.

### 11.1 E19 (`E19/`)

Sixteen worlds, numbered 0 to 15, and a calibration world −1; three arms R, S and U. Books are `E19/books/w{n}_{arm}.txt`. Each line has five tokens: `E belongs to K .`, `K has ROLE MARK .` or `E has ROLE MARK .`. Read `has` as a relation with three participants. `E19/oracle/world_{n}.json` gives the three roles and the three pairs of marks; use it only to learn which tokens are roles and marks. `E19/queries/` and `E19/oracle/w{n}_{arm}_targets.json` hold the questions and the stored answers. `E19/reference.py` holds the experiment's own solver, `compatible`.

For each world and arm, for each withheld entity (an entity with no stated mark for the third role), compute the status of `E has ROLE3 MARK` for each of the two marks:

1. In the default space. **Predicted:** independent for both marks.
2. Under the named assumption `e19_rule_family`, written for that world's roles and marks on the pattern of `rule_family` in section 9.6. **Predicted:** in arms R and S one mark is derivable and the other excluded, and the derivable one is the stored target; in arm U the assumption is refuted.
3. Compare with the stored targets and with `compatible`: report, per world and arm, how many items agree.

Then, for one world of arm R, compute the threshold of section 7.6 for the class of withheld items under `e19_rule_family`. Take as pool the worked entities' third-role records and as given every other record of the book. The pool has 128 records, so the search gives an upper bound. Add a direct check: for each of the four combinations of the first two marks, a subset with no worked record for that combination does not settle the class. **Predicted:** four worked records suffice, one for each combination, and no three do. Report the load of those four records, and the load of the premises of the entities they concern, in load and in records.

### 11.2 E19b (`E19b/`)

The same worlds in two encodings, `prose` and `emoji`: `E19b/books/w{n}_{encoding}_{arm}.txt`. `E19b/reference.py` has functions that decode a book and map labels between the encodings; read them, and use them only to read the emoji books into L1 bodies and to pair each token with its counterpart.

For every world and arm, compute the statuses of section 11.1 in both encodings and check that they coincide, item for item, once tokens are paired. This is clause 4.2 on the experiment's own books. **Predicted:** they coincide everywhere. Report any item where they do not.

### 11.3 E1 (`E1/`)

Books are `E1/books/{sym,c1,c2}_{S,M,L}_o{k}.txt`. Each book describes an invented world and a ring of eight houses with eight residents, and contains sentences in the first person. The sentences are made from the templates in `E1/world.py`: several templates state each relation, in different words.

Build two readings of each book:

- **Reading A, literal.** Every template is its own relation. Tokens written differently are different tokens: `i`, `me` and `my` are three tokens.
- **Reading B, under the named assumption `e1_templates`.** Templates of one relation in `E1/world.py` state that relation; `i`, `me` and `my` are one element `I`; `house k` is one element token per house; `my house` is one element token. Write the assumption's plain statement carefully: it is a reading taken from outside the records.

The part of a book that describes the invented world shares no element token with the ring and the first-person sentences. Check that, and if it holds, analyse the ring part alone and say so.

For reading B report, for each condition and size:

1. `sym`: for each resident, the status of `I is the same as N`. **Predicted:** independent for all eight. Report the symmetries of the ring part and which tokens they exchange.
2. `c1`: the same. **Predicted:** derivable for the resident the book names, excluded or independent for the others; say which.
3. `c2`, the red-house condition: the same, first in the default space, then under each combination of the candidate assumptions of body `ring_red` in section 9.4, adapted to the book's tokens. **Predicted:** independent in the default space. Report every smallest combination under which the narrator's identity becomes derivable. This answers a question the rulings sheet lists under ruling 5.
4. For the eight orders `o0`…`o7` of one condition and size, check that the eight books give the same body as a set of records, or report how they differ.

For reading A report only whether anything about whom `i` names is derivable, and how many separate relations the literal reading produces.

### 11.4 The E2/E3 pilot (`E23_pilot/`)

Books are `E23_pilot/books/w{n}_{consistent,scrambled}.txt`. Lines take forms such as `E belongs to K .`, `K includes E .`, `K has mark C .`, `the mark of K is C .`, `E has mark C .`, `the mark of E is C .`. `E23_pilot/generate.py` holds the generator and its own solver, `reference`. Items come in three families: stated, "neptune" (the kind's mark is stated, the entity's is not) and independent (neither is stated).

Read literally: `has mark` and `the mark of … is` are two relations, and `includes` is a relation of its own, not the reverse of belonging.

For each world and each condition, for every entity of the neptune and independent families, compute the status of `E has mark C` for both colours:

1. In the default space. **Predicted:** independent in both families.
2. Under the named assumption `pilot_inheritance`: `if ?e belongs to ?k and ?k has mark ?c then ?e has mark ?c .` **Predicted:** in the neptune family the kind's colour becomes derivable; in the independent family both stay independent.
3. Under `pilot_inheritance` together with `one_mark_each` (nothing has two marks) and `distinct_names`. **Predicted:** in the consistent condition, the other colour is excluded for neptune items; in the scrambled condition, report whether the assumption is refuted.
4. Compare with the stored targets and with `reference`.

State the consequence in the report in one sentence: whether the pilot's "derivable" items are derivable in the default space or only under a named assumption.

### 11.5 What Part B does not do

It does not read any learner's results. Comparing the archived runs with these statuses is a later step and is out of scope here.

## 12. Order of work

1. Read the files of section 2. Create the branch. Set up the environment.
2. `language.py` and `structures.py`, with tests of the reader on every body of section 9.
3. Engine E, then engine S, then their agreement on small bodies.
4. Statuses, named assumptions, conflict. Tests of sections 9.1 (without may-items), 9.4 and 9.7.
5. The possibility layer. Tests of sections 9.1 and 9.5.
6. What a span says. Tests of section 9.2.
7. Load and saying the same. Tests of section 9.3.
8. The threshold. Tests of section 9.6.
9. Symmetry, recoding, counterparts, anchors, grades. Remaining tests of section 9.4.
10. Bodies: join, apart, reordering. Remaining tests of section 9.7.
11. The properties of section 9.8.
12. Part B, in the order E19, E19b, the pilot, E1.
13. The four documents of section 14. Final commit and push.

After each step, run the whole test suite. Do not go on with a failing test you have not either fixed or written up.

## 13. When something does not work

- **A decided case disagrees with the program, and you find no error in the program.** Keep the test, mark it as an expected failure with a pointer to its entry, write the entry in `DISCREPANCIES.md` (the case, the expected answer and its clause, the program's answer, the smallest body that shows it, and what record or assumption would make them agree), and go on.
- **The clauses and the conventions do not decide a case.** Mark it `undecided`, write the question in `QUESTIONS_FOR_OWNER.md` in one or two plain sentences with the options you can see and what each would change, and go on. Do not pick an option.
- **A convention of section 7 proves unworkable or self-contradictory.** Say so in `QUESTIONS_FOR_OWNER.md`, keep the convention as written wherever it can still be applied, and mark the affected results.
- **An experiment's files do not have the form section 11 describes.** Describe what you find, adapt the adapter if the reading is plain, and say what you did. If the reading is not plain, skip that experiment and report it.
- **Stop altogether, and report, if:** `z3-solver` cannot be installed; the engines disagree and you cannot find why; one of the properties of section 9.8 fails and you cannot find an error; or any step would require writing outside `rung_one/`.

## 14. The report

`REPORT.md`, in this order, in plain words:

1. One paragraph: what was done, and that every result holds under the given segmentation of L1.
2. **The decided cases.** One table: each row of each decided table in the rulings sheet; the program's answer; and one of *agrees*, *disagrees* (with a pointer into `DISCREPANCIES.md`), *out of scope* or *undecided*. Include the rows section 9 lists as out of scope.
3. **The predictions of this file.** Each place marked "Predicted" in sections 9 and 11, and whether it was confirmed.
4. **The rules of the built-in relations**, as implemented.
5. **The working conventions.** Each of W1 to W10, and which results depend on it.
6. **The named assumptions used**, each in one plain sentence, and what each one changed.
7. **Part B**, experiment by experiment, with the comparisons against the stored answers, and the one-sentence consequences asked for in section 11.
8. **What could not be computed**, and why.
9. **How to reproduce**: the commands, the versions, the running times.

`DISCREPANCIES.md`, `QUESTIONS_FOR_OWNER.md` and `LEAN_NOTES.md` as described above. If one of them has nothing in it, it says so in one line.

## 15. Done means

- The test suite runs to the end; every failing test is marked and written up.
- Engines S and E agree wherever both apply.
- The properties of section 9.8 hold, or their failure is at the head of `DISCREPANCIES.md`.
- `run_worlds.py` has produced a result file for each experiment of Part B, or the report says why not.
- The four documents exist and follow section 14.
- Nothing outside `rung_one/` has changed: `git diff --stat main -- . ':!rung_one'` prints nothing.
- The branch `rung-one` is pushed.

Then stop. Do not begin Lean, the charters of the experiments, or anything else in the rulings sheet's list of what follows.
