# Lean, corrections to the first stage: complete instructions for doing them unattended

Written 25 December 2026 by the assistant at the owner's request, and corrected the same day after a pass for errors and the adoption of ruling 12. This document is the complete brief for correcting the first stage of the proofs. Follow it exactly. Where it says MUST, there is no discretion. Where something here is impossible or ambiguous, do what section 9 says. Never improvise a ruling, and never weaken a statement silently.

You are an AI agent working alone in this repository. You have no memory of the conversations in which the theory was decided. Everything you need is in this file and in the files it tells you to read.

This work needs the Lean toolchain and Mathlib's cache. It is run on a computer where the first stage builds, not in a session that cannot reach them.

---

## 1. What this is

The first stage of the proofs is in `lean/`, written to `lean/SPEC.md`. Since it was done, the owner has adopted rulings 10 and 11, and seven corollaries have been entered in `meaning_theory/RULINGS.md`. The definition of an L1 structure that `lean/SPEC.md` gave was wrong in one point, and it lacks time and place.

This brief corrects the definitions, proves everything again on the corrected ones, and adds what rulings 10 and 11 make provable now. There are four parts.

| Part | What | Source |
|---|---|---|
| 1 | Occurrences go with the member a relation word stands for, not with the word | Corollary 2 |
| 2 | Occurrences have a time and a place; records may leave them out; records about an element they do not name | Ruling 11; corollary 1 |
| 3 | Everything in `L1/` and `Examples/` proved again on the corrected definitions | |
| 4 | Pointing, in the abstract layer, and new decided cases | Rulings 10 and 11 |

Ruling 12 (the mesh) bears on L1 only in one way. L1 has no words that move the knot, so a body of L1 stands at one knot, and the tokens `I`, `here` and `now` stand for its speaker, place and time, as they do now. Nothing else of ruling 12 is in this work.

The program of rung one is being corrected at the same time, to `rung_one/CORRECTIONS.md`. **Your corrected definitions MUST say the same thing as section 4 of that file.** The program and the proofs are two writings of one set of definitions.

## 2. Read these first, in this order

1. `THEORY.md`, whole.
2. `meaning_theory/RULINGS.md`, whole. Read with particular care rulings 10 and 11 and the section "Corollaries".
3. `lean/SPEC.md`, whole. It still governs everything this file does not change.
4. `lean/REPORT.md`, `lean/CORRESPONDENCE.md`, `lean/QUESTIONS_FOR_OWNER.md` and `lean/ANALYSIS.md`.
5. `rung_one/CORRECTIONS.md`, sections 4 and 7.4.

## 3. Hard rules

All the hard rules of section 3 of `lean/SPEC.md` hold, with these changes.

1. **The branch.** Create a branch named `lean-corrections` from `origin/main`. Push it. Never push to `main`, never force-push, never rewrite history, never open a pull request. The owner merges.
2. **Write only inside `lean/`.** Do not change `lean/SPEC.md` or this file.
3. **Do not change the abstract layer's existing files**: `Abstract/Status.lean`, `Change.lean`, `Conflict.lean`, `Limit.lean` and `Recoding.lean`. They speak of no language, and nothing here touches them. Part 4 adds a new file beside them.
4. **Keep the toolchain and Mathlib pinned** as the first stage left them. Do not update either.
5. **No `sorry`, no new axioms**, as before. Run `#print axioms` for every theorem named in section 6 and record the output.
6. **A theorem of the first stage that no longer holds** on the corrected definitions is a finding. Section 9 says what to do. Never drop it silently.

## 4. The corrected definitions

### 4.1 Structures

An L1 structure consists of:

- a non-empty type of members;
- the member each token stands for (relation words included, as before);
- a belonging relation between members;
- **`occurs : Member → List Member → Option Member → Option Member → Prop`**. `occurs v l t p` says that `l` occurs as the participants of the member `v`, with the time `t` and the place `p`, each of which may be `none`. An occurrence need not have a time or a place: giving every occurrence one would be a law that no record states (clause 11.2).

This replaces `rel : T → List Member → Prop`. The first argument is now a member, not a token. That is choice L1-c of the first stage's report, reversed by corollary 2.

### 4.2 Atoms and records

- **The relation atom** becomes `rel : T → List (Term T) → Option (Term T) → Option (Term T) → Atom T`: a relation word, its participants, and a time and a place, each of which may be absent.
- **It holds**, under a choice of members for the variables, when there are `t p : Option Member` such that `occurs (standsFor V) (the participants' members) t p` holds, with `t = some m` where `m` is the time's member if a time is given, and likewise for `p`. With no time given, `t` may be anything, `none` included.
- **Belonging and sameness atoms** are unchanged.
- **A new record form**, `some : List (Literal T) → Record T`, holds when there is a choice of members for the variables under which every literal holds. This is R8 of `rung_one/CORRECTIONS.md`. Clauses still read their variables as "for every member".

Write the record forms of R2, R3 and R4 with no time and no place as before. Add forms with a time, a place or both.

### 4.3 Recoding

`Atom.map` carries the relation word, the participants, the time and the place. The recoding of a structure re-indexes only `standsFor`; the members and `occurs` are unchanged.

## 5. What is to be proved again (part 3)

Every theorem in `L1/` and `Examples/` of the first stage MUST be proved again on the corrected definitions, under its old name and with its old statement, adapted only as the new definitions require.

**F1 to F5.** As before. F1 now includes the reading of each new form.

**G1 to G5.** Restate the hypothesis on relations in G1 as: for all `v l t p`, `occurs v l t p` holds in the first structure exactly when `occurs (f v) (l.map f) (t.map f) (p.map f)` holds in the second. Restate "not told apart" (G4, G5) to cover the relation member, the participants, the time and the place. A record is still plain if it is a clause with no sameness atom.

- Proving G1 to G5 for plain clauses is required.
- Extending "plain" to records of the form `some` with no sameness atom is to be attempted.

**H1 to H4.** As before. The structures exhibited must be rebuilt with `occurs`.

**`same_relation_words_need_not_share_occurrences`** no longer holds, and MUST NOT be kept under that name. Replace it with **K1** of section 6.1, and record the replacement in the report.

## 6. New statements (parts 1, 2 and 4)

Statements marked "required" are the purpose of this work. Statements marked "attempt" get a bounded effort, as section 10 of `lean/SPEC.md` says.

### 6.1 Corollary 2 — required

- **K1.** From "`bit` is the same as `chomped`" and "Rex bit Bill", "Rex chomped Bill" is derivable.
- **K2.** In every structure, if two tokens stand for the same member, a relation atom with the one holds exactly when the same atom with the other holds.
- **K3.** From "Rex barks" and "not Rex bites", "`barks` is the same as `bites`" is excluded.
- **K4.** From "Rex bit Bill" alone, "Rex chomped Bill" is independent.

### 6.2 Ruling 11 — required

- **T1. What holds with a participant holds also without it** (clause 11.3). If a relation atom with a time, a place or both holds, the same atom with either or both left out holds.
- **T2. A denial with no time excludes every time.** If `not S V O …` (no time, no place) holds, then for every time and place the atom with them fails.
- **T2b. A time is not supplied.** From the record "Rex bit Bill" and the rule "for every `t`, not Rex bit Bill at `t`", the body agrees: an occurrence with no time fits both.
- **T3. The two gods stay two.** H2's statements hold on the corrected definitions. This is H2 proved again; name it in the report as T3 as well.
- **T4. The door.** The body of the two R8 records "some `t` before now, door open at `t`" and "some `t` before now, not door open at `t`" agrees. The body "door open", "not door open" does not agree.
- **T5. Tuesday.** From "Rex bit Bill at tuesday":
  - "Rex bit Bill" is derivable;
  - "Rex bit Bill at monday" is independent;
  - "not Rex bit Bill" is excluded.

### 6.3 Pointing (ruling 10) — required, in a new file `Abstract/Pointing.lean`

Define, for a frame, a space `S`, a body `B` and a set `P` of records pointed at:

| Notion | Definition |
|---|---|
| a selected world | a largest agreeing set of `B` that contains `P` |
| derivable under pointing | derivable from every selected world |
| excluded under pointing | excluded from every selected world |
| independent under pointing | neither |

Prove, for finite bodies and non-empty spaces:

- **P1.** If `P ⊆ B` and `B` agrees, `B` is the only selected world, and the statuses under pointing are the plain statuses.
- **P2.** If some world is selected, an item derivable under conflict is derivable under pointing, and an item excluded under conflict is excluded under pointing. So pointing never unsettles or reverses what is settled over all the worlds.
- **P3.** If some world is selected and a record of `P` states an item, the item is derivable under pointing.
- **P4.** If `P ⊆ B` and `P` does not agree, no world is selected.

### 6.4 Pointing — attempt

- **P5.** Let `P ⊆ B`, with `P` agreeing in `S`. Write `S_P` for the structures of `S` that fit `P`. Then the selected worlds are exactly the largest agreeing sets of `B` in `S_P`, and the statuses under pointing are the statuses under conflict in `S_P`. This is the sentence of ruling 10 that pointing does the same work as holding the pointed records fixed.
- **P6. Genoveva** (in `Examples/Genoveva.lean`, using H4). The four rows of ruling 10's table on the body with its two further records:
  - pointing at the novel's sighting selects four worlds, and the sighting is derivable;
  - the same for the astronomers' sighting;
  - pointing at the rule of one year and the record that the years are two selects three worlds; the record on the years is derivable, and the two sightings and the anchor are independent;
  - pointing at all five selects no world.

### 6.5 Not in this work

Possibility, what a span says, load, the threshold, and the statements of corollary 6 (R1, R2, N1 to N3). Those belong to the second stage, which is to be written after this work and the corrected rung one have run.

## 7. The documents

**`CORRECTIONS_REPORT.md`**, new, in plain words:

1. One paragraph: what was done, the versions, and that `lake build` succeeds.
2. **The table.** One row for every theorem of the first stage and every statement of section 6: its label, the Lean name and file, and one of *proved again*, *proved*, *replaced* (with what), *stated* (in `Open/`, unproved) or *not attempted*. For each proved statement, the output of `#print axioms`.
3. **The final Lean statement** of every new or changed definition and theorem, copied verbatim.
4. **What changed in the statements**, one plain sentence each, and why.
5. **What blocks each unproved statement.**
6. **What the work showed about the clauses**, as in section 8 of `lean/SPEC.md`.

**`CORRESPONDENCE.md`.** Add a section headed "Corrections, 25 December 2026", with an entry for every new or changed definition and theorem: the clause's own words, the Lean name, and one or two plain sentences on why the one says what the other says.

**`QUESTIONS_FOR_OWNER.md`.** Add a section with that heading. Mark question 7 as answered by corollary 2, and question 1 as answered by corollary 6. Do not delete the questions.

**`REPORT.md`.** Add one line at its head: "Superseded where `CORRECTIONS_REPORT.md` says otherwise."

## 8. Order of work

1. Read the files of section 2. Create the branch. Check that the first stage builds as it stands.
2. The corrected definitions of section 4, with F1.
3. Recoding and symmetry: F2 to F5.
4. K1 to K4, T1 and T2.
5. H1 to H3, then T3 to T5.
6. G1 to G5, then the extension to `some` records, as far as it goes.
7. H4.
8. `Abstract/Pointing.lean`: P1 to P4, then P5 and P6, as far as they go.
9. The documents. Final commit and push.

Commit after each step. After each step run `lake build`. Do not begin a step while the build fails.

## 9. When something does not work

As section 11 of `lean/SPEC.md` says, with one addition.

**If a theorem of the first stage does not hold on the corrected definitions:**

1. Leave its old statement in `Open/` under its old name.
2. Write the smallest example in which it fails, in plain words, at the head of `CORRECTIONS_REPORT.md` and of `QUESTIONS_FOR_OWNER.md`.
3. If a nearby statement holds, prove it separately under a new name, labelled "variant", with the difference stated in one plain sentence.

**Stop altogether, and report, if** the toolchain or Mathlib of the first stage cannot be used, `lake build` cannot be made to succeed, or any step would require writing outside `lean/`.

## 10. Done means

- `lake build` succeeds from a clean checkout.
- No `sorry`, `admit`, new `axiom`, `unsafe` or `native_decide` in anything the root imports.
- Every theorem of the first stage is proved again, replaced as section 5 says, or reported under section 9.
- Every required statement of section 6 is proved, or reported under section 9.
- The documents of section 7 exist.
- Nothing outside `lean/` has changed: `git diff --stat origin/main -- . ':!lean'` prints nothing.
- The branch `lean-corrections` is pushed.

Then stop. Do not begin the second stage.
