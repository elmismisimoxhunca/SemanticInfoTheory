# SemanticInfoTheory — the theory, as of 28 September 2026, revised 25 December 2026

This is the authoritative summary. Its companion is the owner's Claude Doc "SemanticInfoTheory — Working Definitions", with an "Experiment charters" tab. Where the two differ, the more recent dated decision governs. Revisions made since 28 September are listed at the end of section 9.

---

## 1. Origin

The project began as an "availability surface" hypothesis: the shape of learnable symbol-level predictive information might found a theory of semantic information. The preregistered Rev B experiment tested that with a Krichevsky–Trofimov predictor over bytes, at context lengths 0 to 16. Its outcome was **Void**: three correctness checks failed and the usefulness check failed.

Diagnosis: Rev B measured *expectedness* over a 16-byte window, which is the wrong quantity (surprise is not content) on the wrong axis (bytes of context, not depth of derivation). The owner then clarified the real objective: a derivation, ideally unconditional, of where meaning travels in text, independent of script and language, and of how learners, whether infants, castaways or language models, extract it.

## 2. Core postulate

**Glyphs and words have no meaning in themselves. Meaning resides in the structure of relations among them. Every learner, whether infant, castaway or language model, does the same thing: it extracts that structure.**

- The first two sentences are the axiom. The last is motivation and not a claim of the theory (ruling 4, section 7). That readers extract the structure is the claim of the experimental programme, which meets evidence through two invariances: across encodings (scripts, languages, segmentations) and across learners (architectures).
- Consequence: the rules by which structure is extracted belong to no particular kind of reader. They are either universal or carried by the structure itself (open question 1).
- Discipline: before pursuing any question, ask whether it concerns the structure, or only the glyphs, or only a particular reader. Only the first belongs to the theory.

## 3. Axioms (not derived; not tested)

1. **Every consistent structure is real.** Fiction is as real as reality; self-consistency is the only criterion. Gondor and our world are the same kind of object. The owner holds this as self-evident. It is Hilbert's principle.
2. **The world is mathematical structure.** Structures are extant, not constructed. Information is numbers. (Tegmark, strong form.)
3. **Actuality is indexical.** It is supplied only by pointing from inside the world, as "here" and "now" are (Lewis). Pointing is the one thing that separates physics from mathematics.
4. **Truth is not a property of text.**
5. **Records are independent of their medium.** Prose, DNA, hair and smoke signals are records in the same sense.
6. **Human language has no limit** on what it can express (effability).

Working vocabulary rule, following axiom 4: truth terms and factive verbs are not used anywhere in the theory. The core is described in terms of structure, relations and derivability; the boundary in terms of what coheres for a reader.

**What stands in place of truth.** A span belongs to a body, and has a status in it: derivable, excluded or independent (section 6). When the body is the one a speaker points at as their own, those three statuses are what is ordinarily called "true", "false" and "not settled". Real life is such a body: enormous, and pointed at by everyone. Nothing lies beyond what the body settles. What no record holds is independent, and the theory says nothing further of it.

## 4. The function: what a span says

- **Inputs:** a span (a stretch of text of any length, with no privileged segmentation) and a body (the whole collection of records in which it sits). **Output:** everything derivable in the sense of section 6, possibilities included, that is a single relation one of the span's own elements takes part in. Any amount of reasoning may lead to it.
- **The body is required.** Glyphs are meaningless without the body that makes them cohere. The body is text, not a reader. It is the world in which the reader lives, and a span says a part of what that world contains.
- **The body is continuous.** It has no inner boundaries. Titles, spaces and letters are glyphs like the rest, and conventions for human readers. Which records make up the body is not read off the records: it is given with the span, as the world in which the reader lives.
- **Same glyphs, same element.** Within a body, the same glyphs are the same element wherever they occur. Elements of two bodies are distinct until a record joins them. Taking two bodies as one joins what they write alike; what they write differently still needs a record stating that it is the same.
- **Only direct relations.** A chain of relations passing through an element the span does not contain is not a relation of the span.
- **Naming.** Naming is a relation between two elements. It does not make them one.
- **Elements are empty.** An element has no content beyond its relations. It is still one thing and not another: two elements may have all the same relations and be two.
- **The output is modal, not episodic.** An event in the body enters the output as a possibility, not as an occurrence. The exact rule is given in section 6, under possibility.
- **Density.** More text means more relations per element.
- **Frequencies play no part in content.** They only select among readings.
- **Force and affect belong to the span.** A request or command is part of the span, not of the speaker's intent. Affect is included.

**Worked example.** Body: *Rex is a dog. Rex bit the man. The man is called Bill. Bill lives in Chillán.* Span: "The dog bit the man." Output:

1. Rex belongs to the class dog.
2. A dog can be the agent of biting.
3. Biting takes a patient.
4. A man can bear a proper name.

Since ruling 7 the output also contains "a dog can bite a man", from which the second and third follow.

Chillán is excluded, because the span does not contain Bill. The man reaches Chillán only through Bill, and naming does not make the man and Bill one. Chillán remains in the body.

## 5. Semantic load

- Semantic load is the size of a span's canonical skeleton. The skeleton consists of typed pointers, modifiers, roles, force and affect. Load belongs to a span in its world, not to the span alone.
- It is distributed across all the span's glyphs, as a heap is in its grains, and counted in skeleton units, never glyphs.
- **The unit.** The unit is the independent choice: a part of the span that moves as one piece, that the body shows could have been otherwise, and whose change forces no other part to change.
- **Load as written.** The load of a span as written is the number of its independent choices.
- **Saying the same.** Two spans say the same when the rules the body states make them hold together, whatever the events. The body's particular events play no part in this.
- **Load in its world.** The load of a span in its world is the smallest load as written among the spans that say the same.
- **Assumptions.** Unless an assumption is named, only rules the records state can make two spans say the same.
- Paraphrase preserves load in its world: in a body that states arithmetic, "there is no largest prime" has the same load as "the primes are infinite." Everyday rewordings that rest on rules no record states are equated only under a named assumption.
- Consequences: a span said twice has the load of the span said once; affect and force count where a separate choice carries them.
- Difference is not quantity. "Rex bit the man" and "the dog bit the man" say different things, not more. "The man bit the dog" says no more than "the dog bit the man"; it only surprises more, and surprise is excluded.
- Consequence (derived by Claude, not stated by the owner): the equivalence of first-order sentences is undecidable (Church, 1936), so load in its world is well defined but not computable in general, only approximable, like Kolmogorov complexity. Load as written can be counted from the body.
- Open: the logic in which skeletons are written; whether "semantic charge" names the same quantity; and how to count choices, other than tense, that have no glyph of their own. Tense is a statement of time (section 6) and counts as one choice where the body shows it could have been otherwise.

## 6. Derivable, independent, and the exact limit

- Records contain the structure they make derivable, whether or not anyone derives it: gold exists below the earth without a miner, and Linear A says something although no one can read it.
- **Structure.** A structure is one complete way things could be: elements and the relations among them, with every question in the vocabulary answered.
- **Structure space.** A structure space is a declared set of structures, given by a vocabulary and the laws every structure in it obeys. A structure fits a body of records when everything the body states holds in it.
- **Items.** An item is one relation among elements. Kinds, names and kinds of occurrence are elements like any other. Belonging to a kind, being the same, "may" and "every" are relations. How many elements there are is also an item.
- **Derivable, excluded, independent.** Relative to a body and a structure space, an item is **derivable** if it holds in every structure of the space that fits the body, **excluded** if it fails in every one, and **independent** if it holds in some and fails in others.
- **Silence is not exclusion.** What the records neither state nor make derivable is not thereby excluded.
- **The default space.** By default the structure space admits no law that the records do not state. A narrower space is an assumption and must be named as one. The records can refute it and can never confirm it.
- **Possibility.** From an occurrence, a possibility for its kind. From a possibility for a kind, a possibility for each member, unless the records exclude it. A possibility with no witness in the records is not content.
- **Several participants.** An occurrence with several participants yields a possibility for their kinds together: from "Rex bit Bill", a dog can bite a man. The possibilities for each participant alone follow from it. No exception is made that the records do not state.
- **Time and place.** Moments and places are elements, and the time and place of an occurrence are participants like any other. An occurrence has the participants its records state. What holds with a participant holds also without it: if Rex bit Bill on Tuesday, Rex bit Bill. Tense is a statement of time: the past says that the moment is before the time of the knot where the text stands.
- **Elements the records do not mention.** A structure may contain elements the records never mention. A possibility for a kind holds for them as for any member: from a dog that barks, every dog may bark. That is not the law that every dog barks, which the records do not state.
- **Kinds.** A possibility passes through every kind the records state for an element. If Rex is a dog and an animal and Rex barks, and Tom is a cat and an animal, then Tom may bark: the records contain nothing that excludes it.
- **Sameness.** Whether two elements are the same is an item like any other. The records may state it, make it derivable, or leave it open.
- **Number.** How many elements there are is an item like any other. Where the records do not tell elements apart, they do not settle their number unless they state it.
- **Threshold.** The threshold of a class of items, in a structure space, is the least load of text that settles every item of the class, making each derivable or excluded. It is relative to the class and to the space.
- **Conflict.** Records conflict when no structure of the default space fits them all. No record is discarded and none is preferred. An item is derivable if it is derivable from every largest set of records that agree among themselves, excluded if it is excluded from every one, and independent otherwise. The conflict itself is content, reported under the records' labels.
- **Worlds within a body.** Inside a body, worlds are set apart by disagreement alone: they are its largest agreeing sets of records. A title or an attribution is a record like any other.
- **The mesh.** Where a text has words that point, it has a mesh. Each knot is a speaker, a time and a place. The text stands at a knot. Some words move it to another; others only reach from it. "I", "here", "now", the tenses and words like them are relations to the knot where the text stands. Each is one element wherever it occurs; what it reaches depends on the knot. Who speaks at a knot, when and where, and how two knots are ordered or joined, are items like any other. What is said takes from the knot only what its words take.
- **Pointing inside a body.** Pointing at records of a body selects its worlds that contain them. An item's status is then taken over those worlds alone. The records pointed at have no privilege in the body: nothing in a body is held fixed, a law no more than a report.
- **Scope.** Rules stated outright in the records are the case in which no further assumption is needed. No universal principle of induction is adopted. The structure space of natural language is not known.
- **Neptune:** derivable and stated in no record (Le Verrier, 1846).
- Consistent structures are all alike: Gondor, Genoveva's New Granada and Herschel's England. Records conflict, and no record carries a mark of its own authority (the Library of Babel).
- **The exact limit.** Nothing independent in the structure space can be obtained from the records with a guarantee. New records can move an item from independent to derivable or excluded, as the Maiden's hair did.
- **Self-location.** "I" reaches the speaker of the knot where the text stands. The records settle whom it reaches when every structure that fits them agrees, and leave it open otherwise. They always leave it open among elements that a symmetry of the body exchanges. There is one limit, and self-location is a case of it (Lewis's two gods).
- **Pointing.** A record that states whom "I" reaches is a record like any other. Pointing remains what axiom 3 says: it supplies actuality.

## 7. Central claim

Text contains the structure it makes derivable.

- **Scope.** The theory states what records fix and what no reader can obtain from them.
- **Recoding.** What records fix is unchanged by recoding. Which element answers to which across two encodings is fixed only for elements that no symmetry of the body moves.
- **Readers.** That readers extract what the records fix is not a claim of the theory. It belongs to the experimental programme, and each experiment states in advance what would count against it.
- **Motivation.** The sentence on infants, castaways and language models is motivation.

**The programme's claim, outside the theory.** Any learner that extracts structure from the same records arrives at the same structure, whatever its architecture or encoding, and extracting that structure is the origin of intelligence. Language models are what make the programme possible: they allow experiments that must never be run on humans.

## 8. The boundary (outside the core)

- **What a span means to a reader:** its content activated by a reader's storage. Text is inert without a reader, yet its content exists without one.
- **Coherence:** the graded relation between a span and a reader's storage: full, partial, or none (noise).
- **Pointing:** actuality (axiom 3). Self-location is treated in section 6, as a case of the limit.
- **Understanding as felt:** a qualia, outside the theory. Learning and qualia are byproducts. The theory sits at Marr's first level.
- **Reader's storage** (accepted definition): the structure a reader already holds, acquired from the records absorbed, against which a span coheres fully, partially, or not at all. It belongs to the reader, is built from records regardless of order, is held rather than merely available, and is neutral about actuality. It holds conflicts as conflicts and relabels without deleting. Two readers hold the same storage if they absorbed the same records and extracted the same structure from them.

## 9. Decisions log (28 September 2026)

1. Load belongs to the span's skeleton, distributed like a heap.
2. Load is counted in skeleton units, never glyphs.
3. Frequencies play no part in content.
4. Content exists in records whether or not anyone reads them. The theory's object is what records say.
5. The Cicero/Tully distinction is not relevant to the theory.
6. "Key" is renamed span; "lock" is renamed reader's storage. Both old terms are retired.
7. Every measurement is mechanical. No human participants: they make results depend on interpretation.
8. No patents (owner's position; software patents are prohibited in Chile).
9. (21 December 2026.) The theory is to be published as a book. The repository carries the documentation and what is needed to reproduce.
10. (21 December 2026.) Everything is open, the learner and the recipes for building training text included. The software is under the GNU General Public License, version 3, and everything else under Creative Commons Attribution-ShareAlike 4.0 (`LICENSE`, `NOTICE.md`): anyone may use and adapt the work with credit, and what is built from it is released on the same terms. The author is Sebastián Enrique Rodrigo.

### Revisions since 28 September 2026

- **17 December 2026. Ruling 1, what "derivable" means, adopted by the owner.** Section 6 now defines structure, structure space, the three statuses, the default space and possibility, in place of the earlier one-line definitions of derivable and independent. Open question 1 is answered in part. The clauses and the cases they decide are in `meaning_theory/RULINGS.md`.
- **18 December 2026.** The programme table in section 13 was brought up to date with the experiments completed since 28 September.
- **18 December 2026. Clause 1.9 of ruling 1, on conflicting records, adopted by the owner** and entered in section 6.
- **18 December 2026. Ruling 3, on load, adopted by the owner** and entered in section 5: load belongs to a span in its world; its unit is the independent choice; two spans say the same when the rules the body states make them hold together.
- **18 December 2026. Decision on truth by the owner**, entered in section 3: what is ordinarily called truth is a span's status in a body one points at; real life is the enormous such body; nothing lies beyond what the body settles.
- **18 December 2026. Ruling 2, what a span says, adopted by the owner** and entered in section 4: what follows from the body counts, a chain through an element outside the span is not a relation of the span, and naming does not make two elements one.
- **18 December 2026. Clauses 1.10 and 1.11 of ruling 1 adopted by the owner** and entered in section 6: a structure may contain elements the records never mention, and a possibility passes through every kind the records state.
- **21 December 2026. Ruling 4, on the claim about readers, adopted by the owner** and entered in sections 2 and 7: the theory states what records fix and what no reader can obtain from them; recoding changes nothing the records fix, and which element answers to which across two encodings is fixed only where no symmetry of the body moves it; that readers extract what the records fix belongs to the experimental programme. Open question 4 is answered.
- **21 December 2026. Ruling 5, on the wording of the limit, adopted by the owner** and entered in section 6: nothing independent can be obtained from the records with a guarantee; "I" is a name like any other, and the records settle whom it names or leave it open by the same rule as for any item; there is one limit, and self-location is a case of it. The sentence that self-location cannot be obtained from any records at all is withdrawn. Pointing supplies actuality, as axiom 3 says.
- **21 December 2026. Ruling 6, on empty elements, adopted by the owner** and entered in sections 4 and 6: an element has no content beyond its relations and is still one thing and not another; whether two elements are the same, and how many elements there are, are items like any other. With this the six rulings of the formal construction are made.
- **21 December 2026. Ruling 7, on items, adopted by the owner** and entered in section 6: an item is one relation among elements, and kinds, names and kinds of occurrence are elements; an occurrence with several participants yields a possibility for their kinds together.
- **21 December 2026. Ruling 8, on the threshold, adopted by the owner** and entered in section 6: the threshold of a class of items in a structure space is the least load of text that settles every item of the class.
- **21 December 2026. Ruling 9, on bodies, adopted by the owner** and entered in sections 4 and 6: a body is continuous and has no inner boundaries; which records make it up is given with the span; within a body the same glyphs are the same element; elements of two bodies are distinct until a record joins them; inside a body, worlds are its largest agreeing sets of records. A hypothesis of the programme was recorded with it (E20 in section 13).
- **21 December 2026.** E21, on the least number of worked examples, was added to the programme table in section 13 at the owner's instruction. The complete instructions for rung one were written to `rung_one/SPEC.md`, and those for the first stage of the proofs to `lean/SPEC.md`.
- **21 December 2026. Decisions 9 and 10 by the owner**, entered in the decisions log above: the theory in a book, documentation and reproducibility in the repository; and everything open under share-alike licences with attribution, the General Public License for the software and Creative Commons for the rest.
- **22 December 2026. Ruling 10, on pointing inside a body, adopted by the owner** and entered in section 6: pointing at records of a body selects its worlds that contain them, and an item's status is then taken over those worlds alone; the records pointed at have no privilege in the body. A law can therefore be set aside by a conflict as a report can. That an AI learns to discern by pointers and anchors belongs to the experimental programme.
- **25 December 2026. Ruling 11, on time and place, adopted by the owner** and entered in sections 5 and 6: moments and places are elements, and the time and place of an occurrence are participants like any other; an occurrence has the participants its records state; what holds with a participant holds also without it. No time is supplied where the records state none, and nothing continues by itself.
- **25 December 2026. Corollaries 5, 6 and 7, at the owner's word**, entered in `meaning_theory/RULINGS.md`: how load counts, with cases proposed for the owner on whether a record whose elements are counted already adds load; what records of single cases cannot confirm, which is how the second sentence of clause 1.5 is read; and the instrument, defined by computation from the records. Section 15 was rewritten for the last.
- **25 December 2026. Ruling 12, on the mesh, adopted by the owner** and entered in section 6: where a text has words that point, it has a mesh whose knots are a speaker, a time and a place; the text stands at a knot, and some words move it while others only reach from it; "I", "here", "now" and the tenses are relations to the knot; who speaks at a knot, when and where are items like any other; what is said takes from the knot only what its words take. The first sentence of clause 5.2 was replaced with it: "I" reaches the speaker of the knot. The same day, at the owner's request, a consistency pass was made; six readings await the owner's word, and eleven errors in what the assistant had written were corrected (`meaning_theory/RULINGS.md`).

## 10. Glossary and retired terms

**In use:** span, body, item, relational output (what a span says), semantic load, skeleton, record, record content, held and available, extraction (where intelligence belongs), pointing, structure, structure space, fits, label (an attribution drawn from records; carries no verdict), derivable, excluded, independent, default space, assumption, possibility, witness, conflict, independent choice, recoding, symmetry (of a body), threshold, mesh, knot, Neptune, reader's storage, coherence, capacity for understanding (outside the core).

**Retired:** key, lock, receptacle, socket, tomography, "projections of the world", default structure, minimal departure, orders or tower of meaning, fact, grounding, price of qualia (outside the theory).

## 11. Signature examples

- **Gondor:** a body says something with no pointing.
- **Genoveva** (Espinosa, *La tejedora de coronas*): conflict between records.
- **The Maiden of Llullaillaco:** independence; the body as a record; new records move structure from independent to derivable.
- **Clinton:** a boundary case, with thin relations in a reader's storage.
- **Rex and the dog:** keys that differ without either carrying more load.
- **"Colorless green ideas":** full load, no coherence in a standard body.
- **Linear B, Linear A and Voynich:** anchors (proper names survive translation) and whether a body says anything at all.
- **Le Verrier:** a Neptune; the telescope added only pointing.
- **Lewis's two gods:** the exact limit.

## 12. Open questions

1. Are the rules of derivation universal or carried by the structure? This is the hinge of the whole theory. E7, E8, E1a and E19 bear on it. Answered in part by ruling 1: the records carry the instances, the structure space carries what turns instances into a rule, and the reader carries neither. Still open: the structure space of natural language.
2. The logic of skeletons, which must cover commands, questions and affect.
3. Whether record content is always partial with respect to the structure space (Gödel).
4. The postulate's scope: infants and castaways as illustration only, or the testable claim restated as "every learner whose output can be read mechanically"? Answered by ruling 4: the sentence is motivation, and the claim about learners belongs to the experimental programme.
5. Whether "semantic charge" is the same as "semantic load".

## 13. Experiment programme

Full charters are in the Claude Doc. Status:

| ID | Experiment | Status |
| --- | --- | --- |
| E1 | Self-location | **Completed and passed** (see 13.1) |
| E1a | Where the rule lives: indexical exemplars | **Completed** (`E1a/`): identity control 15/15; no held-out or narrator recovery at this scale; owner-authorized post-freeze audit exception |
| E1a-long | E1a with extended training | **Completed** (`E1a_long/`): premises stored but not chained at 60,000 steps; the primary contrast missed α = 0.01 (p = 0.012) |
| E2 | Independent structure | Full charter not run. Exploratory pilot with E3 **completed** (`E23_pilot/`): independent items at chance, with equivalence established |
| E3 | Neptune recovery (the central claim) | Full charter not run. Pilot (`E23_pilot/`): direct recovery of derivable items not established (50.6% against 50.4% scrambled) |
| E4 | Held versus derived (direct against stepwise probes) | Proposed; make it central. Pilot diagnostics: stepwise scaffolding with the rule supplied reached 100% |
| E5 | Derivation depth | Exploratory |
| E6 | Maiden experiment (new channel in any medium) | Proposed |
| E7 | Convergence across learners | Proposed |
| E8 | Re-encoding and resegmentation | Proposed |
| E9 | Distant languages | Revise: generate artificial languages by program (no translators) |
| E10 | Decipherment curve (cipher of a known language) | Proposed |
| E11 | Real-language calibration | Revise: enciphered known languages only (no reference dictionaries) |
| E12 | Linear A threshold | **Accepted by the owner** |
| E13 | Khipu | Exploratory, or drop: its anchors rest on scholarly interpretation |
| E14 | Voynich across transcription alphabets | Proposed; can run any time |
| E15 | Voynich controls | Proposed |
| E16 | Voynich skeleton extraction | Conditional |
| E17 | Frequency invariance (decision 3) | Suggested, not chartered |
| E18 | Paraphrase invariance of load | Suggested, not chartered |
| E19 | Worlds with unusual rules (settles open question 1) | **Completed** (`E19/`): supports body-dependent extraction within the declared four-input finite family; early unblinding recorded |
| E19b | E19 across two encodings | **Completed** (`E19b/`): the full conjunction was not established; recovery 91% in prose against 67% and 58% in the second encoding |
| E20 | Merged elements: two worlds identical except for one record stating that two elements written alike are two | **Proposed 21 December 2026**, to be chartered after rung one. Tests the owner's hypothesis that part of what is called hallucination is a faithful reading of a continuous body (see `meaning_theory/RULINGS.md`) |
| E21 | Least worked examples: the smallest number of worked examples at which a learner recovers the rule of an E19 world, with and without one added record stating the rule outright, for an ordinary learner and for a looped one | **Proposed 21 December 2026**, to be chartered after rung one. E19's threshold under its named assumption is four worked examples; the learner was given 128. Tests whether the theory's levers move a real learner, and how near a looped learner comes to the threshold |
| A1–A4 | Skeleton deduplication, structural curriculum, abstention by derivability, efficiency benchmark | Suggestions, outside the theory's tests |

A human-learner experiment was proposed and **withdrawn** (decision 7).

### 13.1 E1 result

- Freeze digest `52cfac54c7f010976847e221796c395a02bca034e3df1e77cd24dff7aa0cecf1`. All 300 runs completed; audit passed; no errors. Both shards ran on one RTX 4060 Ti, with the owner's authorization, and nothing else changed.
- **N-gram:** symmetric condition 15/120 (p = 0.54), C1 15/15, C2 2/15. Prediction holds.
- **Transformer:** symmetric condition 12/120 (p = 0.83), mutual-information permutation p = 0.19, hidden-state probe 0.175 (p = 0.09; the closest call, to be watched), C1 15/15, C2 3/15. Prediction holds.
- The n-gram arm validates the pipeline only: its 90% tie rate follows from the design.
- **C2 was not recovered by either learner.** Two readings: the rule of indexical binding was never carried by the records, or the learner lacks capacity for a three-step derivation. E1a separates them and determines how E3 is rendered.
- **Scope:** E1 supports its specific prediction and validates the apparatus. It is not evidence for the exact limit in general.

### 13.2 Forks and endings

- **E1:** the apparatus is validated.
- **E2/E3:** the core dissociation, recovering Neptunes while independent items stay at chance.
- **E7/E8:** where the rules live.
- **E9–E11:** whether the results reach languages.
- **E14/E15:** whether a closed body says anything.

Possible endings:
1. The theory holds.
2. The limit holds but the claim fails (closest to Bender and Koller).
3. Extraction depends on the reader, and the postulate fails.
4. The limit fails.
5. The scope narrows to structure shared across languages.

Since ruling 4, endings 2 and 3 are outcomes of the experimental programme. The theory, which states what records fix, stands under either.

## 14. Position among related work

- **Bender and Koller (2020)** claim that a system trained only on form has a priori no way to learn meaning. Meaning, for them, is M ⊆ E × I, pairing forms with communicative intents. Their claim is non-identifiability by definition. This theory's claim concerns a different object, the relational structure among forms, so the two cannot contradict each other. They differ only over what "meaning" names.
- **Nearest empirical neighbours:**
  - latent multi-hop reasoning in models trained from scratch on synthetic facts, which needs a lot of data, sometimes grokking, and does much better with stepwise answers;
  - Treutlein and colleagues (2024), "inductive out-of-context reasoning", framed as a safety risk;
  - the platonic representation hypothesis;
  - Dębowski on power-law information and facts;
  - Solomonoff induction and Hutter.
- **Apparently new** (quick search only, not exhaustive): the paired dissociation between derivable and independent structure; the symmetric self-location test; invariance across learners and encodings used to locate the rules of derivation; the whole framed as a theory of what text says.
- **Lineage:**
  - Frege, sense and reference;
  - Carnap and Bar-Hillel, semantic information;
  - Lewis, modal realism and indexical actuality;
  - Perry, the essential indexical;
  - Hilbert, consistency as existence;
  - Saussure, value as difference;
  - Harris and Firth, the distributional hypothesis;
  - Tegmark, the mathematical universe;
  - Borges, "Tlön" and "The Library of Babel".

## 15. From theory to application

- **Trunk:**
  - E1 (done);
  - the core (E2, E3, E7, E8, E17, E19);
  - Rung 2, the instrument: a mechanical measure of what a text says, computed from the records as rulings 1 to 3 define it. Learners are measured against it; agreement across learners and encodings is a finding of the programme (E7), not its definition (corollary 7 in `meaning_theory/RULINGS.md`). The program of rung one is its first form, for a controlled language; for natural text it waits on segmentation and on the structure space of natural language.
- **Branch 1:** a learner needing far fewer records. Rung 3 is the target and the gap to the theoretical minimum. Rung 4 is the efficient learner (skeleton deduplication, structural curriculum, a search for an algorithm at Marr's second level), tested in toy worlds and then on BabyLM with mechanical BLiMP scoring. Its gate is the same content from about ten times fewer records at equal compute. Rung 5 is scale.
- **Branch 2:** the instrument as a tool, to value training data and to measure structural fidelity.
- **Branch 3:** closed corpora: a feasibility calculator, Voynich, Linear A.
- **The theory's special advantage:** it predicts. Freezing quantitative predictions of the gain at each model size before running, and then confirming them, is the strongest evidence a buyer can receive.
