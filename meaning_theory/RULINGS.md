# Rulings sheet for the formal construction

Prepared 17 December 2026. **Status: ruling 1 adopted by the owner on 17 December 2026, with clauses 1.9 to 1.11 added on 18 December; rulings 2 and 3 adopted on 18 December 2026; rulings 4, 5 and 6 adopted on 21 December 2026. All six rulings are made. Ruling 7, on items, was added and adopted the same day; it settles two points that rulings 1 and 2 had deferred. Rulings 8, on the threshold, and 9, on bodies, were adopted the same day. Ruling 10, on pointing inside a body, was adopted on 22 December 2026. Four corollaries, derived by the assistant from the rulings, were entered the same day. Ruling 11, on time and place, was adopted on 25 December 2026, corollary 1 was amended, and corollaries 5, 6 and 7 were added. Ruling 12, on the mesh, was adopted the same day, clause 5.2 was amended with it, and a consistency pass was made.**

Provenance: the theory and every ruling are the owner's. This sheet was drafted by the assistant at the owner's request. It sets out options and their consequences; the recommendations are the assistant's and are marked as such. When the owner adopts a ruling it is entered in `../THEORY.md` directly, replacing what it supersedes, with a dated line in section 9 of that file.

Not consulted: the owner's "Working Definitions" document and its charters tab, which may already settle some of these.

Each ruling is needed before the simple case (rung one) can be written as a program. For each, the sheet gives what the theory file says now, the options, what each commits the theory to, and a recommendation.

---

## Ruling 1. What "derivable" means

**Status: adopted by the owner as it stands, 17 December 2026; clauses 1.9, 1.10 and 1.11 adopted 18 December 2026.** The wording was drafted by the assistant in discussion with the owner; the ruling is the owner's.

> **1.1 Structure.** A structure is one complete way things could be: elements and the relations among them, with every question in the vocabulary answered.
>
> **1.2 Structure space.** A structure space is a declared set of structures, given by a vocabulary and the laws every structure in it obeys. A structure fits a body of records when everything the body states holds in it.
>
> **1.3 Three statuses.** Relative to a body and a structure space, an item is **derivable** if it holds in every structure of the space that fits the body, **excluded** if it fails in every one, and **independent** if it holds in some and fails in others.
>
> **1.4 Silence is not exclusion.** What the records neither state nor make derivable is not thereby excluded.
>
> **1.5 The default space.** By default the structure space admits no law that the records do not state. A narrower space is an assumption and must be named as one. The records can refute it and can never confirm it.
>
> **1.6 Possibility.** From an occurrence, a possibility for its kind. From a possibility for a kind, a possibility for each member, unless the records exclude it. A possibility with no witness in the records is not content.
>
> **1.7 Scope.** Rules stated outright in the records are the case in which no further assumption is needed. No universal principle of induction is adopted.
>
> **1.8 Left open.** The structure space of natural language is not known.
>
> **1.9 Conflict.** Records conflict when no structure of the default space fits them all. No record is discarded and none is preferred. An item is derivable if it is derivable from every largest set of records that agree among themselves, excluded if it is excluded from every one, and independent otherwise. The conflict itself is content, reported under the records' labels.
>
> **1.10 Elements the records do not mention.** A structure may contain elements the records never mention. A possibility for a kind holds for them as for any member: from a dog that barks, every dog may bark. That is not the law that every dog barks, which the records do not state.
>
> **1.11 Kinds.** A possibility passes through every kind the records state for an element. If Rex is a dog and an animal and Rex barks, and Tom is a cat and an animal, then Tom may bark: the records contain nothing that excludes it.

**How it decides the cases discussed.** The body for the first four rows is "Rex is a dog. Rex barks. Fido is a dog. Fido barks. Toby is a dog. Toby barks. Luna is a dog."

| Item | Status |
|---|---|
| A dog can bark | Derivable |
| Luna could bark | Derivable, witnessed by Rex |
| Luna barks | Independent |
| Luna could fly | Not content: no witness |
| Every dog may bark, a dog the records never mention included | Derivable (clause 1.10) |
| Every dog barks | Independent (clause 1.10) |
| Tom, a cat and an animal, could bark | Derivable, witnessed by Rex through the kind animal (clause 1.11) |
| The fresh entity's property in E19 | Derivable under a named assumption: one of sixteen rules, applied to every entity |
| Which position is the narrator's in E1 | Independent |

**How clause 1.9 decides the case of Genoveva.** Three records: the novel has the planet first seen in 1697; the astronomers have it first seen in 1781; an anchor takes the two planets to be one. No structure fits all three.

| Item | Status | Why |
|---|---|---|
| There is such a planet | Derivable | Every largest agreeing set has it |
| First seen in 1697 | Independent | Some agreeing sets have it, some do not |
| First seen in 1781 | Independent | The same |
| The two planets are one | Independent | Setting the anchor aside also restores agreement |

Whatever the conflict does not touch keeps its ordinary status. Records that fit the default space but not a narrower assumed one are a failed assumption under clause 1.5, not a conflict.

**Consequences that follow from the ruling without being part of it.**

- The first limit reads: nothing independent in the space can be obtained with a guarantee.
- A threshold is the least text that leaves one structure of the space standing. (Superseded on 21 December 2026 by ruling 8.)
- Open question 1 has a provisional answer: the records carry the instances, the structure space carries what turns instances into a rule, and the reader carries neither.

**Entered in `../THEORY.md` on 18 December 2026.** The ruling replaced the one-line definitions of "derivable" and "independent" in section 6, marked open question 1 as answered in part, and gave in clause 1.6 the exact rule behind "the output is modal, not episodic" in section 4. Clauses 1.9, 1.10 and 1.11 were entered in section 6 the same day.

**Reworded on 18 December 2026.** Clause 1.4 first read "undetermined, not false". The theory uses no truth terms, so it now speaks of exclusion, the vocabulary of clause 1.3. The sense is unchanged.

**Ruling 1 is complete as to decisions.** Left as adopted unless the owner says otherwise: "refute" and "confirm" in clause 1.5, and "default space" beside the retired "default structure". Deferred to rung one: the exact statement of clause 1.6 inside the structure space, and of what an item is. No program is written for the decided cases; the owner judged it unnecessary on 18 December 2026, since they are small enough to decide by eye.

**How the ruling was reached.** Two alternatives were set aside: counting only rules the records state outright, which survives as the case in clause 1.7, and a single universal principle of induction, which is not adopted. Clause 1.5 comes from a correction by the owner: an early illustration declared that all dogs bark or none do, and so concluded that one barking dog settles that Luna barks. The fault was a space the records did not supply. Clause 1.9 rests on three statements already in the theory file: a reader relabels without deleting, no record carries a mark of its own authority, and frequencies play no part in content. Together they leave only an even-handed treatment. Clauses 1.10 and 1.11 record the owner's rulings of 18 December 2026, with these reasons in the owner's words: on unmentioned elements, "it says 'all dogs may bark', but the law isn't smuggled"; on kinds, "the text does not contain the knowledge to rule it out". The full options are in this file's history.

---

## Ruling 2. What a span says

**Status: adopted by the owner, 18 December 2026.** The wording was drafted by the assistant in discussion with the owner; the ruling is the owner's.

> **2.1** The body is the world in which the reader lives. A span says a part of what that world contains.
>
> **2.2** What a span says is everything derivable in the sense of ruling 1, possibilities included, that is a single relation one of the span's own elements takes part in. Any amount of reasoning may lead to it.
>
> **2.3** A chain of relations passing through an element the span does not contain is not a relation of the span.
>
> **2.4** Naming is a relation between two elements. It does not make them one.

**How it decides the worked example.** The body is "Rex is a dog. Rex bit the man. The man is called Bill. Bill lives in Chillán." The span is "The dog bit the man."

| Statement | In what the span says? | Clause |
|---|---|---|
| Rex belongs to the class dog | Yes: stated, and "dog" is in the span | 2.2 |
| A dog can be the agent of biting | Yes: it follows, and it joins two of the span's elements | 2.2 |
| A man can bear a proper name | Yes | 2.2 |
| Anything about Chillán | No: the man reaches Chillán only through Bill | 2.3, 2.4 |

Chillán remains in the body. It is absent only from what this span says.

**Entered in `../THEORY.md` on 18 December 2026.** The ruling replaced the definition of the output and the sentence on direct relations in section 4, added the point on naming, and extended the closing line of the worked example.

**How the ruling was reached.** The owner ruled that "what follows count too", confirmed that Chillán "is excluded from the content on the span", and gave clause 2.1 in these words: "the body is the 'world' in which the reader lives". Reasoning and result were separated in discussion: any amount of reasoning may lead to a statement, but the statement must be a single relation of the span's own elements, and a chain is not a relation. An earlier proposal to measure what a span says by depth of derivation was not taken into the ruling, since it concerns how far a reader gets.

**Deferred to rung one.** How the other participants in an occurrence are generalised, as when "the man is called Bill" becomes "a man can bear a proper name".

**A consequence to keep in view.** With clause 1.11, weak possibilities enter what a span says through wide kinds: in a body where some animal flies, "a dog could fly" is among what the span "the dog" says.

---

## Ruling 3. Load

**Status: adopted by the owner, 18 December 2026.** The wording was drafted by the assistant in discussion with the owner; the ruling is the owner's.

> **3.1** Load belongs to a span in its world, not to the span alone.
>
> **3.2** The unit is the independent choice: a part of the span that moves as one piece, that the body shows could have been otherwise, and whose change forces no other part to change.
>
> **3.3** The load of a span as written is the number of its independent choices.
>
> **3.4** Two spans say the same when the rules the body states make them hold together, whatever the events. The body's particular events play no part in this.
>
> **3.5** The load of a span in its world is the smallest load as written among the spans that say the same.
>
> **3.6** Unless an assumption is named, only rules the records state can make two spans say the same.

**How it decides the cases discussed.**

| Pair | Same load? | Why |
|---|---|---|
| "There is no largest prime" and "the primes are infinite", in a body that states arithmetic | Yes | The rules make them hold together |
| "Rex bit the man" and "the dog bit the man" | Yes | Different sayings, the same number of choices |
| "Rex is a dog" and "Bill lives in Chillán" | Not by clause 3.4 | Both are events; no rule joins them |
| "Adaly Arcia is my wife" and "I am Adaly Arcia's husband" | Only under a named assumption linking "wife" and "husband" | No record states that rule |
| A sentence said twice | The same as said once | It says the same as itself |

The sentence "Adaly Arcia is my wife and I love her very much" has six independent choices as written: the name, the speaker ("my" and "I" move together), wife, love, very much, and that it is asserted. "Her" is not a choice of its own, because changing the name forces it to change.

**Consequences.** A span has two numbers: its load as written, which can be counted from the body, and its load in its world, which is never larger. Affect and force count where a separate choice carries them. Repetition adds no load.

**Entered in `../THEORY.md` on 18 December 2026.** In section 5, "belongs to the span alone" became "belongs to a span in its world"; the unit and the two loads were added; and the sentence on paraphrase was qualified.

**How the ruling was reached.** The owner ruled: "One unit per independent choice" and "Load of the phrase in its world, that is what i rule". The theory file had said both that load belongs to the span alone and that two differently built sentences about primes have the same load; the second holds only given arithmetic, so the first was given up. One qualification came out of defining the unit: "the body makes them say the same" cannot mean given everything the body states, since every sentence in the body follows from the body and all loads would collapse. It means given the rules the body states, as distinguished in clause 1.7.

**Deferred to the formal work.** Choices with no glyph of their own, such as present against past. Settled for tense by ruling 11.

---

## Ruling 4. The claim about readers

**Status: adopted by the owner, 21 December 2026.** The wording was drafted by the assistant in discussion with the owner; the ruling is the owner's.

> **4.1** The theory states what records fix and what no reader can obtain from them.
>
> **4.2** What records fix is unchanged by recoding. Which element answers to which across two encodings is fixed only for elements that no symmetry of the body moves.
>
> **4.3** That readers extract what the records fix is not a claim of the theory. It belongs to the experimental programme, and each experiment states in advance what would count against it.
>
> **4.4** The sentence on infants, castaways and language models is motivation.

**How it decides the cases discussed.**

| Case | Verdict | Clause |
|---|---|---|
| "Any learner that extracts structure from the same records arrives at the same structure, whatever its architecture or encoding" | The programme's claim, not the theory's. Each experiment names beforehand what would count against it | 4.3 |
| E19b: the same decoded records, recovery 91% in prose against 67% and 58% in the second encoding | A finding of the programme about one learner at one budget. What the records fix is the same in both encodings | 4.2, 4.3 |
| An element its relations single out, across two encodings | Its counterpart is fixed | 4.2 |
| The eight positions of the symmetric world in E1, across two encodings | Which position answers to which is not fixed: a symmetry of the body moves every one | 4.2 |

**Consequences.** Everything inside the theory can be proved. Endings 2 and 3 of section 13.2 of the theory file become outcomes of the programme. The correspondence of elements across encodings is itself an item with a status in the sense of clause 1.3: derivable for elements no symmetry moves, independent for the rest.

**Entered in `../THEORY.md` on 21 December 2026.** Section 7 now states the scope, recoding and readers in the words of the clauses, and sets the former central claim apart as the programme's claim. The gloss on the postulate in section 2 was revised, open question 4 was marked answered, and a line was added after the endings in section 13.2.

**How the ruling was reached.** Three options were put: keep the sentence as written, which survives the evidence only by attributing every failure to capacity; keep two tiers inside the theory, which makes the theory answer for how learners behave; or keep only the first tier. The owner ruled "4c", adding that another experiment may be designed to settle the claim about readers, which clause 4.3 provides for. The second sentence of clause 4.2 was added the same day after a literature search, and the owner adopted it. Its occasion was a report that two encodings of one body came to share structure while elements exchanged by a symmetry could not be matched across them (Riemenschneider and Frank, arXiv 2610.38509, known here from a summary of the page and not from a full reading). The full options are in this file's history.

**Entered on 25 December 2026, at the owner's word.** Section 15 of the theory file had defined rung 2, the instrument, by convergence across learners and encodings. It now defines it by computation from the records, with learners measured against it (corollary 7).

**Deferred to the formal work.** The exact statement of "symmetry of the body" and of "recoding" inside the structure space.

---

## Ruling 5. The wording of the limit

**Status: adopted by the owner, 21 December 2026.** The wording was drafted by the assistant in discussion with the owner; the ruling is the owner's. The owner asked for clear wording, so clause 5.2 is given in the plainer of the two forms put to the owner, and clause 5.4 was reworded by the assistant to match it: "which element is the reader" became "whom 'I' names".

> **5.1** Nothing independent in the structure space can be obtained from the records with a guarantee. New records can move an item from independent to derivable or excluded.
>
> **5.2** "I" reaches the speaker of the knot where the text stands. The records settle whom it reaches when every structure that fits them agrees, and leave it open otherwise. They always leave it open among elements that a symmetry of the body exchanges.
>
> **5.3** There is one limit, and self-location is a case of it.
>
> **5.4** A record that states whom "I" reaches is a record like any other. Pointing remains what the third axiom says: it supplies actuality.

"I" stands here for every term by which the records speak from inside, such as "my", "here" and "now".

**Amended 25 December 2026, at the owner's word, with ruling 12.** The first sentence of clause 5.2 read: "'I' is a name like any other." Clauses 5.2 and 5.4 said "names" where they now say "reaches". In the table below, "names" is to be read as "reaches".

**How it decides the cases discussed.**

| Body | Whom "I" names | Why |
|---|---|---|
| "Ana lives in house 1. Ben lives in house 2. I am Ana." | Derivable: Ana | The records state it, so every structure that fits them agrees |
| The identity control of E1, where the records state who the narrator is | Derivable | The same. It was recovered 15 times out of 15 |
| "Ana lives in house 1, which is red. Ben lives in house 2, which is white. I like tea." | Independent | Some structures that fit make "I" Ana and others Ben. No symmetry is involved; the records simply say too little |
| The symmetric world of E1: eight positions with the same relations, and a narrator who says only what is so at every one | Independent | A symmetry of the body exchanges the positions. If a structure with the narrator at one position fits, the exchanged structure fits too |
| Two gods who know everything about their world, each not knowing which of the two he is | Independent | Two structures fit and differ on which god "I" names |

For the first limit: "Luna barks" is independent in the body of ruling 1, so no reader can obtain it with a guarantee, though a reader may guess. A new record that states it makes it derivable.

**Consequences.** Self-location is no longer a second limit with a rule of its own. The sentence that self-location "cannot be obtained from any records at all" is withdrawn: records that state whom "I" names settle it. E1 bears on whom "I" names inside the records; its narrator is a character in the records and not the learner trained on them.

**Entered in `../THEORY.md` on 21 December 2026.** In section 6 the two-part statement of the limit was replaced by the clauses, under the headings of the exact limit, self-location and pointing. In section 8, pointing is now said to supply actuality, with self-location referred to section 6.

**How the ruling was reached.** For each of three points two options were put: for the first limit, "cannot be obtained" or "cannot be obtained with a guarantee"; for the second, to keep it as written or to separate which described position is the narrator's from whether that position is the reader's own; and whether to state two limits or one. The owner adopted the second option in each. Two papers supplied by the owner were read in full that day.

- Magidor, "The Myth of the De Se" (DOI 10.1111/phpe.12065), argues that every puzzle offered for self-locating knowledge has a twin with no first person in it, so that the ignorance is of an identity between two terms, of which "I" happens to be one. That is the form clause 5.2 gives it, and the theory already had the means in clause 2.4, by which naming does not make two elements one. She also observes that a record can supply self-location, which is why the withdrawn sentence could not stand, and why the sheet's earlier suggestion that pointing is special because it cannot be a record was dropped.
- Chalmers, "What we talk to when we talk to language models" (DOI 10.1080/0020174X.2026.2727582), asks what a term for a language model names: the model, a hardware instance, a virtual instance, a thread of conversation or a persona. It does not argue about whether self-location is a special kind of knowledge, and this sheet's earlier description of it was mistaken. It does not bear on the options.

The owner's words on adopting: "Be clear in your wording. But adopted." The full options are in this file's history.

**Noted for the boundary, not ruled.** The reader's storage in section 8 of the theory file speaks of "two readers". For a language model there are several candidates for what counts as one reader, which is the subject of the second paper above.

**A point for rung one.** Whether the red-house control of E1 is derivable in the default space, or only under a named assumption such as that the narrator is one of the eight residents, is to be checked when the definitions are run on the E1 world.

---

## Ruling 6. Empty elements

**Status: adopted by the owner, 21 December 2026.** The wording was drafted by the assistant in discussion with the owner; the ruling is the owner's.

> **6.1** An element has no content beyond its relations. It is still one thing and not another: two elements may have all the same relations and be two.
>
> **6.2** Whether two elements are the same is an item like any other. The records may state it, make it derivable, or leave it open.
>
> **6.3** How many elements there are is an item like any other. Where the records do not tell elements apart, they do not settle their number unless they state it.

**How it decides the cases discussed.**

| Case | Verdict | Clause |
|---|---|---|
| The eight positions of the symmetric world in E1 | Eight, though their relations are the same | 6.1 |
| 1 and −1 among the integers under addition | Two | 6.1 |
| The two planets in the case of Genoveva | Whether they are one is independent, as decided under clause 1.9 | 6.2 |
| Two gods, each on a mountain the other is not on | The records settle that they are two. They do not settle which of them "I" names (clause 5.2) | 6.2 |
| "Two dogs came in." | Two: the record states it | 6.3 |
| "Rex is a dog. Rex barks." How many dogs there are that the records never mention | Independent | 6.3 |

**Consequences that follow from the ruling without being part of it.**

Pairs of elements fall into three grades. The plain names are the assistant's; the grades and the results are from the third paper listed below.

| Grade | What it is | What the records can do |
|---|---|---|
| Singled out | Some description fits one element and not the other | Say which is which |
| Told apart only as a pair | No description fits one alone, but some relation holds between the two that neither bears to itself | Settle that there are two, without saying which is which |
| Not told apart at all | Nothing in the records differs between them | Not even settle that there are two, unless a record states it |

- Elements that a symmetry of the body exchanges cannot be singled out by any description. In a finite body the converse holds as well. The second sentences of clauses 4.2 and 5.2 are therefore theorems.
- Records can count what they cannot name: for a pair told apart only as a pair, they settle that there are two.
- An element can be replaced by any number of elements not told apart from it without changing any sentence that does not speak of sameness. Read the other way, elements not told apart can be merged into one without changing any such sentence. For rung one this means that one anonymous element per kind is enough to stand for the elements the records never mention.
- These results are proved for structures with relations only, described without a sign for sameness. Whether the language of a body at rung one meets those conditions is to be checked there.

**The price.** The theory does not say what makes two elements two. It takes that as given, as mathematics does when it speaks of a set. The objection in the first paper below, that an account built on relations alone owes an answer, is declined and not answered.

**Entered in `../THEORY.md` on 21 December 2026.** In section 4 the sentence on empty elements was completed with the rest of clause 6.1. Clauses 6.2 and 6.3 were entered in section 6 under the headings of sameness and number.

**How the ruling was reached.** Three options were put: an element is its relations and nothing else, so that two elements with the same relations are one; an element is empty but distinct; or difference is counted among the relations. The first was already closed, since ruling 1 counts eight positions in E1 and clauses 4.2 and 5.2 speak of several elements with the same relations. A weaker form of the third, on which two elements are two only if some relation tells them apart, was set aside by clause 1.5: such a requirement removes structures from the space, which makes it a law, and no record states it. Clause 1.10 also needs elements that nothing tells apart, since it speaks of dogs the records never mention. That leaves the second option, in wording that keeps the file's sentence. Three papers supplied by the owner were read in full that day.

- Keränen, "The Identity Problem for Realist Structuralism", *Philosophia Mathematica* 9(3) (2001), DOI 10.1093/philmat/9.3.308. If places in a structure are individuated by their relations alone, places exchanged by a symmetry come out identical, so that 1 = −1 among the integers under addition. This is the cost of the first option.
- Ladyman, "Mathematical structuralism and the Identity of Indiscernibles", *Analysis* 65(3) (2005), DOI 10.1093/analys/65.3.218. Such places are still told apart as a pair by a relation neither bears to itself, as i and −i are each the negative of the other. This rescues the second grade above and not the third.
- Ladyman, Linnebo and Pettigrew, "Identity and discernibility in philosophy and logic", *Review of Symbolic Logic* (2012), read in the authors' version dated 5 October 2011. It defines the grades, proves how they are ordered, and proves the results on symmetry, on counting and on merging that are listed above.

The owner's words on adopting: "Yes. Add." The full options are in this file's history.

---

## Ruling 7. Items

**Status: adopted by the owner, 21 December 2026.** The wording was drafted by the assistant in discussion with the owner. Clause 7.1 is the owner's ruling. Clause 7.3 is a consequence of clauses already adopted, which the owner pointed out. This ruling settles two points deferred to rung one: what an item is (ruling 1) and how the other participants in an occurrence are generalised (ruling 2).

> **7.1** An item is one relation among elements. Kinds, names and kinds of occurrence are elements like any other.
>
> **7.2** Belonging to a kind, being the same, "may" and "every" are relations. How many elements there are is also an item, as clause 6.3 says.
>
> **7.3** An occurrence with several participants yields a possibility for their kinds together: from "Rex bit Bill", a dog can bite a man. The possibilities for each participant alone follow from it. This is clause 1.6 read with clauses 1.4, 1.5 and 1.11, and it makes no exception that the records do not state.

**How clause 7.1 decides what is an item.**

| Statement | An item? | Why |
|---|---|---|
| "Rex is a dog" | Yes | Belonging, between Rex and dog |
| "Rex bit Bill" | Yes | One relation among Rex, Bill and biting |
| "A dog can bite a man" | Yes | "May", among dog, man and biting |
| "Every dog barks" | Yes | "Every", between dog and barking. Its status in the body of ruling 1 is independent, as decided there |
| "The two planets are one" | Yes | Being the same |
| "Rex is a dog or Bill lives in Chillán" | No | Two relations joined. A record may state such a thing, and it then bears on which structures fit, but it is not itself given a status |

**How clause 7.3 decides the cases discussed.** The body is "Rex is a dog. Fido is a dog. Bill is a man. Tom is a man. Rex bit Bill."

| Item | Status | Why |
|---|---|---|
| A dog can bite a man | Derivable | Witnessed by Rex and Bill |
| A dog can bite; a man can be bitten | Derivable | They follow from the one above |
| Fido could bite Tom | Derivable | The same witness, through the kinds dog and man; no record excludes it |
| A man can bite a dog | Not content | No witness |
| Bill could bite Rex, if the records also call all four animals | Derivable | Through the kind animal (clause 1.11). A weak possibility |

Two bodies that differ only in who does what to whom stay different. "A dog bit a man and a cat bit a mouse" yields "a dog can bite a man" and "a cat can bite a mouse"; "a dog bit a mouse and a cat bit a man" yields the other pairing.

**Weak possibilities that are accepted.** Four objections were put to generalising the participants together, and the clauses already adopted answer each.

- One witness yields the possibility for every pair of members. Clause 1.10 already accepts this for one participant: from one dog that barks, every dog may bark, and that is not the law that every dog barks.
- Where the records state a wide kind, the pairing is lost for members: with all four called animals, the mouse could bite the cat. Clause 1.11 already accepts this.
- The same element can fill both places: from "Ana is the mother of Ben", both persons, it follows that Ana could be the mother of Ana. No record excludes it, so it stays, as a weak possibility. The assistant first proposed a clause to exclude it and withdrew the proposal, because such a clause would be a law the records do not state.
- What a single span says becomes long. This is a matter of bookkeeping and not of the theory.

**Entered in `../THEORY.md` on 21 December 2026.** Section 6 now says what an item is, before the three statuses, and states the rule for several participants after the rule of possibility. A sentence after the worked example in section 4 adds "a dog can bite a man" to its output.

**How the ruling was reached.** For clause 7.1 two options were put. On the first, kinds are elements, and an item is always one relation among elements. On the second, only individuals are elements, kinds are what is said of them, and an item is any statement built with "every", "some", "and", "or" and "not". The owner ruled for the first: "A is the most normal." It is built on ordinary structures, whose inventory includes kinds and whose relations include belonging, so the theorems cited under rulings 4 to 6 are kept. For clause 7.3 two options were put: generalise each participant separately, or all together. The owner replied: "I think this is already covered by the theory as it stands." It is. The records contain a witness of a dog biting a man and nothing that excludes Fido biting Tom, and to deny that Rex biting Bill witnesses a dog biting a man would be a restriction no record states.

**Deferred to rung one.** The rules of the relations named in clause 7.2, for instance that if every dog barks and Rex belongs to dog then Rex barks; how one kind being a kind of another ("a dog is an animal") is written, as distinct from an element belonging to a kind; and how an occurrence with a place and a time is written. The last is settled by ruling 11.

---

## Ruling 8. The threshold

**Status: adopted by the owner, 21 December 2026.** The wording was drafted by the assistant; the ruling is the owner's.

> **8.1** The threshold of a class of items, in a structure space, is the least load of text that settles every item of the class, making each derivable or excluded. It is relative to the class and to the space.

**What it replaces.** The threshold had been proposed as "the least text that leaves one structure of the space standing", listed as a consequence of ruling 1 and never adopted. That can never happen: by clauses 1.10 and 6.3 a structure may contain elements the records never mention, in any number, so more than one structure always stands. The new wording asks for a class of items to be settled. It also measures "least text" in load. The theory gives no privileged segmentation and never counts glyphs, so a count of records or of characters would not be a unit of its own.

**How it decides the case discussed.** In E19, take the class to be the withheld property of the fresh entities.

| Space | Threshold | Why |
|---|---|---|
| The named assumption of E19: one of sixteen rules, applied to every entity | Four worked examples, one for each combination of the two marks | Each worked example fixes the rule for one combination. Fewer leave more than one rule standing |
| The default space | Every such item stated outright | No law joins one entity's property to another's |

The difference between the two measures what the assumption contributes. The figures are given here in worked examples; their load is to be counted at rung one.

**Consequences.** A threshold belongs to a class of items in a space, never to a body alone. Where a symmetry of the body exchanges the candidates for an item, as with whom "I" names in the symmetric world of E1, only a record that states the item settles it, and the threshold includes that record.

**Entered in `../THEORY.md` on 21 December 2026**, in section 6.

**How the ruling was reached.** The assistant pointed out that the earlier wording could not be met and proposed this one. The owner's words on adopting: "Yes, it is a clever definition and fits with the theory."

**Still open.** Whether a text's load is counted in its own world or as written (clauses 3.3 and 3.5) when thresholds are compared. The link between the theory's two quantities, that the least load that settles a body may be a property of the body worth naming, is a conjecture of the assistant's and no part of the ruling.

---

## Ruling 9. Bodies

**Status: adopted by the owner, 21 December 2026.** The wording was drafted by the assistant in discussion with the owner; the ruling is the owner's.

> **9.1** A body is continuous and has no inner boundaries. Titles, spaces and letters are glyphs like the rest, and conventions for human readers.
>
> **9.2** Which records make up the body is not read off the records. It is given with the span, as the world in which the reader lives.
>
> **9.3** Within a body, the same glyphs are the same element wherever they occur.
>
> **9.4** Elements of two bodies are distinct until a record joins them. Taking two bodies as one joins what they write alike. What they write differently still needs a record stating that it is the same.
>
> **9.5** Inside a body, worlds are set apart by disagreement alone: they are its largest agreeing sets of records. A title or an attribution is a record like any other.

**How it decides the cases discussed.**

| Case | Verdict | Clause |
|---|---|---|
| A fable inside a larger corpus | Not a separate body. Its title is a record like any other | 9.1, 9.5 |
| The same fable taken up on its own | A body. In it a dog can talk | 9.2 |
| A fable in which a dog talks and a zoology that states that no dog talks, in one body | Two worlds, set apart by that disagreement and by nothing else. "A dog can talk" is independent, and the conflict is reported as clause 1.9 says | 9.5 |
| Dogs that bite and dogs that do not, in one body | No conflict. A structure in which some dogs bite and others do not fits every record, and "every dog bites" was never derivable (clause 1.7) | — |
| The novel, the astronomers and the anchor, taken as one body | The years, Cartagena and "planet" are shared, being written alike. The two planets, written differently, are one only by the anchor. Three records and one anchor, as decided under clause 1.9 | 9.3, 9.4 |
| The planet called Genoveva in the novel, after the woman | Two elements. The planet is called Genoveva, and naming does not make two elements one (clause 2.4). This detail of the novel is given as the assistant recalls it and is for the owner to check | 9.3 |
| Two dogs both written "Rex", in texts a human would keep apart, in one body | One element with both histories, unless a record states that they are two | 9.3 |

**Consequences.** There are no sources in the theory. What sets things apart inside a body is disagreement, or what records state about other records. In a mixed corpus taken as one body, fiction supplies a witness for almost anything, so possibility says little there, and whatever one text asserts and another excludes is independent. Which of a body's worlds is the one a reader points at is not in the records: no record carries a mark of its own authority, and frequency plays no part in content.

**The price.** Clause 9.3 holds for unwelcome cases as well. Elements a human keeps apart by convention, such as the two dogs called Rex, are one element unless a record says otherwise.

**Entered in `../THEORY.md` on 21 December 2026.** Clauses 9.1 to 9.4 were entered in section 4, after the statement that the body is required; clause 9.5 in section 6, after the rule of conflict.

**How the ruling was reached.** The owner asked how the theory handles a large corpus with contradicting parts: dogs that bite or do not, dogs that talk. The assistant answered from the clauses then adopted and named two things as not ruled: where a body ends, and whether a shared word joins two bodies. On the second, the assistant proposed that elements of different sources are distinct until an anchor joins them. The owner replied "yes, I think", and asked that the case of Genoveva be used for and against. Three examples told for the proposal: one thing under two words, which only an anchor can join; one word for two things; and the novel staying whole, with the conflict living only in the joined body. Three told against: the novel leans on Cartagena, the siege and Voltaire without ever stating that they are the historical ones; the conflict over the years needs the two calendars to be one, which the decided table had assumed in silence; and nothing said what a source is. The assistant then proposed treating a shared word as a named assumption. The owner's reply settled the first open point and made that proposal unnecessary: "A corpus is continous. Titles are part of it. Letters. spaces and titles are conventions for humans." With no boundaries inside a body there are no sources, and recurrence of glyphs is the only thing a continuous body gives, so it is what makes an element one. The proposal about a named assumption was withdrawn.

**Left open on purpose.** Since spaces are conventions too, "the same glyphs" does not say which stretches of glyphs are elements. That is the question of segmentation. It belongs with the structure space of natural language (clause 1.8) and with E8.

**Segmentation: an assumption named and a direction noted.** Added 21 December 2026 at the owner's instruction. The owner asked whether segmentation should be solved now; the assistant advised that it should be named now and solved later, and the owner agreed to both notes below.

- *The assumption rung one makes.* At rung one the units of a body are given by the construction of its language: the books are written as records of five tokens. That is an assumption in the sense of clause 1.5. Every result of rung one holds under a given segmentation and is to be marked so.
- *The likely shape of the answer (a direction, not a clause).* Whom "I" names, whether two elements are the same, and how many elements there are each became "an item like any other" (clauses 5.2, 6.2 and 6.3). Segmentation probably goes the same way: which stretches of glyphs are elements is settled where every admissible cutting of the body agrees, and open where they differ. What makes a cutting admissible is not defined, and that is the hard part.

Why it is not solved now: nothing in the next steps needs it, since rung one, the proofs, the re-reading of the archived runs and E20 all work on bodies whose units are given; it cannot be settled by a ruling, since any rule for cutting a text would be a convention and a law the records do not state; and working upward from glyphs is what the first experiment of the project did, with a void result. It becomes a rung of its own after rung one and the proofs, with E8 as its experiment and the ciphers of known languages as calibration, since there the true cutting is known and can be hidden.

---

## Ruling 10. Pointing inside a body

**Status: adopted by the owner, 22 December 2026.** The idea is the owner's; the wording was drafted by the assistant.

> **10.1** Pointing at records of a body selects its worlds that contain them. An item's status is then taken over those worlds alone. The records pointed at have no privilege in the body.

**What it settles.** Whether a law may be set aside by a conflict as a report may. It may: nothing in a body is held fixed, and clause 1.9 stands as it was. The ordinary answer, in which a law stands and a report gives way, is reached by pointing at the law, not by a rank the theory gives it.

**How it decides the case of Genoveva.** The body as rung one and the proofs write it, in which five records take part in the conflict: the two sightings, the anchor, the law that a first sighting has one year only, and the record that 1697 and 1781 are two years.

| Pointed at | Worlds selected | Status |
|---|---|---|
| Nothing | All five, each leaving out one of the five records | As decided under clause 1.9 |
| The novel's sighting | The four that contain it | "First seen in 1697", of the novel's planet: derivable |
| The astronomers' sighting | The four that contain it | "First seen in 1781", of the astronomers' planet: derivable |
| The law and the record that the years are two | Three: without the novel's sighting, without the astronomers', without the anchor | "The two years are two": derivable. The two sightings and the anchor: independent |
| All five | None: they conflict among themselves | Pointing at records that conflict selects no world, and no status is taken |

The five worlds are proved in Lean (`H4_largest_agreeing_sets`). The other rows are read off them by the assistant and not yet checked by machine.

**Consequences that follow from the ruling without being part of it.** They are the assistant's, argued in words.

- Where a body has no conflict it has one world, and pointing changes no status.
- Where at least one world is selected, pointing can settle an item the conflict left independent, and never unsettles or reverses an item that is settled over all the worlds.
- A record pointed at is derivable in the worlds selected.
- Pointing at records selects the same worlds as taking the structures in which those records hold as the space. The proved statements on conflict (C1 to C4 in `../lean/`) hold for any space that has a structure, so they cover pointing whenever the records pointed at agree among themselves.

**Anchors and pointing.** An anchor connects: it is a record that joins elements (clause 9.4), and it lies in the body. Pointing chooses among worlds, and it does not lie in the body. A record that says "this is the actual world" is a record like any other (clause 5.4) and chooses nothing. What does the pointing is outside the records: whoever asks, or, for a machine, whatever ties it to its surroundings.

**What stays open.** Pointing at records does not separate what no record separates: two dogs both written "Rex" stay one element in every world (clause 9.3). How a question in ordinary language points, that is, which records "in the novel" selects, belongs with the structure space of natural language.

**For the programme, outside the theory.** The owner's claim is that an AI learns to discern by pointers and anchors. By clause 4.3 this is a claim of the experimental programme. A proposal of the assistant's for the charter of E20: give the same conflicting body with and without a pointer in the question. What would count against the claim is to be fixed before any run.

**How the ruling was reached.** Rung one and the first stage of the proofs both found that, in a conflict, a law is set aside as easily as a report. The assistant proposed that whoever asks may hold some records fixed. The owner's words: "Nothing held fixed. How the AI learns to discern? by pointers and anchors." The clause was then drafted from that, and the owner adopted it.

**Entered in `../THEORY.md` on 22 December 2026**, in section 6, after the worlds within a body.

---

## Ruling 11. Time and place

**Status: adopted by the owner, 25 December 2026.** The wording was drafted by the assistant in discussion with the owner; the ruling is the owner's. It settles two points deferred to the formal work: how an occurrence with a place and a time is written (ruling 7), and choices with no glyph of their own, such as present against past (ruling 3).

> **11.1** Moments and places are elements, and the time and place of an occurrence are participants like any other.
>
> **11.2** An occurrence has the participants its records state.
>
> **11.3** What holds with a participant holds also without it.

**How it decides the cases discussed.**

| Case | Verdict | Clause |
|---|---|---|
| "Rex bit Bill on Tuesday" | One relation among Rex, Bill, Tuesday and biting. That Rex bit Bill follows | 11.1, 11.3 |
| "The door was open" and "the door was not open" | No conflict. Each states a moment before now, and nothing states that the two moments are one | 11.1, 6.2 |
| The same two with no mark of time | A conflict, as before. Nothing states a time, so none is supplied | 11.2, 1.9 |
| Two gods, each on a mountain the other is not on | Still two, as decided under clause 6.2. The records state no time, so the two cannot be one god at two moments | 11.2 |
| "Ana was a child" | Belonging may have a time where the records state one. It is a relation like any other (7.2) | 11.1 |
| "Fido does not bite Tom", no time stated: could Fido bite Tom? | Excluded. If he does not without a time, he does not at any (11.3) | 1.6 |
| "Fido did not bite Tom": could Fido bite Tom? | Derivable, as before. The record speaks of some moment before now, and the possibility is not of that moment | 1.6, 7.3 |
| "Fido has never bitten Tom": could Fido bite Tom? | Derivable. The record speaks of moments before now | 1.6 |
| "No dog ever bites" | "Fido could bite Tom" is excluded | 1.6 |

**Consequences that follow from the ruling without being part of it.** They are the assistant's, argued in words.

- *Tense is a statement of time.* The past says that the moment is before now. It is one choice in the load as written, where the body shows it could have been otherwise (3.2).
- *"Now" is a name like any other,* as ruling 5 says. Which moment it names is settled or left open by the one limit. Within a body it is one element (9.3), so "today" in two diaries taken as one body is one day unless a record says otherwise; dates tell them apart. **Superseded on 25 December 2026 by ruling 12:** "now" reaches the time of the knot where the text stands, so "today" in two diaries reaches two days unless the text joins their knots.
- *Possibilities carry no time unless one is asked for.* By clause 7.3 a participant may be left out of a possibility, and the time is a participant. This is what section 4 of the theory file means by "modal, not episodic".
- *Sameness has no time.* If two are one, they are one thing (6.1).
- *A structure holds all its moments,* which agrees with the second axiom: nothing in it passes.

**The price.**

- A denial in the past says little: it covers some earlier moment, and not all, unless the records say "never" or fix the occasion.
- Nothing continues by itself. That Ana lives in Santiago in one chapter does not make it derivable in a later one. That things stay as they are until something changes them, that events happened in the order in which they are told, and that A is before C when A is before B and B before C, are laws. The records state them or an assumption names them (1.5).

**What stays open.** The present tense serves both for what is general ("dogs bark") and for now ("Rex is barking"). Which of the two a sentence states belongs with the structure space of natural language.

**What it changes in the formal work.** The general theorems of the first stage hold in any space and are untouched. The second stage has to add participants that can be left out, with clause 11.3, and records about an element that is not named. The language of rung one states no times, so its expected answer for Fido, "excluded", is right by this ruling. The program answered "derivable" for another reason: its convention lets a place that holds Fido reach whatever belongs to Fido. That convention is to be corrected with it.

**How the ruling was reached.** Three ways of writing time were put: leaving it out; making moments elements; making each happening an element. The owner ruled that the second "is the most coherent" and asked that its standing be reviewed against the rest of the theory. The review found two faults in the clause the assistant had first drafted. It gave every occurrence a moment, open where the records were silent, which is a law the records do not state (1.5) and would have undone the decided case of the two gods. And it listed relations that have no moment, which is another such law and was not needed. The clauses above replaced it, and the owner approved them.

**Entered in `../THEORY.md` on 25 December 2026**, in section 6, after the rule for several participants; the open point on tense in section 5 was closed.

---

## Ruling 12. The mesh

**Status: adopted by the owner, 25 December 2026.** The idea is the owner's: time works as a mesh that advances through a text, and words such as "today", "and", "then" and "tomorrow" serve as pointers; speaker, time and place are constitutive of it. The wording was drafted by the assistant in discussion with the owner; the ruling is the owner's.

> **12.1** Where a text has words that point, it has a mesh. Each knot is a speaker, a time and a place.
>
> **12.2** The text stands at a knot. Some words move it to another; others only reach from it.
>
> **12.3** "I", "here", "now", the tenses and words like them are relations to the knot where the text stands. Each is one element wherever it occurs; what it reaches depends on the knot.
>
> **12.4** Who speaks at a knot, when and where, and how two knots are ordered or joined, are items like any other.
>
> **12.5** What is said takes from the knot only what its words take.

**How it decides the cases discussed.**

| Case | Verdict | Clause |
|---|---|---|
| A diary: "Monday. Today it rained. Tomorrow I travel." and "Tuesday. Today I travelled." | Two knots. "Today" is one element reaching two days, so the rain and the journey are not on one day. Where the text orders the knots, Monday's "tomorrow" and Tuesday's "today" reach one day, and the journey announced and the journey made meet there | 12.2, 12.3, 12.4 |
| A dialogue in which Ana and then Ben say "I" | One element, "I", reaching two speakers. They are not merged | 12.3 |
| "Adaly Arcia is my wife and I love her very much", the decided count of ruling 3 | "My" and "I" reach one knot, so the speaker is one choice | 12.3, 3.2 |
| "Tomorrow I travel. I am tired." | "Tomorrow" reaches the next day without moving the text, so the tiredness is today's | 12.2 |
| "Once upon a time, in a faraway land" | The time and place of the knot are left open: independent | 12.4 |
| A text with no words that point, such as a list of records in a controlled language | No mesh. Nothing changes | 12.1 |
| The books of E1, whose first-person sentences never move the text | One knot. "I" reaches its speaker as a name would, and every result about whom "I" reaches stands | 12.1, 12.3 |
| Two gods, each on a mountain the other is not on | One knot. Still two, as decided under clause 6.2 | 12.1 |

**What it repairs.**

1. **Days and speakers merged.** By clause 9.3, "today" in two diary entries, or "I" in the mouths of two speakers, was one element, and with it one day or one person. As a relation to the knot it stays one element and reaches two.
2. **A decided count without a reason.** The count of six choices under ruling 3 groups "my" and "I" as one choice. Nothing explained why. Both reach one knot.
3. **Tense.** Tense is one word that reaches from the knot, and so one choice. The assistant had counted the past as two choices in corollary 5; that count is withdrawn.
4. **Clause 5.2 and the named assumption that different names are different elements.** That assumption had to exempt "I" by hand (corollary 3). "I" is no longer a name, so the exemption follows.
5. **Axiom 3.** To point at a world as one's own is to stand on one of its knots. No record states which knot is the reader's own.
6. **An open point of ruling 10.** How "according to the novel" points was left open. It points at what hangs from the knots whose speaker is the novel.

**What it changes.**

- The first sentence of clause 5.2, "'I' is a name like any other", is replaced, at the owner's word, by: "'I' reaches the speaker of the knot where the text stands." Clause 5.4 now says "reaches" in place of "names". The rest of ruling 5 stands: whom "I" reaches is settled or left open by the one limit.
- The consequence of ruling 11 that "now" is a name like any other is superseded.

**Consequences that follow from the ruling without being part of it.** They are the assistant's, argued in words.

- *Order.* Where a text has words that move the knot, the order of the text counts: "then" means nothing without what came before it. Once each pointer has been followed, every record carries its knot, and the order plays no part. No ruling had said that order plays no part; the instructions for rung one and the proofs had.
- *What is said and the saying.* The three sides of a knot belong to the saying, not to what is said. "Two is less than three", said at some moment, states nothing about that moment (12.5). So the knot supplies no participant that clause 11.2 forbids.
- *Disagreement across speakers.* Knots are not boundaries. If Ana says the door is open and Ben says it is not, and nothing places them at different times, they disagree, and the body has two worlds (9.5).
- *For the programme, outside the theory.* A reader that takes "I" or "today" for names will merge people and days. This extends the hypothesis recorded with ruling 9 and can be tested in E20.

**What stays open.**

- Which words point, which side each reaches, and which move the knot. A controlled text can state it; for natural language it belongs with the structure space of natural language (1.8). See item 1 of the consistency pass below.
- Whether what a character says, as when a character lies, is stated by the body. By clause 9.1 quotation marks are a convention, so it would be a record like any other, hanging from the character's knot, and it may conflict with the rest. It is not ruled.

**How the ruling was reached.** The owner proposed that time works as a mesh that advances through the texts, with words such as "today", "and", "then" and "tomorrow" serving as pointers. The assistant developed it: knots and threads, words that move and words that reach, and a mesh where a line would order what the text leaves unordered. The assistant asked whether the mesh should hold only time, or place and speaker as well. The owner replied that time, place and speaker are constitutive of the mesh. The clauses were drafted from that, and the owner adopted them.

**Entered in `../THEORY.md` on 25 December 2026**, in section 6, before pointing inside a body; the self-location and pointing entries of section 6 now say "reaches".

---

## Consistency pass, 25 December 2026

At the owner's request, every clause was read against every other after ruling 12 was adopted. The findings are the assistant's.

**Consistent.** Ruling 12 was checked against clauses 1.5, 4.2, 5.3, 6.2, 9.1, 9.3, 9.5, 10.1 and 11.2. Under the first two readings below it conflicts with none of them. One statement of ruling 10 was checked by argument and holds: when the records pointed at agree among themselves, the worlds they select are the largest agreeing sets of the body in the space of structures that fit them.

**Awaiting the owner's word.** Each item gives the conflict, then a proposed reading.

1. **Words and glyphs.** Clause 12.3 names English words. The postulate says glyphs and words have no meaning in themselves, and clause 4.2 says recoding changes nothing the records fix. Read literally, writing "zork" for "I" would change what a text says. *Proposed:* which words point, which side of the knot each reaches, and which move it, are not in the glyphs. The records state it, or an assumption names it (1.5). The words named in clause 12.3 are the English ones. The same holds for what a letter's heading does: it fixes the knot only under the convention of the letter form (9.1).
2. **Knots and records.** By the last sentence of corollary 1, pieces that share an element the text does not name are not cut apart. A knot is such an element, and every sentence of a story hangs from one. A whole story would then be one record, and one conflict anywhere in it would leave nothing of it, which step 3 of corollary 1 excludes. *Proposed:* knots belong to the saying and not to what is said (12.5). A record is formed at its knot, and a knot does not join records into one.
3. **"May" (clauses 7.2 and 1.6), found before ruling 12.** Clause 7.2 makes "may" a relation. If it held or failed in each structure, its statuses would follow clause 1.3, and then, while the records agree, a derivable item could never become excluded. That is the first statement awaiting proof, and it is proved (B1 in `../lean/`). Yet "Fido could bite Tom" is derivable in a body where a dog bit a man, and excluded once "Fido does not bite Tom" is added, with no conflict; the second statement awaiting proof says the same. So possibility has statuses of its own, computed by clause 1.6 from the statuses of occurrences. *Proposed:* "may" is a relation of that second level, and its statuses are those of clause 1.6. The argument of corollary 4 is withdrawn. Its conclusion stands as a name given within that level.
4. **Axiom 3** says actuality is supplied by pointing "as 'here' and 'now' are". Under ruling 12 the words "here" and "now" in a text supply no actuality; standing on a knot does. *Proposed:* "as saying 'here' and 'now' does". The axiom is the owner's.
5. **One word for three things.** "Pointing" names the supply of actuality (axiom 3, clause 5.4), the choice of worlds by records (ruling 10), and words that point (ruling 12). Each use is correct where it stands, but the book will need three words.
6. **Clause 9.4** says that elements of two bodies are "distinct until a record joins them". Clause 6.2 and corollary 3 leave their sameness open. *Proposed:* "are not the same unless a record makes them so; whether they are is open (6.2)".

**Known and still awaiting wording.** These were listed before and are not new:

- "always leave it open" (5.2), since the records can exclude both candidates;
- "reopened exactly when" (third statement awaiting proof);
- "whatever the conflict does not touch keeps its ordinary status" (table under clause 1.9);
- "no structure fits all three", in the table of Genoveva under clause 1.9, which needs the two further records;
- "no symmetry is involved", in the table under ruling 5.

**Corrected the same day, at the owner's word.** Eleven errors in what the assistant had written:

- in corollaries 5, 6 and 7, and in the count of tense;
- in the two instruction files of corrections: times and places made obligatory, witnesses that the records do not name, records joined by an unnamed element, a property that must fail under conflict, the count of "belongs to", and a claim stated too widely.

Each is corrected where it stood, with a dated note.

---

## Corollaries

**Status: derived by the assistant from the rulings, 22 December 2026, and entered at the owner's word.** They are not rulings: each follows from clauses already adopted, and stands or falls with them. They are argued in words and not yet checked by machine.

### Corollary 1. What one record is

> A record states one relation or one law. What states several is several records, however it is written. A law is not divided into its cases. Pieces that share an element the text does not name are not cut apart.

*From clauses 1.2, 1.9, 7.1, 7.2 and 9.1.* The last sentence was added on 25 December 2026, at the owner's word.

1. "Rex is a dog and barks" and "Rex is a dog. Rex barks." hold in the same structures, so they state the same. What states the same has to receive the same statuses.
2. Under conflict it would not, if the cutting were left free. Add "Rex is not a dog". Cut as one record, the first sentence is set aside whole and "Rex barks" is independent. Cut as two, "Rex barks" is untouched and derivable. So the cutting has to be fixed.
3. It is not the whole body as one record. Any conflict would then leave nothing, and clause 1.9 was decided with "there is such a planet" derivable.
4. It is not anything between, since that would need a mark in the text, and such marks are conventions (9.1).
5. So it is the smallest: what receives a status, one relation among elements (7.1).
6. "Every" is a relation (7.2), so "every dog barks" is one already. "Every brown dog barks" follows from it and is not stated by it. A law of the form "if A then B", or "A or B", states neither part alone, so it stays whole.
7. "A dog bit Bill" says that one thing is a dog and bit Bill. Cut into "something is a dog" and "something bit Bill" it no longer says that the two are one, so the pieces together state less than the text. Tense is a case of this: "Rex bit Bill" says that the moment of the bite is before now, and the moment has no name.

*The step it rests on* is the first: that bodies which state the same receive the same statuses. *What it does not give* is how the pieces are found in a text, which is segmentation. The bodies of rung one and of the proofs are already cut this way.

### Corollary 2. A relation goes with its element, not with its word

> If two kinds of occurrence are the same element, whatever stands in the one stands in the other.

*From clauses 6.2 and 7.1.* Kinds of occurrence are elements like any other, and two elements may be the same. From "`bit` is the same as `chomped`" and "Rex bit Bill" it follows that Rex chomped Bill.

*What it changes.* The instructions for rung one and for the first stage of the proofs, both written by the assistant, gave each relation to its word. In both, that item comes out independent. The definition of a structure is to be corrected in the two before the second stage, and what rests on it proved and run again: `../rung_one/CORRECTIONS.md` and `../lean/CORRECTIONS.md`. It answers question 7 of the proofs and question 9 of rung one.

### Corollary 3. Different names are not thereby different elements

> That two elements written differently are two is an item like any other, open unless the records settle it.

*From clauses 1.5, 6.2 and 6.3.* A law that different names are different elements would be one the records do not state.

*What it changes.* In the decided tables, "Eight" for the positions of the symmetric world (ruling 6) and "Two elements" for the planet and the woman (ruling 9) hold where records state the differences, or under the named assumption that different names are different elements. That assumption has to leave "I" out, or "I" could name no one who is also named otherwise. That naming does not make two elements one (2.4) stands as it was. It answers question 4 of rung one.

### Corollary 4. A possibility with no witness is independent

> A possibility the records neither yield nor exclude is independent. It is therefore no part of what a span says, and that is what "not content" means.

*From clauses 1.3, 1.6, 2.2 and 7.2.* "May" is a relation, so "Luna could fly" is an item and has one of the three statuses. In some structure that fits the body Luna flies, and in some nothing does, so it is independent. What a span says holds only what is derivable. "Not content" in the decided tables is thus not a fourth status.

*Corrected 25 December 2026.* The argument above treats "may" as a relation that holds or fails in each structure. It cannot be one under clause 1.3 (item 3 of the consistency pass, after ruling 12). Possibility has statuses of its own, computed by clause 1.6 from the statuses of occurrences. Within that level, a possibility with neither a witness nor an exclusion is called independent, and it is no part of what a span says. The conclusion stands as that name, pending the owner's word on item 3.

### Corollary 5. How load counts

**Added 25 December 2026, at the owner's word; rewritten the same day, at the owner's word, after a pass for errors.**

> Every part of a span counts once for each place it fills, unless its change is forced by another part. A pronoun, or a variable, that points back is forced by what it points to. Words that reach the same knot are forced by it (ruling 12). A relation word is one element (corollary 2), so each use of it is one choice, not two. A number is one choice. The denial or quantifier of a record is one choice. Force and affect count where a separate choice carries them. Each part counts only where the body shows that it could have been otherwise.

*From clauses 3.2 and 3.3, the count of six choices decided under ruling 3, corollary 2 and ruling 12.*

1. Clause 3.2 says the unit is a part "whose change forces no other part to change". In "Adaly Arcia is my wife and I love her very much", "her" is forced by the name, and "my" and "I" reach one knot, so the speaker is one choice. The decided count of six is reached in this way.
2. In "Rex barks. Rex bites." nothing forces the second "Rex" to follow the first: "Rex barks. Fido bites." is another text. So, as written, "Rex" is two choices.
3. Load in its world (3.5), which is the load the owner ruled, is the least load as written among the spans that say the same. "Rex barks and he bites" says the same as "Rex barks. Rex bites.", so in its world the repeated name counts as a pronoun would. A span said twice says the same as the span said once, as decided under ruling 3.
4. A relation word is an element (7.1, corollary 2), so a use of it is not counted once as a relation and again as an element. This answers question 5 of rung one.
5. In "there are at least 3 dogs" the 3 could have been otherwise and forces nothing: one choice. This answers question 6 of rung one.
6. Tense is one word that reaches from the knot (ruling 12): one choice.
7. "Could have been otherwise" is read as convention W5 of `../rung_one/SPEC.md` reads it: the body has another part of the same sort. That reading is the assistant's and stays provisional.

**What it gives** in the body `load_cases` of `../rung_one/CORRECTIONS.md`, in which every part could have been otherwise. The figures are load as written; the program is to compute them, and the load in its world beside them.

| Span | Load as written |
|---|---|
| "Rex bit Bill." | 4: Rex, bit, Bill, that it is not denied |
| "Rex bit Bill. Bill bit Rex." | 8 |
| "Rex barks. Fido barks. Toby barks." | 9 |
| "Rex bit Bill." said twice | 8 as written; 4 in its world |
| "There are at least 3 dogs." | 3 |
| "Every dog barks." | 3 |
| "If something is a dog and bit something, that is a man." (written as a rule) | 6 |
| "Rex bit Bill", in the past tense | 5 |
| The four worked examples of E19 | 12 |

In E19's books every record is plain, and `has` is the only relation with three participants, so neither the mark nor `has` is counted. Each worked record counts its entity, its role and its mark.

*Withdrawn.* The first version of this corollary, entered earlier the same day, said that an element counts once in a span however many places it fills, and gave the four worked examples of E19 a load of 7. It also put two readings to the owner. That version took the decided grouping of "my" and "I" for a rule about every element, and so contradicted clause 3.2. It is withdrawn, with its two readings and its table.

### Corollary 6. What the records cannot confirm

**Added 25 December 2026, at the owner's word.**

> Records of single cases never confirm a law about every member of a kind. A structure may always hold a further member that the records never mention, and the law can fail of it. Records that state the law, that limit how many members there are, or that make two kinds one, are not records of single cases.

*From clauses 1.5, 1.7 and 1.10.* This is how the second sentence of clause 1.5, "the records can refute it and can never confirm it", is to be read.

1. Read word for word, the sentence does not hold. A body that states a law makes it derivable, and clause 1.7 says that rules stated outright need no further assumption.
2. What remains is the case of single cases. A thousand dogs that bark do not make "every dog barks" derivable, because a structure may hold one more dog that the records never mention (1.10).
3. A record that limits the number of members closes that door: if the records state that there are at most three dogs, that Rex, Fido and Toby are dogs and that no two of them are the same, and that all three bark, the law is derivable. Without the last of these, the three names could be one dog (corollary 3), and the law stays independent. So does a record that makes two kinds one: from "dog is the same as hound", "every dog belongs to hound" is derivable.
4. A law about every member is one that such a further member could fail. That is the condition under which the proofs can state it.

*What it changes.* It answers question 1 of the proofs with reading (a). The exact statements, R1, R2 and N1 to N3 in `../lean/QUESTIONS_FOR_OWNER.md`, are to be proved in the second stage, with the corrected structures. Once occurrences have times (ruling 11), N1 and N2 do not hold as written: an added time can make "Rex does not bark" fail. They are to be restated with enlargements in which the added members take part in no occurrence. N3 stands, and so does this corollary. *Corrected 25 December 2026:* the example of the three dogs first omitted that they are different.

### Corollary 7. The instrument

**Added 25 December 2026, at the owner's word.**

> What a text says is computed from the records, as rulings 1, 2 and 3 define it. A learner is measured against that computation. Agreement among learners, or across encodings, is a finding of the programme and does not define what a text says.

*From clauses 2.2, 4.1 and 4.3.* What a span says is everything derivable from its body that is a single relation one of the span's own elements takes part in (2.2). *Corrected 25 December 2026:* this sentence first omitted the condition, which would have let Chillán back in. That readers extract it is no part of the theory (4.3). If agreement among learners defined the instrument, what a text says would depend on who reads it. E19b shows the danger: its two encodings fix the same items, and the learner recovered 91% of them in one and 67% and 58% in the other.

*What it changes.* The line on rung 2 in section 15 of the theory file was rewritten. The program of rung one is the instrument's first form, for the controlled language L1. For natural text it waits on segmentation and on the structure space of natural language; until then learners can give an estimate of what a text says, never its definition.

### Not a corollary, and settled since

Whether "Fido did not bite Tom" excludes "Fido could bite Tom" did not follow from the clauses as they stood on 22 December 2026, since it turned on how an occurrence with a time is written. Ruling 11 settles it: in the past tense it does not, and with no time stated it does.

---

## Hypothesis of the programme: merged elements and hallucination

Recorded 21 December 2026. By clause 4.3 this is a hypothesis of the experimental programme and not a claim of the theory.

**The hypothesis is the owner's.** On the case of the two dogs called Rex, the owner said: "That can be theorized as the source of AI hallucinations".

**In the theory's terms.** In a body where two dogs are both written "Rex" and no record states that they are two, both histories are derivable of one element (clause 9.3). A reader that gives Rex both histories has extracted what the body fixes. The fault lies in the difference between the body the reader was given and the world a person points at, where a convention, the source, kept the two apart and no record did. On this account part of what is called hallucination is a faithful reading of a continuous body, and it is a property of bodies before it is a property of readers. Rung one can therefore list in advance which elements of a body are merged.

**An extension proposed by the assistant.** The same reasoning reaches a second kind through clause 7.3. A body yields "an author of this kind can write a paper of this kind in a journal of this kind", which is derivable. That one particular such paper exists is independent. A reader that states it has turned a possibility into an occurrence; invented references have that shape. A reader that states what the body excludes, or what has no witness, is a different matter and a failure of the reader.

**Predictions that could fail.**

1. Merging follows shared glyphs: common for common names, rare for rare ones.
2. More text of the same kind does not cure it. Adding to each dog's history separates nothing.
3. A single record stating that the two are two does cure it. So does writing them differently.

**Test.** Two worlds identical except for one record stating that the two are two. The prediction is merged answers in the first world and separate answers in the second. Here the theory predicts the "error" as correct extraction, so finding it would count for the claim about readers.

**Status.** Entered in the programme table of the theory file as E20, proposed. It is to be chartered after rung one, with its margins and what would count against it fixed before any run, as clause 4.3 requires.

---

## Consequences awaiting proof: how statuses change as records are added

Set down on 21 December 2026. These four statements follow from the clauses and need no ruling. They are the assistant's, checked by hand and not yet by machine; they are to be proved in Lean.

1. While the records agree, what is settled stays settled, and open items can only close.
2. A possibility is different: a new record can exclude it, and a new witness can add one.
3. When a new record conflicts with the others, a settled item can be reopened but never reversed. What was derivable can become independent, never excluded, and what was excluded can become independent, never derivable. It is reopened exactly when some largest agreeing set of the records no longer settles it.
4. A status held under a named assumption lasts only while the records fit the assumption.

The argument for the third: the earlier records still agree among themselves, so they lie inside some largest agreeing set of the enlarged body. By the first statement that set still settles the item as before. The item therefore cannot have the opposite status in every largest agreeing set.

The case of Genoveva shows a reopening: once the anchor that takes the two planets to be one is added, the year of first sighting, which each record had settled on its own, becomes independent.

---

## Decision on what stands in place of truth

**Status: decided by the owner, 18 December 2026.** Not one of the six rulings; it arose while ruling 3 was under discussion.

The owner's words: "a span belongs to a body, what we would call 'truth' is what happens when you point towards a body that is enormous, real life".

| Status in the body one points at | What is ordinarily said |
|---|---|
| Derivable | "True" |
| Excluded | "False" |
| Independent | "Not settled" |

Two readings were put for something no record holds, such as whether Caesar sneezed on a given morning. On reading A it is independent in the real-life body and the theory says nothing more. On reading B there is a way things are behind the records, and the records merely fail to give it. **The owner chose reading A.** Truth therefore stays wholly outside the theory, and no structure is privileged beyond what a body settles, which agrees with the first and third axioms.

**Entered in `../THEORY.md` on 18 December 2026**, in section 3 after the vocabulary rule.

---

## Smaller points, not needing a ruling now

- The central claim says "text". The fifth axiom makes records independent of their medium, so "records" may be the word intended.
- The short name "meaning theory" and the title "A Mathematical Theory of Meaning" have been discussed and are not yet adopted.

## What follows now that the rulings are made

1. All six rulings were entered in `../THEORY.md` by 21 December 2026.
2. Rung one: the definitions written as a program, built on the existing reference solvers, and run on the Rex example and the current synthetic worlds. **The complete instructions are in `../rung_one/SPEC.md`**, written on 21 December 2026 for an agent working unattended; they include working conventions for the points below, which are the assistant's and provisional. It has to settle the points the rulings deferred to it:
   - the rules of the relations named in clause 7.2, how one kind being a kind of another is written, and how an occurrence with a place and a time is written (ruling 7; the last settled by ruling 11);
   - choices with no glyph of their own, such as present against past (ruling 3; settled for tense by ruling 11);
   - the exact statement of "symmetry of the body" and of "recoding" (ruling 4);
   - whether the red-house control of E1 is derivable in the default space or only under a named assumption (ruling 5);
   - whether the language of a body meets the conditions of the results on counting and merging (ruling 6);
   - whether a text's load is counted in its own world or as written when thresholds are compared, and the load of the four worked examples of E19 (ruling 8);
   - proofs of the four statements on how statuses change as records are added.
   The proofs, first stage: **the complete instructions are in `../lean/SPEC.md`**, written on 21 December 2026 for an agent working unattended. This stage covers what rests on ordinary structures (rulings 1, 4, 5 and 6: the statuses, how they change, conflict, the limit, recoding, symmetry and counting). It does not depend on rung one and can run at the same time. The second stage (possibility, what a span says, load, the threshold) waits for rung one's report and for the owner's word on what it finds.
3. The definition of rung 2 in section 15 of the theory file: rewritten on 25 December 2026 (corollary 7).
4. After rung one: the charter of E20, on merged elements (see the hypothesis of the programme above).
   Also after rung one: the charter of E21, on the least number of worked examples. It measures the smallest number of worked examples at which a learner recovers the rule of an E19 world, with and without one added record stating the rule outright, for an ordinary learner and for a looped one. E19's threshold under its named assumption is four; the learner was given 128. Added at the owner's instruction on 21 December 2026.
5. After rung one and the proofs: segmentation, as a rung of its own (see the notes under ruling 9).
6. Corrections, written 25 December 2026 for agents working unattended: `../rung_one/CORRECTIONS.md` for the program and `../lean/CORRECTIONS.md` for the proofs. They carry corollaries 2, 4 and 5 and rulings 10, 11 and 12 into both, and correct the reading of a name in a possibility. Corrected the same day after a pass for errors. Awaiting the owner's word: the six readings of the consistency pass.
