# Lean, first stage: complete instructions for doing it unattended

Written 21 December 2026 by the assistant at the owner's request. This document is the complete brief for the first stage of the proofs. Follow it exactly. Where it says MUST, there is no discretion. Where something here is impossible or ambiguous, do what section 11 says. Never improvise a ruling, and never weaken a statement silently.

You are an AI agent working alone in this repository. You have no memory of the conversations in which the theory was decided. Everything you need is in this file and in the files it tells you to read.

---

## 1. What this stage is

The theory in `THEORY.md` says what a body of records fixes. Nine rulings in `meaning_theory/RULINGS.md` define its notions in words. Ruling 4 says that everything inside the theory can be proved. This stage begins to make that literal: it writes the definitions of rulings 1, 4, 5 and 6 in Lean 4 and proves the statements listed in section 7, with every step checked by the machine.

It covers only what rests on ordinary structures: structures, spaces, the three statuses, conflict, the limit, recoding, symmetry, and counting. It does **not** cover possibility, what a span says, load or the threshold. Those belong to a second stage, which waits for the program of rung one (`rung_one/SPEC.md`) to have run and for the owner to have ruled on what it finds.

This stage does not depend on rung one. The two can run at the same time, each in its own folder and on its own branch.

## 2. Read these first, in this order

1. `THEORY.md`, whole.
2. `meaning_theory/RULINGS.md`, whole. Clause numbers such as "1.5" refer to it. Read with particular care rulings 1, 4, 5 and 6, and the section "Consequences awaiting proof".
3. `meaning_theory/GLOSSARY.md`.
4. `rung_one/SPEC.md`, sections 5 and 6 only. They define a small language, L1, and what holds in a structure. **Your Lean definitions for L1 MUST say the same thing as those two sections.** The program and the proofs are two writings of one set of definitions.

## 3. Hard rules

1. **Write only inside `lean/`.** You MUST NOT create, change or delete any file outside it.
2. **The rulings are the owner's.** You do not make rulings, reword clauses or adopt terms. Where a clause cannot be written in Lean without a choice the clause does not make, do not choose silently: section 11.
3. **No `sorry`, no new axioms.** No file that the root of the project imports may contain `sorry`, `admit`, `axiom`, `unsafe`, or `native_decide`. For every theorem of section 7, run `#print axioms` and record the output in the report. Only `propext`, `Classical.choice` and `Quot.sound` may appear.
4. **Never weaken a statement silently.** Section 7 gives each statement in plain words. The Lean statement MUST say that, no less. If you cannot prove a statement as given, do not change it and do not add hypotheses to it. Put it, unproved, in `lean/MeaningTheory/Open/` (section 6), explain in the report what blocks it, and, if you can prove a nearby statement, add that separately under a different name, labelled "variant", with the difference stated in one plain sentence.
5. **A proof of the wrong thing is worse than no proof.** After proving each theorem, reread the clause it formalises and write, in `CORRESPONDENCE.md`, one or two plain sentences saying why the Lean statement says what the clause says. If you cannot write those sentences, the statement is wrong.
6. **Vocabulary.** In every prose document and every docstring, do not use "true", "false", "truth", "fact", "know" or "grounding", nor the retired terms of section 10 of `THEORY.md`. Say that an item *holds* or *fails* in a structure, that a structure *fits* a body, that an item is *derivable*, *excluded* or *independent*. Lean's own `True` and `False` in code are unaffected.
7. **Plain wording.** Short sentences. Every definition and theorem has a docstring in plain words that names its clause.
8. **Git.** Work on a branch named `lean-stage-one`, created from `main`. Commit after each numbered step of section 9. Push the branch. You MUST NOT push to `main`, force-push, rewrite history or open a pull request. The owner merges. Do not commit build output (`.lake/` is ignored).

## 4. Environment

- Lean 4 with Mathlib. Install the toolchain with `elan`. Create a `lake` project named `MeaningTheory` in `lean/`, with Mathlib as its only dependency. Use the current stable Lean release and the Mathlib release that matches it. Fetch Mathlib's prebuilt cache so that Mathlib is not compiled from source.
- Pin everything: commit `lean-toolchain`, `lakefile` and `lake-manifest.json`.
- `lake build` MUST succeed from a clean checkout with no warnings about `sorry`.
- If the toolchain or Mathlib cannot be installed or fetched, stop and report (section 11).
- Do not rely on any name of a Mathlib definition or lemma given from memory, in this file or by you. Look each one up in the installed Mathlib before using it.

## 5. How to build the definitions

Build two layers. The first is abstract and needs no language at all. The second is L1.

### 5.1 The abstract layer

Most of rulings 1 and 5 say nothing about what a record looks like. They speak only of structures, of what holds in them, and of sets of each. Write them at that level, once, so that they apply to L1 and to any later language.

A **frame** consists of: a type of structures; a type of records; a type of items; a relation "this record holds in this structure"; and a relation "this item holds in this structure". A **body** is a set of records. A **space** is a set of structures.

Define, for a frame:

| Notion | Definition in plain words | Clause |
|---|---|---|
| fits | a structure fits a body when every record of the body holds in it | 1.2 |
| agreeing | a body agrees in a space when some structure of the space fits it | 1.9 |
| derivable | the item holds in every structure of the space that fits the body | 1.3 |
| excluded | the item fails in every structure of the space that fits the body | 1.3 |
| independent | it holds in some structure of the space that fits the body, and fails in another | 1.3 |
| settled | derivable or excluded | 8.1 |
| narrower space | a space contained in another. An assumption is a narrower space | 1.5 |
| largest agreeing set | a subset of the body that agrees in the space, and that cannot be enlarged within the body without ceasing to agree | 1.9 |
| derivable, excluded, independent under conflict | derivable from every largest agreeing set; excluded from every one; neither | 1.9 |
| states | a record states an item when, in every structure, the item holds whenever the record does | 5.1 |
| recoding of frames | one-to-one correspondences between the records, the items and the structures of two frames, under which a record or an item holds in a structure exactly when its counterpart holds in the counterpart structure | 4.2 |
| symmetry of a body in a space | a recoding of a frame onto itself that maps the body onto itself and the space onto itself | 4.2, 5.2 |

Do not add to this table. If a theorem of section 7 seems to need a further notion, define it locally and say so in the report.

### 5.2 L1

Write L1 as `rung_one/SPEC.md` sections 5 and 6 give it, in the following uniform way.

- A **token** is an element token. Relation words are tokens (clause 7.1).
- A **term** is a token or a variable.
- An **atom** is one of: a belonging between two terms; a relation word applied to a list of terms; sameness of two terms.
- A **literal** is an atom or its denial.
- A **clause** is a finite list of literals. It reads: for every choice of members for its variables, at least one of its literals holds.
- A **record** is a clause, or a number record: at least n members belong to K, or at most n members belong to K.

Every record form of `rung_one/SPEC.md` section 5.2 is then one of these: R1, R2, R3 and R5 are clauses of one literal with no variable; `every K V O` is the clause "x does not belong to K, or V holds of x and O"; `no K V O` likewise; R7 is a clause; R6 is a number record. Prove, as small lemmas, that each form so written holds in a structure exactly as section 6.1 of that file says.

An **L1 structure** is: a non-empty type of members; the member each token stands for; a belonging relation between members; and, for each token used as a relation word, which lists of members stand in it. Two tokens may stand for the same member, and there may be members no token stands for (clauses 6.2 and 1.10).

Items are records. Which records count as items (clause 7.1) is a matter for the second stage and plays no part here.

Show that L1 is a frame. The **default space** is the set of all L1 structures (clause 1.5).

## 6. What to deliver

All inside `lean/`.

```
lean/
  SPEC.md                         this file; do not change it
  README.md                       how to install and build, in plain words
  lean-toolchain, lakefile, lake-manifest.json
  MeaningTheory.lean              root; imports everything except Open/
  MeaningTheory/
    Abstract/Status.lean          frames, fits, the three statuses
    Abstract/Change.lean          how statuses change as records or spaces change
    Abstract/Conflict.lean        largest agreeing sets
    Abstract/Limit.lean           the limit
    Abstract/Recoding.lean        recodings and symmetries of frames
    L1/Syntax.lean                tokens, terms, atoms, clauses, records
    L1/Semantics.lean             L1 structures, what holds, L1 as a frame
    L1/Recoding.lean              exchanging tokens
    L1/Symmetry.lean              symmetries of a body, whom "I" names, counterparts
    L1/Counting.lean              members not told apart, number
    Examples/                     decided cases, proved
    Open/                         statements not proved; not imported by the root
  REPORT.md
  CORRESPONDENCE.md
  QUESTIONS_FOR_OWNER.md
```

You may split or merge files if the development is clearer for it.

## 7. The statements to prove

Each is given in plain words, with the clause it comes from. Names are suggestions. "Required" statements are the purpose of this stage. "Attempt" statements are harder; try each for a bounded effort and, if it does not yield, leave it in `Open/` with what blocks it.

### 7.1 Statuses (ruling 1) — required

- **A1. One status and only one.** If a body agrees in a space, then for every item exactly one of derivable, excluded, independent holds.
- **A2. Without agreement the statuses collapse.** If a body does not agree in a space, every item is both derivable and excluded. (This is why clause 1.9 is needed. State it and prove it.)
- **A3. A stated item is derivable.** If a record of the body states an item, the item is derivable.

### 7.2 How statuses change (section "Consequences awaiting proof") — required

- **B1. While the records agree, what is settled stays settled.** If a body is contained in a larger body, an item derivable from the smaller is derivable from the larger, and an item excluded from the smaller is excluded from the larger. Hence, if the larger body still agrees, a settled item keeps its status, and only independent items can change.
- **B2. A narrower space settles more.** An item derivable in a space is derivable in every narrower space, and likewise for excluded. Hence, if the body still agrees in the narrower space, every settled item keeps its status.
- **B3. A new record can settle an open item.** If an item is independent and a record that states it is added, the item is derivable from the enlarged body.
- **B4. A status under an assumption lasts only while the records fit it.** Exhibit a small frame, a body, a narrower space and an item such that the item is derivable in the narrower space, the body agrees in it, and after one record is added the body agrees in the wider space but not in the narrower one. (An example, not a general theorem.)

### 7.3 Conflict (clause 1.9) — required

Work with finite bodies and non-empty spaces.

- **C1. Largest agreeing sets exist.** Every agreeing subset of a finite body is contained in a largest agreeing set of that body. In particular a finite body has at least one.
- **C2. With agreement, clause 1.9 is clause 1.3.** If a finite body agrees, its only largest agreeing set is itself, and the statuses under conflict coincide with the plain statuses.
- **C3. One status and only one, under conflict.** For a finite body and a non-empty space, exactly one of derivable, excluded, independent under conflict holds.
- **C4. Reopened, never reversed.** Let a finite body agree, and let it be contained in a larger finite body, which may be in conflict. An item derivable from the smaller is not excluded under conflict from the larger. An item excluded from the smaller is not derivable under conflict from the larger.
- **C5. What the conflict does not touch keeps its status.** If an item is derivable from the set of records that belong to every largest agreeing set, it is derivable under conflict.

### 7.4 The limit (ruling 5) — required

- **D1. Nothing independent can be obtained with a guarantee.** Let an item be independent of a body in a space. Then for every rule that assigns, to each body, an answer yes or no, there is a structure of the space that fits the body and in which the rule's answer for this body is wrong about the item: the answer is yes and the item fails, or the answer is no and the item holds.
- **D2. The same for a rule that may see only the body.** State D1 so that it is plain the rule's answer depends on nothing but the body. If your statement of D1 already makes that plain, say so and omit D2.

### 7.5 Recoding and symmetry, abstract — required

- **E1. Recoding preserves statuses.** Under a recoding of frames that maps one space onto another, an item is derivable, excluded or independent of a body exactly when its counterpart is so of the counterpart body.
- **E2. Recoding preserves largest agreeing sets and the statuses under conflict.**
- **E3. A symmetry preserves statuses.** If a symmetry of a body in a space maps one item to another, the two items have the same status.

### 7.6 L1 — required

- **F1. L1 is a frame**, and each record form of `rung_one/SPEC.md` section 5.2 holds in a structure as its section 6.1 says.
- **F2. Exchanging tokens is a recoding.** A one-to-one exchange of tokens gives a recoding of the L1 frame onto itself that maps the default space onto itself. Hence, by E1, statuses in the default space are unchanged by recoding (clause 4.2, first sentence).
- **F3. A symmetry of a body in the sense of tokens is a symmetry in the sense of frames.** If a one-to-one exchange of tokens maps the records of a body onto themselves, it is a symmetry of that body in the default space. If it also maps the records of a named assumption onto themselves, it is a symmetry in the assumed space.
- **F4. Whom "I" names (clause 5.2, second sentence).** Let a symmetry of a body leave the token `I` in place and exchange the tokens `a` and `b`. Then "`I` is the same as `a`" and "`I` is the same as `b`" have the same status. If moreover "`a` is the same as `b`" is not derivable, then "`I` is the same as `a`" is not derivable.
- **F5. Counterparts (clause 4.2, second sentence).** Let a body and a recoding of it be given, and let a symmetry of the body move the token `a`. Then there are two one-to-one exchanges of tokens, each carrying the records of the body onto the records of the recoded body, that send `a` to different tokens. So the counterpart of `a` is not fixed.

### 7.7 Counting (ruling 6) — attempt

Call a record **plain** if it is a clause with no sameness atom. Number records are not plain.

- **G1. The core lemma.** Let a map from the members of one L1 structure onto the members of another carry what each token stands for to what it stands for, and let belonging and every relation hold of members exactly when they hold of their images. Then every plain record holds in the first structure exactly when it holds in the second.
- **G2. Copies change nothing plain.** From any L1 structure and any of its members, build the structure with one further member that stands in exactly the relations the chosen member stands in. Every plain record holds in the one exactly when it holds in the other.
- **G3. Plain records do not bound number from above** (clause 6.3). If a body of plain records agrees in the default space and, in some structure that fits it, some member belongs to what `K` stands for, then for every n the item "at most n members belong to `K`" is not derivable.
- **G4. Merging.** State and prove the converse construction: merging members that no relation tells apart gives a structure in which every plain record holds exactly as before.
- **G5. Plain records do not tell two tokens apart unless a relation does.** Find the correct statement of the second half of clause 6.3 for "at least" and prove it. If you cannot find a statement you can defend in `CORRESPONDENCE.md`, put the question to the owner instead.

### 7.8 Decided cases — required

Prove these as examples, each by exhibiting the structures needed. The bodies are those of `rung_one/SPEC.md` section 9.

- **H1. `luna`.** "Luna barks" is independent. "Every dog barks" is independent. "At least 1 member belongs to dog" is derivable. "At least 2 members belong to dog" is independent.
- **H2. `two_gods`.** "`g1` is the same as `g2`" is excluded. "`I` is the same as `g1`" and "`I` is the same as `g2`" are both independent. The exchange of `g1` with `g2` and `m1` with `m2` is a symmetry of the body.
- **H3. `ana_ben_stated`.** "`I` is the same as `Ana`" is derivable.
- **H4. `genoveva`** (attempt). With the three records of the decided table and the anchor, the body agrees. With the two further records of `rung_one/SPEC.md` section 9.1, it does not; list its largest agreeing sets and prove the four statuses of that section.

### 7.9 Not in this stage

Possibility, witnesses, what a span says, load, saying the same, the threshold, worlds as reported to a reader, joining two bodies, anchors as a count, and the second sentence of clause 1.5 ("the records can refute an assumption and can never confirm it"). For the last, write in `QUESTIONS_FOR_OWNER.md` the most faithful exact statement you can find and what stands in its way, but do not try to prove it.

## 8. The documents

**`REPORT.md`**, in this order, in plain words:

1. One paragraph: what was done, the versions of Lean and Mathlib, and that `lake build` succeeds.
2. **The table.** One row per statement of section 7: its label; the clause; the Lean name and file; and one of *proved*, *stated* (in `Open/`, unproved) or *not attempted*. For each proved statement, the output of `#print axioms`.
3. **The final Lean statement of each theorem**, copied verbatim from the source, so that the owner can read every statement without opening the code.
4. **Variants**: every statement proved in a form different from section 7, with the difference in one plain sentence each.
5. **What blocks each unproved statement.**
6. **What the work showed about the clauses**: any place where a clause, written exactly, turned out to say more or less than its words suggest.
7. **For the second stage**: definitions and lemmas that will be reused, and anything rung one should be asked to check.

**`CORRESPONDENCE.md`**: for every definition and theorem, the clause's own words, the Lean name, and one or two plain sentences saying why the one says what the other says.

**`QUESTIONS_FOR_OWNER.md`**: each question in one or two plain sentences, with the options you can see and what each would change. If there are none, say so in one line.

## 9. Order of work

1. Read the files of section 2. Create the branch. Install the toolchain. Create the project. Check that an empty project with Mathlib builds.
2. The abstract layer: section 5.1, then A1 to A3.
3. B1 to B4.
4. C1 to C5.
5. D1, D2.
6. E1 to E3.
7. L1: section 5.2, then F1.
8. F2 to F5.
9. H1 to H3.
10. G1 to G5, then H4, as far as they go.
11. The three documents. Final commit and push.

After each step run `lake build`. Do not begin a step while the build fails.

## 10. Bounded effort

For each "attempt" statement, stop after a serious try that has not converged: when you have a clear account of what blocks it, write that account and move on. Do not let one statement consume the stage. The "required" statements come first and MUST all be either proved or reported under section 11.

## 11. When something does not work

- **A required statement cannot be proved as given.** First suspect your definitions: compare them again with section 5 and with the clauses. If the statement as given is not provable because it does not hold, that is a finding of the first importance. Write, in the report and at the head of `QUESTIONS_FOR_OWNER.md`, the smallest example in which it fails, in plain words. Leave the statement in `Open/` exactly as given. Do not repair it.
- **A clause cannot be written in Lean without a choice it does not make.** Write the choice and its options in `QUESTIONS_FOR_OWNER.md`. If the work cannot go on without it, take the option closest to the words of the clause, mark every definition and theorem that depends on it with a comment that says so, and list them in the report.
- **Stop altogether, and report, if:** the toolchain or Mathlib cannot be installed; `lake build` cannot be made to succeed; or any step would require writing outside `lean/`.

## 12. Done means

- `lake build` succeeds from a clean checkout.
- No `sorry`, `admit`, new `axiom`, `unsafe` or `native_decide` in anything the root imports.
- Every required statement of section 7 is proved, or is reported under section 11.
- The three documents exist and follow section 8.
- Nothing outside `lean/` has changed: `git diff --stat main -- . ':!lean'` prints nothing.
- The branch `lean-stage-one` is pushed.

Then stop. Do not begin the second stage.
