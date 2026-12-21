# Questions for the owner

These are points that neither the clauses nor the working conventions decide. For each, the options the assistant can see are set out with what each would change. No option was picked: where a number had to be computed, both readings are in the result files, or the case is marked `undecided`.

Every result holds under the given segmentation of L1.

---

## Q1. Does a place that holds one element reach the elements belonging to it? (bears on D1)

Section 7.3 says a may-item is excluded when "some elements, taken as the places say, stand in V" is excluded, and that a place holding a token `p` is taken as "`p` itself, or any element belonging to `p`".

In the body `bite_not` the record `not Fido bit Tom .` then does not exclude `may Fido bit Tom`. A structure may hold some element that belongs to Fido and bit Tom. Nothing in the default space forbids an element from belonging to Fido.

- **Option a. Keep section 7.3 as written.** Then `may Fido bit Tom` is derivable in `bite_not`, a weak possibility, and the expected answer of section 9.7 changes.
- **Option b. A place holding an element is that element alone, unless the place is being used as a kind.** Then `not Fido bit Tom` excludes `may Fido bit Tom`. It needs a rule for when a place is "used as a kind", which the clauses do not give.
- **Option c. A named assumption that an individual has no members.** The program was run with `fido_and_tom_have_no_members`, and under it the item is excluded. This keeps section 7.3 and moves the exclusion into an assumption.

What depends on it: one row of section 9.7. No other answer in Part A or Part B changes.

## Q2. Does `distinct_names` cover `I` and `myhouse`? (bears on D4)

Section 6.3 defines `distinct_names` as "different element tokens are different elements". Clause 5.2 says `I` is a name like any other. Taken together, `distinct_names` makes `I` different from every resident. Under it `I is the same as n3` is excluded, and `i_is_a_resident` is refuted.

- **Option a. Keep it as written.** Then no combination of the six candidate assumptions settles the red-house case, in `ring_red` or in E1.
- **Option b. Leave the first person out of it.** The program has this as `distinct_names_except_first_person`. With it the two predicted combinations are exactly the smallest ones in `ring_red`.

What depends on it: the red-house results of sections 9.4 and 11.3.

## Q3. Is the narrator's house the house the narrator lives in? (E1, red-house condition)

No sentence of an E1 book says that the narrator lives in the house called "my house". The books say "my house is red" and "i am at my door". Under reading B there is no record joining `I` to `myhouse`.

- **Option a. Keep it as a named assumption of its own**, `i_live_in_my_house`. This is what was done. The narrator's identity then needs five named assumptions.
- **Option b. Make it part of `e1_templates`**: "my house" is read as the house `I` lives in. Then four assumptions are enough, as in `ring_red`.

What depends on it: how many assumptions the red-house control of E1 needs, and so the answer to the point the rulings sheet lists under ruling 5.

## Q4. Do the decided tables count differently written tokens as different elements? (bears on D3)

The table under ruling 6 says "Eight" for the eight positions, and the table under ruling 9 says "Two elements" for the planet and the woman. In the default space the program finds both counts independent: nothing states that `h1` and `h2` are two. Under `distinct_names` both counts are derivable.

- **Option a. The counts hold under `distinct_names`.** The tables are then read as made under that assumption, and it must be named.
- **Option b. Different tokens are different elements by the reading of a body.** Then every item `I is the same as N` is excluded outright, unless the first person is exempt (see Q2), and clause 6.2 ("the records may … leave it open") has little left to apply to.
- **Option c. The counts hold because of clause 6.1 alone.** The program cannot compute that: clause 6.1 says two elements *may* be two.

What depends on it: one row of the table under ruling 6, one under ruling 9, and the number rows of section 9.4.

## Q5. Is a relation word counted once or twice in load? (W5)

W5 counts "each distinct element token" and "each distinct relation". Section 5.1 says a relation word is an element token. So `bit` in `Rex bit m1` could count once, as a relation, or twice.

- **Option a. Once.** This follows the count of six choices under ruling 3, where "wife" and "love" are one choice each. It is what the program reports as `load_as_written`.
- **Option b. Twice.** Reported beside it as `load_if_relation_words_also_count_as_elements`.

What depends on it: every load of a span with a relation word, by one for each distinct relation word. No test answer changes. The four worked records of E19 have load 7 (option a) or 8 (option b); the premises of their entities have load 14 or 15.

## Q6. What is the load of a number record or a rule? (W5)

W5 names four marks (plain, `not`, `every`, `no`) and does not say how a record of form R6 or R7 is counted. The program answers `undecided` for a span that contains one.

- **Option a. Count the number N as one choice, and "at least" / "at most" as a mark.**
- **Option b. Leave such spans out of load.**

What depends on it: nothing in the tests. It would matter for the threshold of a class that a stated rule settles, which is the comparison E21 is to make.

## Q7. Is a part "that could have been otherwise" judged against the whole body? (W5)

W5 counts a relation only if the body has another relation with the same number of participants. In the books of E19 there is one relation with three participants, `has`, and one with two, belonging. So neither is counted, and the load of a record there is the number of its element tokens.

- **Option a. Keep W5.** The loads of E19 are as reported.
- **Option b. Count every part, whether or not the body shows it could have been otherwise.** Each load in E19 then also counts its relations and the mark "plain".

What depends on it: the loads reported for E19. The four worked records have load 7 under option a and 9 under option b. The premises of their entities have load 14 under option a and 17 under option b.

## Q8. Is the note "no symmetry is involved" kept? (bears on D5)

Under W7, `red` and `white` are element tokens like any other. Exchanging Ana with Ben, `h1` with `h2` and `red` with `white` maps the records of `ana_ben_tea` onto themselves.

- **Option a. Keep W7.** The note in the table under ruling 5 is then withdrawn: a symmetry is involved there too, and the case is of the same sort as the symmetric world of E1.
- **Option b. Narrow W7** so that some tokens are never exchanged. The clauses give no ground in L1 for setting colours apart from houses.

What depends on it: that note, and whether the pair is "told apart only as a pair".

## Q9. Does a sameness between two relation words join the two relations?

`apart(A, B)` marks every element token, relation words included, as section 7.8 says. A record of form R5 then joins two elements. But section 6.1 gives each relation word its own set of tuples, so a record stating that two relation words are the same element does not make their occurrences one.

- **Option a. Add a rule of the built-in sameness for relation words**: if two relation words are the same element, what stands in one stands in the other.
- **Option b. Leave relation words unmarked in `apart`.**
- **Option c. Keep it as it is.** Two bodies kept apart can then be joined on their elements and never on their kinds of occurrence.

What depends on it: nothing in the tests. It matters for E20 and for any joining of two encodings.

## Q10. Which items make up "the class of withheld items"?

Section 9.6 speaks of "the four withheld items". The program took the class to be, for each withheld entity, its third-role mark for *each* of the two marks (eight items in `mini_e19`, 256 in a world of E19).

- **Option a. Both marks for each entity**, as done.
- **Option b. One item for each entity.**

What depends on it: nothing here. The threshold comes out the same either way, because `rule_family` states that an entity has one mark only.

## Q11. What is listed among "what a span says" when an item holds in every structure?

`every dog belongs to dog` holds in every structure, and so does `Rex is the same as Rex`. The program lists the first and leaves the second out.

- **Option a. List neither.** They say nothing of the body.
- **Option b. List both**, since section 7.4 says "every item that is derivable".

What depends on it: only the length of the listing. No required or forbidden item of section 9.2 is affected.

## Q12. What if an assumption is refuted in some worlds of a body and not in others?

Under conflict, statuses are computed in the assumed space within each largest agreeing set. If the assumption is refuted in some of those sets only, the program answers `undecided (assumption refuted in some largest agreeing sets)`.

- **Option a. Report the assumption as refuted.**
- **Option b. Take the statuses from the sets in which it stands.**

What depends on it: nothing in the tests; the case did not arise.

## Q13. Is "my name is N" a sameness or a naming? (E1, reading B)

`E1/world.py` lists "i am {n}", "my name is {n}" and "{n} is who i am" as three wordings of one statement. Reading B reads all three as `I is the same as n`. Clause 2.4 says naming is a relation between two elements and does not make them one.

- **Option a. Keep reading B.**
- **Option b. Read "my name is {n}" as a naming relation of its own.**

What depends on it: nothing in the results. The other two wordings state the sameness outright, so the identity control stays derivable either way.
