# Rulings sheet for the formal construction

Prepared 17 December 2026. **Status: open, awaiting the owner's rulings.**

Provenance: the theory and every ruling are the owner's. This sheet was drafted by the assistant at the owner's request. It sets out options and their consequences; the recommendations are the assistant's and are marked as such. Nothing here amends `../THEORY.md` until the owner rules.

Not consulted: the owner's "Working Definitions" document and its charters tab, which may already settle some of these.

Each ruling is needed before the simple case (rung one) can be written as a program. For each, the sheet gives what the theory file says now, the options, what each commits the theory to, and a recommendation.

---

## Ruling 1. What "rules" means in "derivable by rules"

**The theory file now.** "Derivable: obtainable from the records by rules. Independent: neither it nor its negation is obtainable." Open question 1 asks whether the rules are universal or carried by the structure, and calls it the hinge.

**Why a ruling is needed.** Two different things are both called derivation. Neptune followed from laws the records state: that is deduction. In E19 the rule is never stated and is taken from worked instances: that is induction, and induction always chooses among possibilities.

| Option | What "derivable" means | What it commits the theory to |
|---|---|---|
| **1a. Stated rules only** | Follows by logic from what the records state, including any rules they state outright | The first limit is a plain theorem. But a rule shown only by instances is not content: the conclusions for fresh entities in E19 count as independent, and the structure of a language, which no corpus states, falls outside the core |
| **1b. Relative to a declared space** | Holds in every structure, within a declared class of admissible structures, that fits the records | The first limit stays a theorem, relative to the class. Thresholds become calculable. The cost is that every claim names its class; "unconditional" means "given the class" |
| **1c. A universal principle of induction** | Follows under one fixed rule for all cases, such as the simplest structure fitting the records | No class to declare. But "simplest" depends on a choice of description language, cannot be computed in general, and is itself a prior |

**Evidence from the repository.** The reference solvers already work as in 1b. E19 counts which of sixteen declared rules fit a body. The E2/E3 pilot states that its classification "is relative to the explicitly specified finite reference rule".

**Recommendation (assistant's).** 1b, with 1a as its special case where the class is every structure, and 1c noted as a possible later generalisation. On 1b the answer to open question 1 has three parts: the records carry the instances, the declared class carries what makes instances into a rule, and the reader carries neither.

**Recorded with this ruling.** What the records neither state nor make derivable is undetermined, not false. The definition of "independent" already requires this.

**Owner's ruling:** ______

---

## Ruling 2. Stated or derivable relations in what a span says

**The theory file now.** Output: "the relations the span's own elements enter directly in that body." And: "Relations reached only through elements the span does not contain are excluded."

**Why a ruling is needed.** It is not said whether "relations in that body" means those the body states or also those it makes derivable. The worked example points both ways. "Rex belongs to the class dog" is stated. "A dog can be the agent of biting" is not stated: it is reached from two records through Rex, who is not in the span.

| Option | What the output is | What it commits the theory to |
|---|---|---|
| **2a. Stated only** | Records that literally mention an element of the span | Computable by lookup. But two bodies with the same consequences, worded differently, give different outputs |
| **2b. Derivable** | Everything derivable under ruling 1 that directly involves an element of the span | Unchanged when the body is reworded. Agrees with "records contain the structure they make derivable". Inherits the cost of ruling 1 |
| **2c. By depth** | The output at depth *k*: depth 0 is 2a, unlimited depth is 2b | One definition serves both tiers: unlimited depth is the content, and a reader reaches some finite depth |

**Sub-ruling 2.1: does a name merge with its bearer?** The example excludes Chillán because the span does not contain Bill. That holds only if "the man is called Bill" is a relation between two elements and not a declaration that they are one. If they merged, "the man lives in Chillán" would follow and Chillán would enter. Options: (i) naming is a relation and elements stay distinct, as the example requires; (ii) naming merges them.

**Recommendation (assistant's).** 2c, and 2.1(i). A point to settle in rung one, not here: the example keeps Rex in one output and replaces Rex by "a dog" and Bill by "a proper name" in others, so the rule for turning an event into a possibility needs an exact statement.

**Owner's ruling:** ______ **Sub-ruling 2.1:** ______

---

## Ruling 3. What load is relative to, and its unit

**The theory file now.** "Semantic load is the size of a span's canonical skeleton... and belongs to the span alone." And: "'there is no largest prime' has the same load as 'the primes are infinite.'"

**Why a ruling is needed.** The two sentences about primes are equal only given arithmetic. So the canonical form depends on something beyond the span, which the first sentence denies.

| Option | Load is a property of | What it commits the theory to |
|---|---|---|
| **3a. The span alone** | The span, after purely logical tidying | Simple. But the prime example fails, and only plain rewordings keep their load |
| **3b. The span in its body** | The span, taken modulo whatever the body makes equivalent | The prime example holds in a body that contains arithmetic. "Belongs to the span alone" must become "belongs to the span in its body" |
| **3c. Two quantities** | Both, under two names | Nothing is given up, at the price of two terms where the file has one |

**Sub-ruling 3.1: the unit.** The file names the kinds of unit but not how to count. Options: (i) one unit per item of the skeleton; (ii) one unit per independent choice, meaning a place where the span could have been otherwise, as the body shows. Option (ii) needs no knowledge of the language, makes repetition add nothing, and ties load to the decipherment threshold. It is by nature relative to the body, so it goes with 3b.

**Recommendation (assistant's).** 3b with 3.1(ii).

**Owner's ruling:** ______ **Sub-ruling 3.1:** ______

---

## Ruling 4. The claim about readers

**The theory file now.** "Any learner that extracts structure from the same records arrives at the same structure, whatever its architecture or encoding."

**Why a ruling is needed.** E19b and the literature show extraction varying with architecture, training objective, order within a record, and seed.

| Option | The theory says | What it commits the theory to |
|---|---|---|
| **4a. Keep as written** | All learners, any encoding, the same structure | Contradicted by present evidence unless every failure is put down to capacity, which makes the claim untestable |
| **4b. Two tiers, both in the theory** | Content is fixed by the records and unchanged by recoding; readers extract more or less of it and approach it as resources grow | Testable, but the theory then answers for how learners behave |
| **4c. Only the first tier in the theory** | The theory states what records fix, and what no reader can do. That readers do extract it is the experimental programme, with its counter-evidence stated in advance | Everything inside the theory can be proved. The sentence about infants, castaways and models becomes motivation, not a claim |

**Recommendation (assistant's).** 4c. It matches the scope the owner has set for meaning theory: what a text says, how much, what records fix, and what is invariant, with the rest lying beyond.

**Owner's ruling:** ______

---

## Ruling 5. The wording of the limit

**The theory file now.** "(1) nothing independent of the records can be obtained from them... (2) self-location cannot be obtained from any records at all... Only pointing supplies it."

**5.1 The first limit.** A reader can always guess. Options: (a) keep "cannot be obtained"; (b) "no reader can be right in every structure that fits the records".

**5.2 The second limit.** Options: (a) keep as written; (b) split it in two. Which described position is the narrator's is fixed by the records exactly when no symmetry of the described world moves it. That a described position is the reader's own is fixed by no description, and pointing supplies it.

**5.3 One limit or two.** Options: (a) keep two; (b) state one. A term for the reader that the records do not contain is independent of them, so self-location becomes a case of the first limit. Pointing stays special in its source, since it cannot be a record, while the form of the limit is single.

**Bearing on this ruling.** Two unread papers argue about whether self-location is a special kind of knowledge: Magidor (10.1111/phpe.12065) and Chalmers (10.1080/0020174X.2026.2727582). Option 5.3(b) takes a side in that argument.

**Recommendation (assistant's).** 5.1(b), 5.2(b), 5.3(b), with 5.3 open to revision after those papers are read.

**Owner's ruling:** 5.1 ______ 5.2 ______ 5.3 ______

---

## Ruling 6. Empty elements

**The theory file now.** "An element has no content beyond its relations."

**Why a ruling is needed.** In the symmetric world of E1 the eight positions have identical relations. If an element is nothing but its relations, they are one position, and there is nothing to locate.

| Option | An element is | What it commits the theory to |
|---|---|---|
| **6a. Its relations and nothing else** | Two elements with the same relations are one | Symmetric positions collapse. E1's design and any count of what pointing must supply are lost |
| **6b. Empty but distinct** | Without content beyond its relations, yet one thing and not another | The ordinary mathematical object: a set of elements with relations, content defined up to relabelling. Symmetric positions are several |
| **6c. Difference counted as a relation** | As 6a, with "is not the same as" among the relations | The sentence in the file stays literally true. In practice the same as 6b |

**Bearing on this ruling.** One unread paper is the standard statement of the difficulty: Keränen (10.1093/philmat/9.3.308).

**Recommendation (assistant's).** 6b, expressed as 6c if the owner wishes to keep the sentence as it stands.

**Owner's ruling:** ______

---

## Smaller points for the addendum, not needing a ruling now

- The central claim says "text". The fifth axiom makes records independent of their medium, so "records" may be the word intended.
- The short name "meaning theory" and the title "A Mathematical Theory of Meaning" have been discussed and are not yet adopted.

## What follows once the rulings are made

1. A dated addendum to `../THEORY.md` recording the rulings and the scope.
2. Rung one: the definitions written as a program, built on the existing reference solvers, and run on the Rex example and the current synthetic worlds.
