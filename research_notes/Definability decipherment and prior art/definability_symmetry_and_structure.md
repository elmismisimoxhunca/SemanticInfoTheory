# What a body of sentences determines: definability, symmetry, self-location, structural underdetermination

**Revision 2 (verification pass).** In this pass:
- I checked every classical result against an open source and replaced the earlier "NOT READ; STANDARD RESULT" tags.
- I read the openly available primary papers and verified DOIs against Crossref or doi.org.
- I expanded the weak-discernibility discussion (§5).
- I added the graph-neural-network (GNN), Weisfeiler–Leman and equivariance literature (§7).

Reading-status legend:
- **[READ]**: I read the source's body, or the named sections of it, in this session.
- **[READ-SECTIONS x]**: I read only the named sections.
- **[READ-EXTRACT]**: I fetched the full page and queried it with targeted extraction prompts. Long SEP entries were truncated at about 100k characters. This counts as part of the body.
- **[READ-OCR]**: the only open copy is a scanned PDF. I OCR'd it with tesseract and read the OCR text. Quotations from these copies may contain OCR errors.
- **[ABSTRACT ONLY]**: I saw only the abstract or a search snippet.
- **[NOT READ; DOI verified]**: I found no open copy. The DOI was checked against Crossref (title and pages) or resolved at doi.org.
- **(inference)**: the mapping to the reader's theory is mine.

Open copies hosted on course or personal pages are third-party uploads of copyrighted scans. I name the host so the reader can choose a licensed route via the DOI.

Core open technical sources used throughout:
- **M. Bays, *Logik II: Model theory*** (lecture notes, Universität Münster, WS 2019–20), https://people.maths.ox.ac.uk/bays/repos/logikII-2019/logikII-en.pdf. [READ-SECTIONS 6, 7.21, 8.30, 10.12–10.13]
- **B. van den Berg, *Model theory* lecture slides, lecture 7** (Utrecht/UvA, 2012), https://staff.fnwi.uva.nl/b.vandenberg3/Onderwijs/Modeltheory_2012/slides_modeltheorie_lecture7.pdf. [READ; all 16 slides]
- **SEP, "First-order Model Theory"**, https://plato.stanford.edu/entries/modeltheory-fo/. [READ-EXTRACT]
- **SEP, "Classical Logic"**, https://plato.stanford.edu/entries/logic-classical/. [READ-EXTRACT §5]
- **SEP, "Gödel's Incompleteness Theorems"**, https://plato.stanford.edu/entries/goedel-incompleteness/. [READ-EXTRACT; first 100k of 120k chars]

Textbooks not opened (print or paywalled):
- Hodges, *Model Theory* (CUP 1993), ISBN 978-0-521-30442-9
- Chang & Keisler, *Model Theory* (3rd ed., Dover 2012), ISBN 978-0-486-48821-9
- Marker, *Model Theory: An Introduction* (Springer GTM 217, 2002), ISBN 978-0-387-98760-6
- Ebbinghaus & Flum, *Finite Model Theory* (Springer 1995), ISBN 978-3-540-60149-4. This ISBN is as cited by Wikipedia and was not checked further.

---

## 1. Definability: Beth, Padoa, Craig, Svenonius. Is "fixed by a theory" the same as "definable from it"?

### Takeaway
In classical first-order logic, Beth's theorem makes "fixed by the theory" exact. A relation symbol R is *implicitly* defined by T (models of T that agree on the rest of the vocabulary and the domain cannot differ on R) iff R is *explicitly* definable by an L-formula in every model of T. Svenonius's theorem gives the symmetry version: a relation on a structure is definable iff every automorphism of every elementary extension leaves it setwise invariant. Together these formalise the reader's "derivable vs independent structure" without further conditions. They fail over finite models (Gurevich 1984), and they concern entailment, not what a non-deductive learner outputs.

### Cited Findings
- **Beth's theorem (first-order).** Setting: L a language, M = L plus a new predicate R, T a theory in M. T *implicitly* defines R when two models of T that agree on L and on their domains cannot differ on R. T defines R *explicitly* if "there is a formula φ(x₁,…,xₙ) of L such that in every model of T" φ and R pick out the same tuples. "It is easy to see that if T defines R explicitly then it defines R implicitly" (this direction is Padoa's method read contrapositively). Beth's theorem is the converse: implicit definability implies explicit definability. — [SEP, First-order Model Theory §3.3](https://plato.stanford.edu/entries/modeltheory-fo/) [READ-EXTRACT]. An equivalent formulation for arbitrary L′-formulas is in [Wikipedia, Beth definability](https://en.wikipedia.org/wiki/Beth_definability) [READ-EXTRACT].
- **Original paper.** E.W. Beth, "On Padoa's Method in the Theory of Definition", *Indagationes Mathematicae* 15 (1953), pp. 330–339, DOI 10.1016/S1385-7258(53)50042-3. [NOT READ; DOI verified via Crossref]
- **Padoa's method.** To show R is *not* definable, exhibit two models of T that agree on L and the domain and differ on R. Beth's theorem makes this test complete for first-order logic: R is non-definable iff such a pair exists. — (inference from the Beth statement above; the SEP entry states only the easy direction explicitly.)
- **Craig interpolation (as stated in SEP).** Let L, M be first-order languages, T a theory in L and U a theory in M. Suppose "no (L ∪ M)-structure is both a model of T and a model of U". Then some sentence of L ∩ M is true in all models of T and false in all models of U. Lyndon's refinement adds a polarity condition. — [SEP, First-order Model Theory §3.3](https://plato.stanford.edu/entries/modeltheory-fo/) [READ-EXTRACT]. Originals: W. Craig, "Linear reasoning. A new form of the Herbrand–Gentzen theorem", *JSL* 22 (1957), pp. 250–268, DOI 10.2307/2963593; and "Three uses of the Herbrand–Gentzen theorem in relating model theory and proof theory", *JSL* 22 (1957), pp. 269–285, DOI 10.2307/2963594. [NOT READ; both DOIs verified via Crossref]
- **Failure over finite models.** "The theorem does not hold if both implicit and explicit definability are restricted to finite models." — [Wikipedia, Beth definability](https://en.wikipedia.org/wiki/Beth_definability) [READ-EXTRACT]. The result is attributed to Y. Gurevich (1984). Stolboushkin's LICS 1992 abstract says "Y. Gurevich's (1984) result that E.W. Beth's (1953) definability theorem fails for finite models is an immediate corollary" of his result on definability of linear order. — [Stolboushkin, "Axiomatizable classes of finite models and definability of linear order", LICS 1992](https://www.lfcs.inf.ed.ac.uk/events/lics/1992/Stolboushkin-Axiomatizableclasse.html) [ABSTRACT ONLY]. I did not locate or read Gurevich's 1984 source. Related result: n-variable first-order fragments lack even the weak Beth property for n ≥ 3. — [Andréka & Németi, arXiv:1409.5059](https://arxiv.org/abs/1409.5059) [ABSTRACT ONLY / snippet]
- **Svenonius's theorem (as stated in van den Berg's slides).** "Let A be an L-structure and R be a relation on A. Then the following are equivalent: (1) R is definable in A. (2) every automorphism of an elementary extension (B, S) of (A, R) leaves S setwise invariant."
  - (1) ⇒ (2): S is defined in B by the same formula.
  - (2) ⇒ (1): uses an ω-saturated, strongly ω-homogeneous elementary extension.
  - Supporting theorem: if (A, R) is ω-saturated and A is strongly ω-homogeneous, then R is definable in A iff every automorphism of A leaves R setwise invariant.
  - Key lemma: if (A, R) is ω-saturated and R is not definable, there are tuples a, b with the same type in A such that R(a) holds and R(b) fails.
  - "Definable" in the slides means definable by a formula, with no parameters mentioned.

  — [van den Berg, Model theory slides, lecture 7, slides 8–11](https://staff.fnwi.uva.nl/b.vandenberg3/Onderwijs/Modeltheory_2012/slides_modeltheorie_lecture7.pdf) [READ]
- **Original paper.** L. Svenonius, "A theorem on permutations in models", *Theoria* 25 (1959), pp. 173–178, DOI 10.1111/j.1755-2567.1959.tb00301.x. [NOT READ; DOI verified via Crossref. The DOI I gave in revision 1 was wrong.] Semenov & Soprunov give a combinatorial version with no elementary extensions: a relation is definable iff it is "almost preserved" by every permutation of sequences that almost preserves the structure's relations. — [arXiv:1301.2412](https://arxiv.org/abs/1301.2412) [ABSTRACT ONLY]
- **Hilbert-era background.** Implicit definition goes back to Gergonne. Pasch held that axioms give "*relations* between the concepts". — [SEP, Model Theory §2](https://plato.stanford.edu/entries/model-theory/) [READ-EXTRACT]
- **Independence means models disagree.** Gödel completeness, as in the SEP: "Let Γ be a set of sentences. If Γ is consistent, then Γ is satisfiable" (Theorem 20); soundness is Theorem 18. — [SEP, Classical Logic §5](https://plato.stanford.edu/entries/logic-classical/) [READ-EXTRACT]. Hence T ⊬ φ and T ⊬ ¬φ iff T ∪ {¬φ} and T ∪ {φ} both have models (inference, immediate from Theorems 18 and 20).

### Inferences
- (inference) The precise, unconditional (classical first-order) form of "a text contains the structure it makes derivable" is: the records fix R ⇔ R is explicitly definable from them ⇔ no pair of models (Padoa) disagrees on R. Read with "obtained" = "entailed", claim (1) follows from completeness and soundness alone, so the reader need not derive it.
- (inference) If "obtained" means "output by a learner", claim (1) is false as stated, because inductive learners output non-entailed conclusions. The defensible version: no procedure can obtain an independent φ *in a way that is correct in every model of the records*.
- (inference) Svenonius links claim (1) to symmetry: non-definability is always witnessed by an automorphism, but in a sufficiently saturated and homogeneous elementary extension, not necessarily in the given structure. Symmetry of a single world is therefore sufficient for non-determination but not necessary. A rigid world can still contain non-definable relations.
- (inference) The reader's synthetic worlds are finite, and Beth fails over finite models. For finite-world records, implicit determination (all *finite* models agree) does not guarantee an explicit definition. What is fixed and what is derivable can come apart there.

### Gaps
- I did not read the Svenonius paper. I did not check the relative-to-a-theory "finitely many defining formulas" form (as stated in Hodges) against an open source, so I dropped that form from this revision.
- Gurevich 1984 was not located. I have the attribution only through Stolboushkin's abstract and Wikipedia.

---

## 2. Symmetry and indiscernibility: automorphism invariance, its converses, Black's spheres. Is the symmetric self-location test an instance of a theorem?

### Takeaway
Yes, for the negative half. Automorphisms are elementary self-embeddings and so preserve every first-order-definable relation (van den Berg). More generally, isomorphic structures "share all model-theoretic properties" (SEP). So positions in one automorphism orbit cannot be separated by any formula. The converse (same type ⇒ same orbit) holds in the following cases:
- **Finite structures.** A finite structure is determined up to isomorphism by its theory (Bays, Remark 6.8).
- **Saturated structures.** These are strongly |M|-homogeneous (Bays, Prop. 10.13).
- **Countable ω-categorical structures.** Their countable models are saturated (Bays, Thm 8.30(C)).

Outside such hypotheses the converse fails. Black's two spheres is the philosophical counterpart of a non-trivial orbit.

### Cited Findings
- **Invariance lemma.** "Every elementary embedding from A to itself leaves all definable relations setwise invariant", and "automorphisms are elementary embeddings". — [van den Berg, slides 8–9](https://staff.fnwi.uva.nl/b.vandenberg3/Onderwijs/Modeltheory_2012/slides_modeltheorie_lecture7.pdf) [READ]. "If two structures are isomorphic then they share all model-theoretic properties." — [SEP, First-order Model Theory §1](https://plato.stanford.edu/entries/modeltheory-fo/) [READ-EXTRACT]. The pointwise form, M ⊨ φ(ā) ⇔ M ⊨ φ(σā), follows by applying the setwise statement to the relation defined by φ (inference).
- **Finite structures are categorical by their theory.** "Any finite structure is determined uniquely up to isomorphism by its theory" (Bays, Remark 6.8). By contrast, "No infinite structure is determined uniquely up to isomorphism by its theory" (Bays, Corollary 6.7). — [Bays, Logik II §6](https://people.maths.ox.ac.uk/bays/repos/logikII-2019/logikII-en.pdf) [READ-SECTIONS]. (Inference: applying Remark 6.8 to the expansions (M, ā) and (M, b̄) by constants shows that in a finite M, tuples with the same complete type are related by an automorphism.)
- **Ryll-Nardzewski (Bays, Theorem 8.30).** Let T be a complete countable L-theory with infinite models. The following are equivalent:
  - (A) T is ℵ₀-categorical.
  - (B1) For all n and M ⊨ T, Mⁿ has only finitely many definable subsets.
  - (B1′) There are finitely many formulas in n variables up to T-equivalence.
  - (B2) Every type is isolated.
  - (B3) |Sₙ(T)| < ℵ₀ for each n.
  - (C) Every countable model of T is saturated.
  - (D) Every countable model of T is prime.
  - (E) T has a countable model that is saturated and prime.

  — [Bays, §8.4](https://people.maths.ox.ac.uk/bays/repos/logikII-2019/logikII-en.pdf) [READ-SECTIONS]. Wikipedia adds the oligomorphic formulation: "finitely many orbits on Mⁿ for every n". It credits Engeler, Ryll-Nardzewski and Svenonius independently (1959). — [Wikipedia, Omega-categorical theory](https://en.wikipedia.org/wiki/Omega-categorical_theory) [READ-EXTRACT]
- **Saturated implies homogeneous.** Strongly κ-homogeneous means "any partial elementary map θ : M ⇢ M with |dom θ| < κ extends to an automorphism of M" (Bays, Def. 10.12). "If a structure M is saturated, it is strongly |M|-saturated" (Prop. 10.13, proved via Lemma 7.21: elementarily equivalent saturated structures of the same infinite cardinality are isomorphic). — [Bays, §10.4](https://people.maths.ox.ac.uk/bays/repos/logikII-2019/logikII-en.pdf) [READ-SECTIONS]. (Inference from 8.30(C) and 10.13: in a countable model of an ω-categorical theory, n-tuples with the same type lie in the same automorphism orbit, so orbits and types coincide.)
- **Homogeneous graphs.** A graph is ultrahomogeneous if every isomorphism between finite induced subgraphs extends to an automorphism. — [Wikipedia, Ultrahomogeneous graph](https://en.wikipedia.org/wiki/Ultrahomogeneous_graph) [READ-EXTRACT]
- **The general converse fails.** The van den Berg slides need ω-saturation and strong ω-homogeneity to go from "same type" to "automorphic". Without them, a non-definable relation may separate same-type tuples while no automorphism of the given structure moves one to the other. — [van den Berg, slides 9–10](https://staff.fnwi.uva.nl/b.vandenberg3/Onderwijs/Modeltheory_2012/slides_modeltheorie_lecture7.pdf) [READ]. I did not verify a specific named counterexample in an open source.
- **PII grades (Quine).**
  - Absolute discernibility: "no two objects satisfy exactly the same open sentences with one free variable".
  - Relative discernibility: the same with two free variables, in both orders.
  - Weak discernibility (Saunders 2003, 2006; Muller 2015): some irreflexive relation holds between them.

  — [SEP, Identity of Indiscernibles](https://plato.stanford.edu/entries/identity-indiscernible/) [READ-EXTRACT]
- **Black 1952.** M. Black, "The Identity of Indiscernibles", *Mind* 61 (1952), pp. 153–164, DOI 10.1093/mind/LXI.242.153 [NOT READ; DOI verified via Crossref]. Black imagines "a universe where there are only two iron spheres" that "share all their pure properties". Replies: Hacking 1975; weak discernibility (Saunders, Muller); Hawley 2009. — [SEP, Identity of Indiscernibles](https://plato.stanford.edu/entries/identity-indiscernible/) [READ-EXTRACT]

### Inferences
- (inference) The reader's symmetric-world result is what the invariance lemma predicts under three hypotheses:
  - (H1) An automorphism σ of the described world moves the narrator's position p to a position q ≠ p.
  - (H2) The distribution of records the learner sees is σ-invariant.
  - (H3) The learner is equivariant: it cannot exploit labels that break the symmetry, or if it uses random labels, their distribution is σ-invariant (see §7 on random features).

  Under H1–H3 the learner's output distribution over {p, q, …} is the same for every position in the orbit, so chance accuracy is forced. The experiment verifies that H1–H3 hold. It is not independent evidence for claim (2) in general.
- (inference) The theorem covers only orbit-mates. In a rigid world the narrator's position may be definable, and the records then fix which position it is. What remains is the de se link "I am that one", which is a different modelling claim (§3).
- (inference) For finite worlds the type/orbit correspondence is exact (Remark 6.8). So in finite synthetic worlds, "no formula separates p and q" iff "some automorphism maps p to q". The reader's symmetry test therefore captures exactly the first-order-indistinguishable positions. Two caveats: this holds only if the records are taken to express *all* first-order facts about the world, and weaker record languages (e.g. C², §7) have coarser indistinguishability classes than orbits.

### Gaps
- I did not produce a concrete open-source counterexample to "same type ⇒ automorphic" for an infinite non-homogeneous structure.

---

## 3. Self-locating (de se) content: Lewis, Perry, centered worlds, updating, and objections

### Takeaway
Lewis (1979) argues, without proving a theorem, that some knowledge is not propositional. His two gods "know every proposition that is true at their world" yet do not know which god they are. Their missing knowledge is the self-ascription of a property that one god has and his worldmate lacks. Perry (1979) argues that indexicals in action explanations are "essential": replacing them "destroys the force of the explanation". In the centered-worlds model, the non-entailment of self-location by world-propositions holds by construction. It is not a deep theorem. A "de se sceptic" minority (Cappelen & Dever 2013; Magidor 2015; also Millikan 1990, Devitt, Spencer, Stanley) holds that de se cases are "just opacity cases".

### Cited Findings
- **Lewis 1979, "Attitudes De Dicto and De Se"**, *Phil. Review* 88(4), pp. 513–543, DOI 10.2307/2184843. [READ; JSTOR scan hosted at [asc.ohio-state.edu](https://www.asc.ohio-state.edu/roberts.21/NYU/lewis.attitudes%20de%20dicto%20and%20de%20se.phil%20review.pdf); DOI verified]
  - Correspondence: "to any proposition there corresponds the property of inhabiting some world" where it holds, and "if a property belongs to some but not all inhabitants of some world, it corresponds to no proposition" (p. 516).
  - Two gods: "they know every proposition that is true at their world… Still I can imagine them to suffer ignorance: neither one knows which of the two he is" (pp. 520–521).
  - "if it is possible to lack knowledge and not lack any propositional knowledge, then the lacked knowledge must not be propositional" (p. 521).
  - "the de se subsumes the de dicto, but not vice versa" (p. 521).
  - Against Haecceitists: even if a god is "omniscient about all propositions, not only qualitative ones… there are still two different mountains in W where he might, for all he knows, be living", and "there is a kind of ignorance that cannot be remedied by any amount of self-location in logical space" (§V, p. 522 f.).
- **Perry 1979, "The Problem of the Essential Indexical"**, *Noûs* 13(1), pp. 3–21, DOI 10.2307/2214792. [READ; JSTOR scan hosted at [uvm.edu](https://www.uvm.edu/~lderosse/courses/lang/Perry(1979).pdf); DOI verified]
  - "These indexicals are essential, in that replacement of them by other terms destroys the force of the explanation, or at least requires certain assumptions to be made to preserve it."
  - Against the "concept" analysis of de re belief: "I can believe that I am making a mess, even if there is no concept α such that I alone fit α and I believe that α is making a mess."
  - Perry's term "locating beliefs" names this category.
- **De se scepticism (survey).** D. Morgan & L. Salje, "First-Person Thought", *Analysis* 80(1) (2020), pp. 148–163, DOI 10.1093/analys/anz089. [READ; accepted version at [White Rose](https://eprints.whiterose.ac.uk/151298/1/Recent%20Work%20on%20first-person%20thought.pdf)]
  - Sceptics "point out that that just seems to a special case of the more general point that how one acts depends not just on what things one is thinking about, but how one is thinking about them"; in slogan form, "de se cases are just opacity cases".
  - Cappelen & Dever (2013) and Magidor (2015) argue that a distinctive de se–action link would require the de se "to be involved in every explanation of action". They offer a recipe for "action without self-reference".
  - "Relatively few have found de se scepticism wholly convincing."
  - Cappelen & Dever (2013: 40) "need only claim the in-principle possibility". García-Carpintero (2017) holds that the need for the de se is "a deep contingent fact about human agency".
  - Note: the survey cites both "Magidor (2015)" and "Magidor (2016: 249)" for what appears to be the same paper. Its bibliography lists 2015.
- **Magidor, "The Myth of the De Se"**, *Philosophical Perspectives* 29 (2015), pp. 249–283, DOI 10.1111/phpe.12065. [READ in full on 21 December 2026, from a copy supplied by the owner; DOI verified via Crossref. Its bearing is recorded under ruling 5 in `meaning_theory/RULINGS.md`]
- **Cappelen & Dever, *The Inessential Indexical*** (OUP 2013), landing page https://academic.oup.com/book/5503. [NOT READ; the landing page did not render bibliographic data, and my earlier ISBN was from memory and is withdrawn]
- **Reduction attempts and updating.**
  - Decentering: Stalnaker 2008 (concedes haecceities are needed); Moss 2012.
  - Critics of decentering: Weber 2015, Pagin 2016, Torre 2018.
  - Conditionalization "famously sends propositions to certainty then keeps them there".
  - Sleeping Beauty: Elga 2000.
  - Jeffrey conditioning also fails for centered propositions: Kim 2009.
  - Recentering schemes: Kim, Meacham, Schulz, Schwarz. Decentering schemes: Halpern 2005, Meacham, Stalnaker, Moss. Restriction: Titelbaum 2013.

  — [SEP, Self-Locating Beliefs](https://plato.stanford.edu/entries/self-locating-beliefs/) [READ-EXTRACT; first 100k of 119k chars]
- **LLMs and self-location.** Berglund et al. 2023 define a model M as situationally aware if "(i) M knows the full development process… of models like M", "(ii) M is capable of recognizing which stage of the development process it is currently in", and "(iii) M's knowledge in (i) and (ii) is self-locating knowledge". They illustrate with an amnesiac Brad Pitt who reads about Brad Pitt but "lacks the self-locating knowledge that he is Brad Pitt". — [Berglund et al., "Taken out of context", arXiv:2309.00667, §2.1](https://arxiv.org/abs/2309.00667) [READ-SECTIONS 2.1]. Laine et al. 2024 (SAD benchmark) report that chat models beat base models on SAD but not on general knowledge. — [arXiv:2407.04694](https://arxiv.org/abs/2407.04694) [ABSTRACT ONLY]

### Inferences
- (inference) Lewis's correspondence gives the exact formal core. Let the content of records be a set of worlds. Then the property it corresponds to is had by *all* inhabitants of a world or by none, so it cannot distinguish worldmates. Claim (2) in its non-indexical form ("no non-indexical records yield self-location among worldmates") is therefore true by construction in the centered-worlds framework. It is an unconditional consequence of that modelling choice, not a deep theorem.
- (inference) The de se sceptics accept the cases but deny that they are special: going from a third-person to a first-person mode of presentation is one more opacity shift. On their view the reader's claim (2) becomes "records cannot supply the mode-of-presentation link", the same kind of gap as learning that Clark Kent is Superman. That link can be supplied *by records* if the records contain the identity statement in the relevant mode. For a learner, an identity statement in the self-mode is exactly a token the architecture binds to itself, which is the reader's "pointing".
- (inference) Lewis §V matters for the reader. Even granting haecceities (primitive thisness, i.e. non-qualitative propositions), knowing all propositions does not fix self-location. Claim (2) therefore does not depend on denying haecceities.

### Gaps
- I read no text by the de se sceptics themselves, only the survey.
- I found no formal theorem stronger than the centered-worlds construction.

---

## 4. Structure alone underdetermines: Newman, Putnam, Quine, Löwenheim–Skolem, Ramsey/Carnap, Lewis

### Takeaway
Newman (1928) proved the core fact in a single sentence. Given any aggregate A, "a system of relations between its members can be found having any assigned structure compatible with the cardinal number of A". So "the doctrine that only structure is known involves the doctrine that nothing can be known that is not logically deducible from the mere fact of existence, except… the number of constituting objects". Putnam's model-theoretic argument (1977/1980) generalises this with the completeness and Löwenheim–Skolem theorems. Lewis's "How to Define Theoretical Terms" (1970) declares the terms of a multiply realised theory "denotationless". Lewis's "Putnam's Paradox" (1984) answers Putnam with eligibility: "Only these elite things and classes are eligible to serve as referents". Read together:
- These results threaten structure as a determinant of *reference*. They do not threaten structure as *content*.
- Lewis's reply needs mind-independent "joints in nature", which the reader rejects.

### Cited Findings
- **Newman 1928**, "Mr. Russell's 'Causal Theory of Perception'", *Mind* 37(146), pp. 137–148, DOI 10.1093/mind/XXXVII.146.137. [READ; scan hosted at [eclass.uoa.gr](https://eclass.uoa.gr/modules/document/file.php/PHS772/Newman-Russell%27s%20causal%20theory.pdf); DOI verified]
  - "no important information about the aggregate A, except its cardinal number, is contained in the statement that there exists a system of relations, with A as field, whose structure is an assigned one. For given any aggregate A, a system of relations between its members can be found having any assigned structure compatible with the cardinal number of A. Thus the only important statements about structure are those concerned with the structure set up in A by a given, definite, relation."
  - "Any collection of things can be organised so as to have the structure W, provided there are the right number of them."
  - The only escape is to deny the proposition about relation-numbers, i.e. to restrict "Mr. Russell's own definition of a relation" as any class of tuples satisfying a propositional function.
- **Ramsey and Carnap sentences.**
  - Ramsey sentence: replace the theoretical symbols by variables and bind them with existential quantifiers, giving ∃X₁…∃Xₙ TC(n₁…nₖ, X₁…Xₙ).
  - Carnap sentence: TC^R → TC, the "analytic" part, with the Ramsey sentence as the synthetic part.
  - "TC is derivable from TC^R and A_T using modus ponens."

  — [SEP, Theoretical Terms in Science §4.1](https://plato.stanford.edu/entries/theoretical-terms-science/) [READ-EXTRACT]. The SEP does not state that the Carnap sentence has no non-trivial observational consequences. I withdraw that claim as unverified in this session.
- **Demopoulos & Friedman 1985**, "Critical Notice: Bertrand Russell's *The Analysis of Matter*…", *Phil. Sci.* 52, pp. 621–639, DOI 10.1086/289281 [NOT READ; DOI verified]. Quoted via SEP: "only cardinality questions are open to discovery!" — [SEP, Structural Realism](https://plato.stanford.edu/entries/structural-realism/) [READ-EXTRACT]. Replies (Melia & Saatsi 2006, Cruse 2005, Worrall & Zahar 2001, Ketland 2004, Ladyman 1998, Ladyman & Ross 2007, Ainsworth 2009) are as in revision 1, from the same SEP entry.
- **Lewis 1970**, "How to Define Theoretical Terms", *J. Phil.* 67(13), pp. 427–446, DOI 10.2307/2023861. [READ-OCR; scan at [andrewmbailey.com](https://www.andrewmbailey.com/dkl/How_to_Define_Theoretical_Terms.pdf); DOI verified]
  - A theory T may have "a unique realization, or no realization, or more than one realization". For a uniquely realized T, the first T-term "names the first component of the unique realization of T".
  - On multiple realization (p. 432 f.): "there seems to be no nonarbitrary way to choose one of the realizations. So either the T-terms do not name anything, or they name the components of an arbitrarily chosen one".
  - "I contend that we ought to say that the theoretical terms of a multiply realized theories are denotationless" (OCR text).
- **Putnam 1977, "Realism and Reason"**, *Proc. & Addresses APA* 50(6), pp. 483–498, JSTOR 3129784. [READ; JSTOR scan hosted at [princeton.edu course page](https://www.princeton.edu/~hhalvors/teaching/phi520_f2012/putnam1977.pdf)]
  - The argument: let T1 be an ideal theory, "complete, consistent, to predict correctly all observation sentences". Assume THE WORLD has infinitely many pieces and T1 says there are infinitely many things.
  - "by the completeness theorem (in its model theoretic form), T1 has a model of every infinite cardinality. Pick a model M of the same cardinality as THE WORLD. Map the individuals of M one-to-one into the pieces of THE WORLD, and use the mapping to define the relations of M directly in THE WORLD."
  - The result is a satisfaction relation SAT such that T1 "comes out true… provided we just interpret 'true' as TRUE(SAT)".
  - "a 'causal' theory of reference is not (would not be) of any help here: for how 'causes' can uniquely refer in [sic, scan text] as much of a puzzle as how 'cat' can". Page numbers in my Lewis 1979 quotations are the printed page markers of the scan.
- **Putnam 1980, "Models and Reality"**, *JSL* 45(3), pp. 464–482, DOI 10.2307/2273415. [NOT READ; DOI verified. The one open file I found ([adityadwarkesh.github.io](https://adityadwarkesh.github.io/jots/Models%20%26%20Reality%20(Putnam).pdf)) is a 2-page third-party summary, not the paper.]
- **SEP account of Putnam.** The realist "cannot distinguish the intended model… from non-standard interlopers". There is the permutation argument (cat*/mat*). Bays, Button, Taylor and others discuss the "just more theory" exchange. — [SEP, Challenges to Metaphysical Realism](https://plato.stanford.edu/entries/realism-sem-challenge/) [READ-EXTRACT]
- **Lewis 1984, "Putnam's Paradox"**, *Australasian J. Phil.* 62(3), pp. 221–236, DOI 10.1080/00048408412340013. [READ-OCR; scan at [andrewmbailey.com](https://andrewmbailey.com/dkl/Putnams_Paradox.pdf); DOI verified via Crossref. The DOI given in revision 1 was wrong.]
  - On "just more theory": "C is not to be imposed just by accepting C-theory… The constraint is not that an intended interpretation must somehow make our account of C come true. The constraint is that an intended interpretation must conform to C itself."
  - Eligibility (crediting G.H. Merrill): "Only an elite minority are carved at the joints… Only these elite things and classes are eligible to serve as referents. The world — any world — has the makings of many interpretations that satisfy many theories; but most of these interpretations are disqualified because they employ ineligible referents."
  - Lewis makes eligibility "a matter of degree": "Ceteris paribus, an eligible interpretation is one that maximises the eligibility of referents overall."
- **Löwenheim–Skolem (Bays, Theorem 6.5).** Let M be an infinite L-structure.
  - (i) Downwards: if A ⊆ M with |A| ≥ |L| + ℵ₀, then some N ⪯ M contains A with |N| = |A|.
  - (ii) Upwards: for any κ ≥ |L| + |M| there is N ⪰ M with |N| = κ.

  Corollary 6.6 ("Skolem's Paradox"): "If ZFC is consistent, it has a countable model." — [Bays §6](https://people.maths.ox.ac.uk/bays/repos/logikII-2019/logikII-en.pdf) [READ-SECTIONS]. The SEP version states the same hypotheses with κ = the number of formulas of L. — [SEP, First-order Model Theory §2](https://plato.stanford.edu/entries/modeltheory-fo/) [READ-EXTRACT]
- **Lewis's eligibility in secondary literature.** Eligibility is scored as "higher the more natural the semantic values it assigns". Objections: Williams 2007, Hawthorne 2007, Dorr & Hawthorne 2013, Schwarz 2014. — [SEP, Natural Properties](https://plato.stanford.edu/entries/natural-properties/) [READ-EXTRACT]
- **Quine's proxy functions** (Quine 1969 "Ontological Relativity"; 1992 *Pursuit of Truth*). The precise statement is still unverified: I opened no source text this session. The SEP Realism entry lists Quine 1969 but does not state the proxy-function argument.

### Inferences
- (inference) Newman's sentence is a theorem, and the reader can cite it directly. It is the strongest available formal statement of the claim that pure structure fixes nothing about the domain except cardinality. For the reader this articulates "elements are empty" rather than threatening it. It threatens only a wish for records to fix reference to a world, which the reader disclaims.
- (inference) Lewis 1970 gives the formal verdict on the symmetric narrator. Treat "the narrator" as a T-term. An automorphism moving the narrator's position yields multiple realizations, so on Lewis's policy the term is "denotationless". On Carnap's policy its denotation is "arbitrarily chosen". Either way the records do not fix it.
- (inference) Lewis 1984's escape depends on "objective sameness and difference in nature", which the reader treats as outside the theory. The only internal analogue is a learner's simplicity prior. By the reader's own claim (1) that prior is non-derivable added content. Putnam's own "just more theory" stance, on which any constraint is more theory, fits the reader's internalism better.

### Gaps
- I did not read Putnam 1980 (JSL) itself. Its relevant content is represented by Putnam 1977, which contains the same core model-theoretic argument.
- I did not verify Quine's proxy-function argument against text.

---

## 5. Implicit definition and existence; identity of places in symmetric structures; weak discernibility

### Takeaway
For first-order theories, Hilbert's "consistency suffices for existence" is a theorem: Gödel completeness, SEP Classical Logic Thm 20. "Elements are empty" plus distinct symmetric positions produces the Burgess/Keränen identity ("automorphism") problem. The literature divides as follows:
- **Ladyman (2005).** Distinct but indiscernible positions are still *weakly* discernible by irreflexive relations: n is −n's additive inverse but not its own, and i is −i's conjugate but not its own. So a relational criterion of identity can survive.
- **Button (2006).** Weak discernibility fails for "indistinguishables". In the edgeless two-vertex graph, any relation that holds between the two vertices also holds of each vertex with itself. Purely relational identity criteria then collapse distinct positions.
- **Leitgeb & Ladyman (2008).** Graph theory requires such objects. They conclude that identity and difference must be counted "among the very relations that the nodes in a graph bear to each other", i.e. as a primitive part of the structure.

The upshot for the reader: a symmetric world can be "purely relational" only if numerical identity/diversity counts as one of the relations.

### Cited Findings
- **Hilbert and Frege.** Hilbert (29 Dec 1899): "any theory can always be applied to infinitely many systems of basic elements". Frege held that consistency never guarantees existence and that "the sense of the axioms is by no means securely fixed". — [SEP, Frege's Controversy with Hilbert](https://plato.stanford.edu/entries/frege-hilbert/) [READ-EXTRACT]. Completeness: "If Γ is consistent, then Γ is satisfiable." — [SEP, Classical Logic §5, Thm 20](https://plato.stanford.edu/entries/logic-classical/) [READ-EXTRACT]
- **Structuralism.** Benacerraf 1965, "What Numbers Could Not Be", *Phil. Review* 74, p. 47 ff., DOI 10.2307/2183530 [NOT READ; DOI verified]: numbers as "positions in structures". The ante rem (Shapiro), eliminative and modal (Hellman) positions are as in revision 1. — [SEP, Structuralism in the Philosophy of Mathematics](https://plato.stanford.edu/entries/structuralism-mathematics/) [READ-EXTRACT]
- **The automorphism problem (Button 2006).** T. Button, "Realistic structuralism's identity crisis: A hybrid solution", *Analysis* 66(3), pp. 216–222. [READ; author post-print at [UCL Discovery](https://discovery.ucl.ac.uk/10091259/1/Button_%282006%29RSICWebArchive.pdf)]
  - Keränen's argument: "where a mathematical structure has a non-trivial automorphism, distinct indiscernible positions within the structure cannot be shown to be non-identical using only the properties and relations of that structure."
  - Burgess (1999) and Keränen (2001) examples: Z+ ("Additive inverses have all the same intrastructural properties"), the complex field (conjugates), and the Euclidean plane ("All points have the same intrastructural properties").
  - Ladyman's reply, per Button: "As Ladyman (2005: 220) notes, structurally indiscernible positions hold 'irreflexive two-place relation[s]' to each other. For example, n is −n's, but not its own, additive inverse." Button formalises a relational criterion (B): ∀x∀y(x = y ≡ ∀Y∀z(Y(x,z) ≡ Y(y,z))).
  - Indistinguishables: objects "possessing all the same properties as each other and with exactly the same relations to all objects (themselves included)". In the two-vertex edgeless graph, "every relation b has to c, it has to itself (and vice versa)". Hence "(B) wrongly tells us that b = c". Moreover, "When there are indistinguishable positions, it is clear that no intrastructural properties or relations will yield the distinctness of positions, whatever identity criterion we supply."
  - Against primitive identity: "accepting indistinguishables requires that identity facts are primitive". That raises an epistemic problem ("if we cannot know whether m and n are one object or two, we also cannot know whether m is one object, or three, or four") and a problem about objecthood. Button's "hybrid" solution treats such structures eliminativistically.
- **Keränen 2001**, "The Identity Problem for Realist Structuralism", *Philosophia Mathematica* 9(3), pp. 308–330, DOI 10.1093/philmat/9.3.308. [READ in full on 21 December 2026, from a copy supplied by the owner; DOI verified. Its bearing is recorded under ruling 6 in `meaning_theory/RULINGS.md`]
- **Burgess 1999**, review of Shapiro, *Notre Dame J. Formal Logic* 40(2), pp. 283–291, DOI 10.1305/ndjfl/1038949543. [NOT READ; DOI verified; the Project Euclid page did not render for automated retrieval]
- **Ladyman 2005**, "Mathematical structuralism and the Identity of Indiscernibles", *Analysis* 65(3), pp. 218–221, DOI 10.1093/analys/65.3.218. [READ in full on 21 December 2026, from a copy supplied by the owner; DOI verified via Crossref. Its bearing is recorded under ruling 6 in `meaning_theory/RULINGS.md`]
- **Leitgeb & Ladyman 2008**, "Criteria of Identity and Structuralist Ontology", *Philosophia Mathematica* 16(3), pp. 388–396 (online 2007), DOI 10.1093/philmat/nkm039. [READ; author-uploaded copy via a third-party host, [horreum.pages.dev](https://horreum.pages.dev/4.-System/Attachments/Leitgeb-Ladyman,-Structuralism--and--Identity.pdf); DOI verified]
  - The one-edge two-node graph G "may be viewed as the graph theoretic counterpart of Black's two-spheres universe". Its nodes are distinct because "they stand in the irreflexive (though symmetric) relation expressed by 'x is connected to y by an edge'".
  - For the edgeless G′: "there is no irreflexive relation that may be used to ground the identity or difference of the nodes in accordance with the weak version of PII, nor is there any need of doing so; in the eyes of the graph theorist, the two nodes in G′ are perfectly respectable mathematical objects for which it is determinately true that they are distinct".
  - They keep the slogan "There is no more to the individual nodes 'in themselves' than the relations they bear to each other", adding that "we have to count identity and difference of nodes among the very relations that the nodes in a graph bear to each other".
  - Conclusion: "the identity relation for positions in a structure is a relation that ought to be viewed as an integral component of a structure in the same way as, for example, the successor relation is an integral component of the structure of natural numbers."
  - Scope: this applies to "all other unlabelled graphs that contain at least two isolated nodes", and to graphs with "two distinct but isomorphic connected components".
- **Weak discernibility in physics, with objections.**
  - Saunders (2003, 2006): fermions in the singlet state are weakly discernible via the irreflexive relation "having opposite direction of each component of spin to". Muller & Saunders 2008 and Muller & Seevinck 2009 extend this to bosons (contested).
  - Circularity (French & Krause 2006; Hawley 2006, 2009): citing a relation presupposes individuated relata.
  - Ladyman & Bigaj 2010: weak discernibility "grounds" only numerical distinctness, not discernibility in the PII sense.
  - Muller (2011, 2015) proposes "relationals" as a category.

  — [SEP, Identity and Individuality in Quantum Theory](https://plato.stanford.edu/entries/qt-idind/) [READ-EXTRACT]

### Inferences
- (inference) For the reader's question, "do two positions related by an irreflexive symmetric relation count as distinct on a purely relational account?", the literature answers yes, with a qualification. If the world is like G (the positions bear an irreflexive relation to each other: adjacent, "left-of/right-of" pairs, opposite ends of a cycle), Ladyman's weak discernibility individuates them by relations alone, and "elements are empty" is consistent with their distinctness. The relation does not say *which* is which. Weak discernibility gives numerical diversity, not discernibility (Ladyman & Bigaj), and that is exactly why self-location remains open.
- (inference) If the world contains *indistinguishables*, as in G′ (isolated or non-interacting positions, or isomorphic disconnected components), no relation individuates them (Button). The reader then faces a forced choice:
  - (a) Count identity/difference as a primitive structural relation (Leitgeb & Ladyman). "Emptiness" is kept, but the relational base must include =.
  - (b) Accept that such a "world" has no fact about how many positions it has (Button's epistemic worry), and treat it eliminativistically.
- (inference) The reader's synthetic symmetric world should be checked against this: are the candidate narrator positions weakly discernible (related to each other) or indistinguishable? In either case the self-location result stands, because both cases lie within one orbit. The metaphysical story about why they are *two* differs.
- (inference) Lewis's two gods (§3) are weakly discernible worldmates. Lewis's point is that even complete propositional knowledge, haecceitistic propositions included, leaves self-location open. So weak discernibility, which secures numerical diversity, does not help with self-location. This matches the separation between claim (2) and the identity problem.

### Gaps
- I did not read Burgess directly; I know its content through Button and Leitgeb & Ladyman. Keränen and Ladyman 2005 were read in full on 21 December 2026 (see the entries above).
- I did not read Shapiro's replies (2006, 2008). Ladyman, Linnebo & Pettigrew 2012 ("Identity and discernibility in philosophy and logic", *Rev. Symb. Logic*), the most formal treatment of discernibility grades, was read in full on 21 December 2026 in the authors' version dated 5 October 2011, supplied by the owner. Its bearing is recorded under ruling 6 in `meaning_theory/RULINGS.md`.

---

## 6. Incompleteness, non-categoricity, and undecidability of equivalence

### Takeaway
"Content is always partial" splits into three distinct facts:
- **Non-categoricity.** "No infinite structure is determined uniquely up to isomorphism by its theory" (Löwenheim–Skolem). This holds even for complete theories.
- **Incompleteness.** Gödel–Rosser: any consistent, recursively axiomatizable theory containing, or interpreting, Robinson arithmetic Q is incomplete.
- **Finite categoricity.** "Any finite structure is determined uniquely up to isomorphism by its theory." In finite worlds, the only residual partiality is the automorphism orbits.

Church's theorem ("First-order predicate logic is undecidable") rules out any computable canonical form for first-order content.

### Cited Findings
- **First incompleteness theorem.**
  - Informal: "Any consistent formal system F within which a certain amount of elementary arithmetic can be carried out is incomplete" (§1.1).
  - Formal: "Assume F is a formalized system which contains Robinson arithmetic Q". If F is consistent, F ⊬ G_F; if F is 1-consistent, F ⊬ ¬G_F (§2.5).
  - Rosser: for a consistent formalized F containing Q, "neither R_F nor ¬R_F is provable in F" (§2.5).
  - Formalized means "The set of axioms is required to be finite or at least decidable" (§1.1).
  - "any system in which Q can be interpreted is guaranteed to be essentially incomplete" (§1.2.2).
- **Second theorem.** "Assume F is a consistent formalized system which contains elementary arithmetic. Then F ⊬ Cons(F)" (§3.1). It needs "something like PRA, at a minimum" for standard proofs (§1.2.1).
- **Church's theorem.** "First-order predicate logic is undecidable" (§4.2). Q is essentially undecidable (§4.2).

  — all three items above: [SEP, Gödel's Incompleteness Theorems](https://plato.stanford.edu/entries/goedel-incompleteness/) [READ-EXTRACT]. Original: A. Church, "A note on the Entscheidungsproblem", *JSL* 1 (1936), pp. 40–41, DOI 10.2307/2269326 [NOT READ; DOI verified].
- **Non-categoricity vs. finite categoricity.** Bays, Corollary 6.7 and Remark 6.8 (quoted in §2). — [Bays §6](https://people.maths.ox.ac.uk/bays/repos/logikII-2019/logikII-en.pdf) [READ-SECTIONS]
- **Compactness.** "A set Γ of sentences is satisfiable if and only if every finite subset of Γ is satisfiable" (Corollary 22). — [SEP, Classical Logic §5](https://plato.stanford.edu/entries/logic-classical/) [READ-EXTRACT]
- **Trakhtenbrot (1950).** "Satisfiability for finite structures is not decidable in first-order logic". For a vocabulary σ with at least one binary relation symbol, "The set of σ-sentences valid in all finite structures is not recursively enumerable." — [Wikipedia, Trakhtenbrot's theorem](https://en.wikipedia.org/wiki/Trakhtenbrot%27s_theorem) [READ-EXTRACT], citing Ebbinghaus & Flum, Th. 7.2.1.

### Inferences
- (inference) No computable canonical form exists for first-order content. Suppose a computable c satisfied c(φ) = c(ψ) iff ⊨ φ ↔ ψ. Then φ would be valid iff c(φ) = c(⊤), which decides validity and contradicts Church. Over finite structures the situation is worse: by Trakhtenbrot, finite validity, and hence equivalence over finite worlds, is not even semi-decidable. A reader working with finite synthetic worlds should note this. "The structure a text makes derivable" over finite worlds has no complete proof system, let alone a canonical form.
- (inference) Gödel incompleteness is not the relevant notion of partiality. The relevant notion is non-categoricity (Löwenheim–Skolem; Padoa pairs; automorphisms). In the finite case, records can be categorical and the residual partiality is exactly the orbit structure (§2).

### Gaps
- I did not verify a specific decidable fragment (e.g. monadic first-order logic) against a source in this session, so I dropped that claim.

---

## 7. ML symmetry results (2019–2026) and applications to language models

### Takeaway
The closest rigorous machine-learning analogue of the reader's claim (2) is in graph learning:
- Message-passing GNNs are bounded by colour refinement / 1-WL (equivalently, the logic C² / GC²). They cannot separate nodes that this test cannot separate, and so cannot separate nodes in the same automorphism orbit.
- Srinivasan & Ribeiro (ICLR 2020) prove that any structural node representation assigns identical values to nodes in the same orbit. They also prove that node embeddings, including random or "positional" ones, carry no information about an invariant target beyond the most-expressive structural representation.
- Random node initialisation (RNI) makes GNNs universal (Abboud et al. 2021), but the computed function remains "isomorphism invariant" *as a random variable*. Symmetry is broken per sample, never in distribution.

For language models, Merrill et al. (TACL 2021) prove that context-dependent denotations can make "emulation" of meaning from equality assertions impossible. I found no paper applying Beth/Svenonius definability or orbit arguments to what sequence models learn from text.

### Cited Findings
- **Grohe 2021, "The Logic of Graph Neural Networks"** (LICS 2021). [READ-SECTIONS I, V, VIII–XI; [arXiv:2104.14624](https://arxiv.org/abs/2104.14624)]
  - The k-dimensional WL algorithm "is an equivalence test for the (k+1)-variable counting logic C^{k+1}". Its goal is that tuples "that are structurally different (formally: belong to different orbits of the automorphism group) should eventually receive different colours", but "Cai, Fürer and Immerman [11] … this goal cannot always be reached."
  - Theorem V.3 (Cai–Fürer–Immerman): "For every k ≥ 3 there are non-isomorphic 3-regular graphs of order O(k) that wl_k does not distinguish."
  - Corollary V.9: wl_k does not distinguish G, G′ iff they "satisfy the same C^{k+1}-sentences". At the node level, colour refinement corresponds to the guarded fragment GC² (Thm V.10).
  - Theorem VIII.1 (credited to Morris et al. 2019 and Xu et al. 2019): for a vertex invariant ξ computed by a d-layer GNN, "cr^(d) refines ξ". A GNN cannot separate vertices that d rounds of colour refinement do not separate.
  - Theorem IX.3 (credited to Barceló et al. 2020): every Boolean or unary query expressible in C² is expressed by some GNN with global readout.
  - RNI: "The computation of a GNN with RNI is no longer deterministic but becomes a random variable. Note that this random variable is isomorphism invariant." The mechanism is that "random initialisation with high probability provides each node v with a unique identifier".
  - Theorem XI.1 (Abboud et al.): "For unary query Q and every n ≥ 1 there is a GNN with RNI that expresses Q on graphs of order at most n". Q here is an isomorphism-invariant query, expressed with bounded error probability.
  - Remark X.2: "n-dimensional Weisfeiler-Leman characterises graphs of order n up to isomorphism".
- **Srinivasan & Ribeiro 2020, "On the Equivalence between Positional Node Embeddings and Structural Graph Representations"** (ICLR 2020). [READ-SECTIONS 2–3; [arXiv:1910.00452](https://arxiv.org/abs/1910.00452)]
  - Def. 6: vertices in the same automorphism orbit are "isomorphic".
  - Def. 8: a structural node representation Γ is permutation-equivariant and "for any two isomorphic nodes u, v ∈ V, Γ(u, A, X) = Γ(v, A, X)".
  - Lemma 1: two nodes have the same most-expressive structural representation "iff u and v are isomorphic nodes".
  - Theorem 2: for targets Y satisfying their Theorem 1 conditions (permutation invariance), Y is conditionally independent of any node embedding Z given the most-expressive structural representation, i.e. "node embeddings carry no information beyond that of structural representations". Their food-web example: lynx and orca "must have the same structural representation".
- **Abboud, Ceylan, Grohe & Lukasiewicz 2021, "The Surprising Power of GNNs with Random Node Initialization"** (IJCAI 2021). [READ-SECTIONS 1–2; [arXiv:2010.01179](https://arxiv.org/abs/2010.01179)] Message-passing networks (MPNNs) are "at most as powerful as the Weisfeiler-Leman (1-WL) graph isomorphism heuristic". MPNNs with RNI are proved "universal, while being permutation-invariant in expectation".
- **Primary sources I did not read** (downloaded but not read beyond Grohe's citations): Xu et al. 2019 ([arXiv:1810.00826](https://arxiv.org/abs/1810.00826)); Morris et al. 2019 ([arXiv:1810.02244](https://arxiv.org/abs/1810.02244)); Barceló et al. 2020 (ICLR; the graded-modal-logic / C² characterisation, known via Grohe and a search snippet); Sato, Yamada & Kashima 2021 (SDM; random features, via Grohe).
- **Further recent work** [ABSTRACT ONLY / snippet]:
  - GNN expressivity with node identifiers: [arXiv:2601.21882](https://arxiv.org/abs/2601.21882).
  - Random-feature MPNNs across graph sizes are not size-uniformly universal: [arXiv:2610.12809](https://arxiv.org/abs/2610.12809).
  - Survey of formal-language expressivity of transformers (Strobl et al.): [arXiv:2311.00208](https://arxiv.org/abs/2311.00208).
- **Merrill, Goldberg, Schwartz & Smith 2021, "Provable Limitations of Acquiring Meaning from Ungrounded Form"**, *TACL* 9, pp. 1047–1060, DOI 10.1162/tacl_a_00412. [READ-SECTIONS 3–5; [arXiv:2104.10809](https://arxiv.org/abs/2104.10809); DOI verified]
  - Def. 1 (strong transparency): for all e and contexts κ, either ⟦e | κ⟧ = ⟦e | λ²⟧ ≠ ∅ or ⟦e | κ⟧ = ∅. Informally, "each e has a well-defined denotation that exists independent of context".
  - Def. 2: the assertion oracle ℵ_L(e, e′ | κ) is 1 iff ⟦e | κ⟧ = ⟦e′ | κ⟧.
  - Def. 3: ℵ-emulation means an oracle Turing machine μ produces representations from which a Turing machine δ decides equivalence in every context.
  - Theorem 1: "TRANSPARENT is ℵ-emulatable."
  - Theorem 2: "L_EQ is not ℵ-emulatable". Here L_EQ = {L_m | m ∈ ℕ ∪ {∞}} consists of Python-like languages in which a constant M denotes the hidden m. No finite set of assertion queries separates L_∞ from L_{m′} with m′ beyond the queried contexts, and the proof notes that this holds "Even if δ is an arbitrary function".
  - Their footnote: denotations "depend only on the linguistic context κ rather than any external world state".
- **Piantadosi & Hill 2022, "Meaning without reference in large language models"** ([arXiv:2208.02957](https://arxiv.org/abs/2208.02957)). [READ-SECTIONS, partial] Meaning arises from "conceptual role", which is "defined by the relationships between internal representational states". Reference is treated as "just one (optional) aspect of a word's full conceptual role", and "Text provides such clues to conceptual role because human conceptual roles generated the text."
- **Other 2020–2026 items, ABSTRACT ONLY:**
  - Arai & Tsugawa, inferentialism ([arXiv:2412.14501](https://arxiv.org/abs/2412.14501)).
  - Millière & Buckner, philosophical introduction to LMs ([arXiv:2401.03910](https://arxiv.org/abs/2401.03910)).
  - Williams 2025, structural correspondence is not sufficient for content ([arXiv:2506.16370](https://arxiv.org/abs/2506.16370); author attribution from snippet).
  - Li et al. 2024 TACL, LM/vision embedding isomorphism ([ACL Anthology](https://aclanthology.org/2024.tacl-1.68.pdf)).
  - LLM indexicals ([arXiv:2506.01089](https://arxiv.org/html/2506.01089v1)).
  - SAD ([arXiv:2407.04694](https://arxiv.org/abs/2407.04694)).
- **Search outcome.** A search for model-theoretic definability or automorphism impossibility arguments about what sequence models learn from text found none. It found only the transformer-expressivity literature (logic, automata, circuits), which addresses what transformers *recognise*, not what training text *determines*.

### Inferences
- (inference) Srinivasan & Ribeiro's Theorem 2 together with Grohe's RNI remark is the clearest formal counterpart of the reader's claim (2) and of the symmetric-world result. For any permutation-invariant task, nodes in one orbit get the same structural representation. Adding random identifiers breaks symmetry only per sample: the output distribution stays invariant. A learner asked "which orbit-mate is the narrator?" is therefore at chance *in expectation*, even with random symmetry-breaking features. This is the reader's empirical finding stated as a theorem, under the hypothesis that the target and the data distribution are permutation-invariant.
- (inference) Pointing corresponds to a *non-invariant* input: a feature or token attached to one node by something outside the structure (a designated label, a system prompt binding "you"). In GNN terms it is a node marker that the target depends on. In Lewis's terms it is the center of a centered world. Neither framework derives this marker from structure. Each takes it as given.
- (inference) The WL/C² results add a refinement the reader should note. Practical learners may be strictly *coarser* than orbits: they fail to separate non-automorphic positions that 1-WL cannot separate (Cai–Fürer–Immerman). The reader's bound "nothing beyond the derivable" is then not tight for such learners. Their limit is C²/GC²-definability, not full first-order definability.
- (inference) Merrill et al.'s Theorem 2 is an ML-side analogue of Padoa's method. Two languages (models) agree on every finite set of assertion queries but differ on denotation, so no procedure that uses only those assertions can recover the difference. Their positive Theorem 1 says that when meaning is context-independent (strongly transparent), equality assertions suffice. The failure in Theorem 2 comes from a hidden parameter (M) that no finite set of queries pins down. That is closer to the reader's claim (1) (independence) than to claim (2) (indexicals): context-dependence is how the problem is set up, but what blocks emulation is the hidden value.

### Gaps
- I read Xu et al. 2019, Morris et al. 2019 and Barceló et al. 2020 only through Grohe's restatements.
- I found no 2020–2026 paper that formalises self-location or indexicality for LLMs as a definability or orbit result. The situational-awareness papers define self-locating knowledge informally.
