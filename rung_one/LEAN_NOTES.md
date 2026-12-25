# Claims the program relies on without proof

Each line below is a general claim. The program uses it and does not prove it. They are listed for the proofs in Lean that follow rung one. Every result holds under the given segmentation of L1.

Where a claim was checked by running the program, the check is named. A check is not a proof.

## The three claims section 6.5 asks for

**1. Finite structures are enough for L1.** If some structure fits a set of L1 records, with one item asserted or denied, then some structure fits it whose members are those the tokens stand for and at most as many more as the records call for.

- "Call for" means: `there are at least N K` calls for N; the failing of `there are at most N K` calls for N + 1; the failing of a universal calls for one; "some elements stand in V" calls for one for each place; nothing else calls for any.
- Why it should hold: every record of L1, asserted or denied, can be written with all its "there is" before all its "for every". For a statement of that shape, the members the tokens stand for, together with the members named by "there is", already make a structure in which it holds.
- Where it is used: engine E answers "no structure fits" only by this claim. Engine S does not use it.

**2. Two further members are enough for engine E.** As SPEC.md states it, this claim does not hold in general, and the program found the case.

- The case: the body `d1 talks . no dog talks .` and the item `there are at most 3 dog`. The item is independent. With two tokens and two further members, engine E has four members, and one of them (`d1`) cannot belong to `dog`. So it can never show four dogs, and it would call the item derivable.
- What the program does: engine E gives a "no" only when the records and the question together call for at most two members beyond the tokens (claim 1). Otherwise it answers `undecided (two further members may not be enough)`, and that answer is not counted as a cross-check. A "yes" from engine E always shows a structure and needs no claim.
- With that guard, engines S and E agreed on every question both answered. Engine E answered in full for 35 of the Part A cases and for 1,932 of the 3,000 statuses on the 300 random bodies.

**3. The faster path gives the same statuses as engine S.** For records only of forms R1, R2, R5 (sameness) and rules with a single conclusion: a positive closed pattern is derivable if it holds in the least structure and independent if it does not, and nothing positive is excluded.

- No result of Part B rests on this claim. In Part B every "can be fitted" is a structure that is shown, with every record checked against it, and every "cannot be fitted" is z3's.
- The claim was still checked, as section 6.5 asks. In the default space, on 200 sampled items for each book of E19, E19b and the pilot, the faster path and engine S alone agreed on every item (the counts are in REPORT.md, section 7). On 60 random small bodies with rules it agreed on more than 3,000 items (`tests/test_closure.py`).
- Under the pilot's rule the check is partial: see claim 6.

## Claims about the solver and how it is asked

**4. The solver's answers are right.** When z3 says a set of formulas can or cannot be fitted, the program takes it so.

**5. Two ways of writing a number record say the same.** "At most N members belong to K" holds exactly when there are N members, not necessarily different, such that every member belonging to K is one of them. "Not at least N" is "at most N − 1"; "not at most N" is "at least N + 1".

- Where it is used: engine S writes number records this way. Written with N + 1 quantified variables, the solver did not answer within its limit for N = 8.
- Checked by: engine E, which counts members directly, agreed with engine S on every number item both answered.

**6. Hints given to the solver do not change its answers.** Each rule is given to z3 with a note to apply it whenever its conditions are met. The note guides the search only.

- Checked by: the tests of Part A passed before the notes were added and pass with them.
- A limit that remains: on the large books, under a rule, z3 alone needs about a minute, which is its time limit, to show that an item can fail. That question was therefore not put to z3 alone in the sample check under the pilot's rule (REPORT.md, section 8).

**7. A structure the solver has shown settles a closed pattern.** If z3 has shown a structure that fits the records, and a closed pattern holds (or fails) in it, then the records can be fitted with the pattern holding (or failing).

- Checked by: `tests/test_engines.py` compares every answer with and without this short cut.

## Claims about the least structure

**8. The check of a shown structure reads section 6.1 rightly.** `LeastStructure.holds` decides whether a record holds in the least structure by joining its conditions against what holds, and not by trying every choice of members.

- Checked by: on small bodies every status computed with shown structures equals the status from engine S alone (`tests/test_closure.py`).

**9. `every K …` may be applied as a rule.** In building the least structure, `every K V O` is applied as the rule `if ?m belongs to K then ?m V O`. They hold in the same structures.

**10. A broken difference cannot be mended.** Once two tokens that a record states to be different have become one member, no further application of rules makes the structure fit.

## Claims about conflict and the threshold

**11. The search finds every largest agreeing set.** The search keeps a chart of sets already ruled in or out and stops when the chart is full.

**12. What leaves an item open under more records leaves it open under fewer.** If the records agree and an item is independent, it is independent under any subset of those records, in the same space. A structure that fits the larger set fits the smaller.

- Where it is used: the threshold search stops when the whole pool leaves an item independent. In E19 it carries the step from "no subset lacking a combination settles the class" to "no three records settle the class".

**13. The consequences awaiting proof.** These are statements 1, 3 and 4 of the rulings sheet, with clause 4.2 and the statement on order. They are not used to compute any result. They were checked on 300 random bodies and held every time:

| Statement | Checks | Failures |
|---|---|---|
| Exactly one status for each item when some structure fits | 2,560 | 0 |
| While the records agree, what is settled stays settled | 1,210 | 0 |
| Reopened, never reversed | 798 | 0 |
| A narrower space settles more | 1,105 | 0 |
| Recoding changes nothing | 3,000 | 0 |
| Order plays no part | 3,000 | 0 |
| Engines S and E agree wherever E applies | 3,000 | 0 |

## Claims about symmetry

**14. The drawing of a body has the body's symmetries.** A body is drawn as a graph of tokens, records and places. The ways of mapping that graph onto itself are exactly the symmetries of working convention W7.

**15. Colouring by surroundings never separates exchanged tokens.** Before the search, each token is given a colour that reflects its surroundings. Two tokens that a symmetry exchanges always get the same colour.

**16. The lower bound on anchors.** A set of tokens that fixes every counterpart must contain, for each symmetry that moves anything, one of the tokens it moves.

**17. Counterparts and symmetries.** A token's counterpart across two encodings is fixed exactly when no symmetry of the body moves it. This is the second sentence of clause 4.2. It was computed both ways on six bodies and agreed each time.

## Claims about the possibility layer and engine E

**18. Witnesses need be sought only among the tokens at hand.** A closed occurrence that involves a token used neither by the body, nor by the assumptions, nor by the may-item itself can be derivable only if the same occurrence is derivable for every element.

**19. The quick refusal of engine E.** The layout in which all tokens are one member, with no further member, has the fewest yes-or-no choices of all layouts. Engine E uses this to answer `undecided (too large)` without listing every layout.
