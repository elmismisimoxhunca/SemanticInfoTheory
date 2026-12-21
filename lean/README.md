# Lean, first stage: how to install and build

This folder holds the first stage of the proofs for the theory in `../THEORY.md`. The brief is `SPEC.md`. What was done is in `REPORT.md`.

Everything here is checked by Lean 4 with Mathlib. No statement is left unproved.

## What you need

- `elan`, the installer for Lean. See <https://lean-lang.org/install/>.
- `git`.
- Free disk: about 3.5 GB for Lean itself. For Mathlib, about 1.5 GB with the second command of step 2, and several GB more with the first.

The versions are pinned by three files in this folder. Do not edit them.

| File | What it pins |
|---|---|
| `lean-toolchain` | Lean 4, release `v4.37.1` |
| `lakefile.toml` | Mathlib, tag `v4.37.1`, as the only dependency |
| `lake-manifest.json` | the exact commit of Mathlib and of the packages Mathlib itself needs |

## How to build

Run these from this folder, `lean/`.

1. Fetch the dependencies. Lean is installed by `elan` at this step if it is missing.

   ```
   MATHLIB_NO_CACHE_ON_UPDATE=1 lake update
   ```

   The variable stops `lake` from downloading the whole of Mathlib's prebuilt files at once. Step 2 does that.

2. Fetch Mathlib's prebuilt files, so that Mathlib is not compiled from source. Either all of them:

   ```
   lake exe cache get
   ```

   or only the part this project uses, which is far smaller:

   ```
   lake exe cache get Mathlib.Data.Finset.Card Mathlib.Data.Finset.Image Mathlib.Data.List.Basic Mathlib.Data.List.Forall2 Mathlib.Data.Quot Mathlib.Data.Set.Finite.Powerset Mathlib.Data.Set.Insert Mathlib.Data.Sum.Basic Mathlib.Logic.Equiv.Defs Mathlib.Logic.Equiv.Set Mathlib.Logic.Function.Basic Mathlib.Order.Preorder.Finite Mathlib.Tactic.Push Mathlib.Tactic.Tauto
   ```

3. Build.

   ```
   lake build
   ```

   It ends with `Build completed successfully`. It prints no warning.

4. Optional: print what each theorem rests on.

   ```
   lake env lean Audit/PrintAxioms.lean
   ```

   Only `propext`, `Classical.choice` and `Quot.sound` appear. They are the three standard principles of Lean with Mathlib. The output of the last run is kept in `Audit/print_axioms_output.txt`.

`lake update` does not change `lake-manifest.json` as long as `lakefile.toml` is unchanged. If you would rather not run it, `lake build` alone also fetches the pinned dependencies, but it then compiles Mathlib from source unless step 2 has been run first.

## What is where

```
SPEC.md                       the brief
README.md                     this file
REPORT.md                     what was done, statement by statement
CORRESPONDENCE.md             each definition and theorem beside its clause
QUESTIONS_FOR_OWNER.md        what the owner is asked to decide
ANALYSIS.md                   what the proofs mean for the theory, as the assistant reads them
lean-toolchain, lakefile.toml, lake-manifest.json
MeaningTheory.lean            root; imports everything except Open/
MeaningTheory/
  Abstract/Status.lean        frames, fits, agreement, the three statuses (A1 to A3)
  Abstract/Change.lean        how statuses change (B1 to B4)
  Abstract/Conflict.lean      largest agreeing sets (C1 to C5)
  Abstract/Limit.lean         the limit (D1)
  Abstract/Recoding.lean      recodings and symmetries of frames (E1 to E3)
  L1/Syntax.lean              tokens, terms, atoms, literals, records
  L1/Semantics.lean           L1 structures, what holds, L1 as a frame (F1)
  L1/Recoding.lean            exchanging tokens (F2)
  L1/Symmetry.lean            symmetries of a body, whom "I" names, counterparts (F3 to F5)
  L1/Counting.lean            members not told apart, number (G1 to G5)
  Examples/Luna.lean          decided case H1
  Examples/TwoGods.lean       decided case H2
  Examples/AnaBen.lean        decided case H3
  Examples/Genoveva.lean      decided case H4
  Examples/Assumption.lean    B4 once more, in L1
  Examples/Number.lean        a rule with sameness that bounds a number
  Examples/RelationWords.lean two relation words that stand for one member
  Open/                       statements not proved; none at the end of this stage
Audit/PrintAxioms.lean        prints what each theorem rests on
Audit/print_axioms_output.txt its output
```

## A note on the project file

Mathlib is written for Lean's module system. This project uses plain files. `lakefile.toml` turns on the option `allowNonModules`, which Lake provides for that case. Without it the build still succeeds but prints a notice for each file.
