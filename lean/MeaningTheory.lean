/-
Root of the project. It imports every file except those in `MeaningTheory/Open/`.

The abstract layer comes first: it speaks only of structures, records, items
and what holds. L1 comes second, then the decided cases.
-/
import MeaningTheory.Abstract.Status
import MeaningTheory.Abstract.Change
import MeaningTheory.Abstract.Conflict
import MeaningTheory.Abstract.Limit
import MeaningTheory.Abstract.Recoding
import MeaningTheory.L1.Syntax
import MeaningTheory.L1.Semantics
import MeaningTheory.L1.Recoding
import MeaningTheory.L1.Symmetry
import MeaningTheory.L1.Counting
import MeaningTheory.Examples.Luna
import MeaningTheory.Examples.TwoGods
import MeaningTheory.Examples.AnaBen
import MeaningTheory.Examples.Genoveva
import MeaningTheory.Examples.Assumption
import MeaningTheory.Examples.Number
import MeaningTheory.Examples.RelationWords
