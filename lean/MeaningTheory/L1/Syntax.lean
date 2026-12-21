/-
L1, part one: tokens, terms, atoms, literals, clauses and records.

Sources: `rung_one/SPEC.md`, section 5; `lean/SPEC.md`, section 5.2;
`meaning_theory/RULINGS.md`, clauses 7.1 and 9.3.

The tokens are the elements of a type `T`, given once and for all. By clause
7.1 kinds, names and relation words are all tokens. Variables are numbered.
-/
import Mathlib.Logic.Equiv.Defs
import Mathlib.Data.List.Basic

namespace MeaningTheory

namespace L1

/-- A **term** is a token or a variable (`lean/SPEC.md`, section 5.2). -/
inductive Term (T : Type) : Type
  /-- An element token. -/
  | tok : T → Term T
  /-- A variable, read as "for every member". Variables are numbered. -/
  | var : ℕ → Term T
  deriving DecidableEq

/-- An **atom** is one of: a belonging between two terms; a relation word
applied to a list of terms; sameness of two terms. -/
inductive Atom (T : Type) : Type
  /-- `belongs x k`: `x` belongs to `k`. -/
  | belongs : Term T → Term T → Atom T
  /-- `rel V args`: the relation word `V` holds of the terms `args`, in order. -/
  | rel : T → List (Term T) → Atom T
  /-- `same x y`: `x` is the same as `y`. -/
  | same : Term T → Term T → Atom T
  deriving DecidableEq

/-- A **literal** is an atom or its denial. -/
inductive Literal (T : Type) : Type
  /-- The atom itself. -/
  | atom : Atom T → Literal T
  /-- The denial of the atom. -/
  | denial : Atom T → Literal T
  deriving DecidableEq

/-- A **record** is a clause, or a number record. A clause is a finite list of
literals; it reads: for every choice of members for its variables, at least
one of its literals holds. A number record says that at least `n`, or at most
`n`, members belong to `K`. -/
inductive Record (T : Type) : Type
  /-- A clause: a finite list of literals. -/
  | clause : List (Literal T) → Record T
  /-- `atLeast n K`: there are at least `n` `K`. -/
  | atLeast : ℕ → T → Record T
  /-- `atMost n K`: there are at most `n` `K`. -/
  | atMost : ℕ → T → Record T
  deriving DecidableEq

variable {T T' T'' : Type}

/-- The opposite literal: the denial of an atom, or the atom of a denial. -/
def Literal.negate : Literal T → Literal T
  | .atom a => .denial a
  | .denial a => .atom a

/-! ### The record forms of `rung_one/SPEC.md`, section 5.2

Each form is written as a clause or a number record, as `lean/SPEC.md`,
section 5.2, prescribes. Forms R1, R2, R3 and R5 are clauses of one literal
with no variable. Form R4 is a clause of two literals in one variable. Form R6
is a number record: the constructors `Record.atLeast` and `Record.atMost`.
Form R7 is a clause. -/

namespace Record

/-- **R1.** `X belongs to K .` -/
def belongs (X K : T) : Record T :=
  .clause [.atom (.belongs (.tok X) (.tok K))]

/-- **R2.** `S V O ... .` The relation word `V` among the participants `ps`,
in order. With one participant: `Rex barks .` -/
def occurs (V : T) (ps : List T) : Record T :=
  .clause [.atom (.rel V (ps.map .tok))]

/-- **R3**, for a belonging. `not X belongs to K .` -/
def notBelongs (X K : T) : Record T :=
  .clause [.denial (.belongs (.tok X) (.tok K))]

/-- **R3**, for an occurrence. `not S V O ... .` -/
def notOccurs (V : T) (ps : List T) : Record T :=
  .clause [.denial (.rel V (ps.map .tok))]

/-- **R4.** `every K V O ... .` The clause "x does not belong to K, or V holds
of x and O". -/
def everyOccurs (K V : T) (os : List T) : Record T :=
  .clause [.denial (.belongs (.var 0) (.tok K)), .atom (.rel V (.var 0 :: os.map .tok))]

/-- **R4.** `every K belongs to J .` -/
def everyBelongs (K J : T) : Record T :=
  .clause [.denial (.belongs (.var 0) (.tok K)), .atom (.belongs (.var 0) (.tok J))]

/-- **R4.** `no K V O ... .` -/
def noOccurs (K V : T) (os : List T) : Record T :=
  .clause [.denial (.belongs (.var 0) (.tok K)), .denial (.rel V (.var 0 :: os.map .tok))]

/-- **R4.** `no K belongs to J .` -/
def noBelongs (K J : T) : Record T :=
  .clause [.denial (.belongs (.var 0) (.tok K)), .denial (.belongs (.var 0) (.tok J))]

/-- **R5.** `X is the same as Y .` -/
def same (X Y : T) : Record T :=
  .clause [.atom (.same (.tok X) (.tok Y))]

/-- **R5.** `X is not the same as Y .` -/
def notSame (X Y : T) : Record T :=
  .clause [.denial (.same (.tok X) (.tok Y))]

/-- **R7.** `if A and A ... then H or H ... .` Each condition and each
conclusion is a literal that may contain variables. As a clause: the opposite
of each condition, then the conclusions. -/
def rule (conditions conclusions : List (Literal T)) : Record T :=
  .clause (conditions.map Literal.negate ++ conclusions)

/-- **R7.** `if A and A ... then never .` The conditions cannot hold together. -/
def never (conditions : List (Literal T)) : Record T :=
  rule conditions []

end Record

/-! ### Exchanging tokens

`map f` replaces each token `t` by `f t` and leaves variables as they are. -/

/-- Replace each token of a term. -/
def Term.map (f : T → T') : Term T → Term T'
  | .tok t => .tok (f t)
  | .var n => .var n

/-- Replace each token of an atom, the relation word included. -/
def Atom.map (f : T → T') : Atom T → Atom T'
  | .belongs x k => .belongs (x.map f) (k.map f)
  | .rel V args => .rel (f V) (args.map (Term.map f))
  | .same x y => .same (x.map f) (y.map f)

/-- Replace each token of a literal. -/
def Literal.map (f : T → T') : Literal T → Literal T'
  | .atom a => .atom (a.map f)
  | .denial a => .denial (a.map f)

/-- Replace each token of a record. -/
def Record.map (f : T → T') : Record T → Record T'
  | .clause c => .clause (c.map (Literal.map f))
  | .atLeast n K => .atLeast n (f K)
  | .atMost n K => .atMost n (f K)

/-- Replacing each token by itself changes no term. -/
@[simp] theorem Term.map_id (x : Term T) : x.map id = x := by
  cases x <;> rfl

/-- Replacing tokens twice in a term is replacing them once by the combined
replacement. -/
@[simp] theorem Term.map_map (g : T' → T'') (f : T → T') (x : Term T) :
    (x.map f).map g = x.map (g ∘ f) := by
  cases x <;> rfl

/-- The same as `Term.map_id`, said of the replacement as a whole. -/
@[simp] theorem Term.map_id_fun : Term.map (id : T → T) = id :=
  funext Term.map_id

/-- Replacing each token by itself changes no atom. -/
@[simp] theorem Atom.map_id (a : Atom T) : a.map id = a := by
  cases a <;> simp [Atom.map]

/-- Replacing tokens twice in an atom is replacing them once by the combined
replacement. -/
@[simp] theorem Atom.map_map (g : T' → T'') (f : T → T') (a : Atom T) :
    (a.map f).map g = a.map (g ∘ f) := by
  cases a <;> simp [Atom.map]

/-- Replacing each token by itself changes no literal. -/
@[simp] theorem Literal.map_id (l : Literal T) : l.map id = l := by
  cases l <;> simp [Literal.map]

/-- Replacing tokens twice in a literal is replacing them once by the combined
replacement. -/
@[simp] theorem Literal.map_map (g : T' → T'') (f : T → T') (l : Literal T) :
    (l.map f).map g = l.map (g ∘ f) := by
  cases l <;> simp [Literal.map]

/-- The same as `Literal.map_id`, said of the replacement as a whole. -/
@[simp] theorem Literal.map_id_fun : Literal.map (id : T → T) = id :=
  funext Literal.map_id

/-- Replacing each token by itself changes no record. -/
@[simp] theorem Record.map_id (r : Record T) : r.map id = r := by
  cases r <;> simp [Record.map]

/-- Replacing tokens twice in a record is replacing them once by the combined
replacement. -/
@[simp] theorem Record.map_map (g : T' → T'') (f : T → T') (r : Record T) :
    (r.map f).map g = r.map (g ∘ f) := by
  cases r <;> simp [Record.map]

/-- Replacing tokens and taking the opposite literal can be done in either order. -/
@[simp] theorem Literal.map_negate (f : T → T') (l : Literal T) :
    l.negate.map f = (l.map f).negate := by
  cases l <;> rfl

/-! How `map` acts on each record form. -/

namespace Record

/-- Replacing tokens in a record of form R1 gives the record of form R1 on the
new tokens. -/
@[simp] theorem map_belongs (f : T → T') (X K : T) :
    (belongs X K).map f = belongs (f X) (f K) := rfl

/-- Replacing tokens in a record of form R2 gives the record of form R2 on the
new tokens. -/
@[simp] theorem map_occurs (f : T → T') (V : T) (ps : List T) :
    (occurs V ps).map f = occurs (f V) (ps.map f) := by
  simp [occurs, Record.map, Literal.map, Atom.map, Term.map]

/-- Replacing tokens in a denied belonging (form R3) gives the denied belonging on
the new tokens. -/
@[simp] theorem map_notBelongs (f : T → T') (X K : T) :
    (notBelongs X K).map f = notBelongs (f X) (f K) := rfl

/-- Replacing tokens in a denied occurrence (form R3) gives the denied occurrence
on the new tokens. -/
@[simp] theorem map_notOccurs (f : T → T') (V : T) (ps : List T) :
    (notOccurs V ps).map f = notOccurs (f V) (ps.map f) := by
  simp [notOccurs, Record.map, Literal.map, Atom.map, Term.map]

/-- Replacing tokens in `every K V O ... .` (form R4) gives the same form on the
new tokens. -/
@[simp] theorem map_everyOccurs (f : T → T') (K V : T) (os : List T) :
    (everyOccurs K V os).map f = everyOccurs (f K) (f V) (os.map f) := by
  simp [everyOccurs, Record.map, Literal.map, Atom.map, Term.map]

/-- Replacing tokens in `every K belongs to J .` (form R4) gives the same form on
the new tokens. -/
@[simp] theorem map_everyBelongs (f : T → T') (K J : T) :
    (everyBelongs K J).map f = everyBelongs (f K) (f J) := rfl

/-- Replacing tokens in `no K V O ... .` (form R4) gives the same form on the new
tokens. -/
@[simp] theorem map_noOccurs (f : T → T') (K V : T) (os : List T) :
    (noOccurs K V os).map f = noOccurs (f K) (f V) (os.map f) := by
  simp [noOccurs, Record.map, Literal.map, Atom.map, Term.map]

/-- Replacing tokens in `no K belongs to J .` (form R4) gives the same form on the
new tokens. -/
@[simp] theorem map_noBelongs (f : T → T') (K J : T) :
    (noBelongs K J).map f = noBelongs (f K) (f J) := rfl

/-- Replacing tokens in a sameness record (form R5) gives the sameness record on
the new tokens. -/
@[simp] theorem map_same (f : T → T') (X Y : T) :
    (same X Y).map f = same (f X) (f Y) := rfl

/-- Replacing tokens in a denied sameness (form R5) gives the denied sameness on
the new tokens. -/
@[simp] theorem map_notSame (f : T → T') (X Y : T) :
    (notSame X Y).map f = notSame (f X) (f Y) := rfl

/-- Replacing tokens in "at least `n` `K`" (form R6) replaces `K` and keeps `n`. -/
@[simp] theorem map_atLeast (f : T → T') (n : ℕ) (K : T) :
    (atLeast n K).map f = atLeast n (f K) := rfl

/-- Replacing tokens in "at most `n` `K`" (form R6) replaces `K` and keeps `n`. -/
@[simp] theorem map_atMost (f : T → T') (n : ℕ) (K : T) :
    (atMost n K).map f = atMost n (f K) := rfl

/-- Replacing tokens in a rule (form R7) gives the rule on the replaced
conditions and conclusions. -/
@[simp] theorem map_rule (f : T → T') (conditions conclusions : List (Literal T)) :
    (rule conditions conclusions).map f =
      rule (conditions.map (Literal.map f)) (conclusions.map (Literal.map f)) := by
  simp [rule, Record.map, Function.comp_def]

/-- Replacing tokens in a rule with `never` (form R7) gives the same form on the
replaced conditions. -/
@[simp] theorem map_never (f : T → T') (conditions : List (Literal T)) :
    (never conditions).map f = never (conditions.map (Literal.map f)) := by
  simp [never]

/-- A one-to-one exchange of tokens acts on records as a one-to-one
correspondence. -/
def mapEquiv (e : T ≃ T') : Record T ≃ Record T' where
  toFun := Record.map e
  invFun := Record.map e.symm
  left_inv r := by simp
  right_inv r := by simp

/-- The correspondence of records sends a record to the record with each token
replaced. -/
@[simp] theorem mapEquiv_apply (e : T ≃ T') (r : Record T) :
    mapEquiv e r = r.map e := rfl

end Record

end L1

end MeaningTheory
