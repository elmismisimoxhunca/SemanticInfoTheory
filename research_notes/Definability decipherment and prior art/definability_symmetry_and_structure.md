# What a body of sentences determines: definability, symmetry, self-location, structural underdetermination

Reading-status legend used throughout:
- **[READ-EXTRACT]**: full page fetched and queried with a targeted extraction prompt. The first ~100k characters were covered (long SEP entries were truncated past that point, as noted). This counts as reading part of the body, not a cover-to-cover read.
- **[ABSTRACT ONLY]**: only the abstract page or a search snippet was seen.
- **[NOT READ; STANDARD RESULT]**: a classical theorem stated from standard textbook knowledge. No source text was opened in this session. The statement is given carefully, but the reader should verify it against the cited textbook (ISBN given). DOIs marked "(from memory, verify)" were not checked against the publisher.

Standard textbooks referred to below: W. Hodges, *Model Theory* (CUP 1993, ISBN 978-0-521-30442-9) and *A Shorter Model Theory* (CUP 1997, ISBN 978-0-521-58713-6); C.C. Chang and H.J. Keisler, *Model Theory* (3rd ed., Dover 2012, ISBN 978-0-486-48821-9); D. Marker, *Model Theory: An Introduction* (Springer GTM 217, 2002, ISBN 978-0-387-98760-6). None of them was opened in this session. They are all paywalled or print, except that Chang–Keisler is cheap in Dover.

---

## 1. Definability: Beth, Padoa, Craig, Svenonius. Is "fixed by a theory" the same as "definable from it"?

### Takeaway
Beth's theorem makes "fixed by the theory" precise, and it holds unconditionally in classical first-order logic. A symbol P is *implicitly* defined by T (any two models of T that agree on the other vocabulary agree on P) iff P is *explicitly* definable from the other vocabulary modulo T. Svenonius's theorem recasts the same notion as invariance under automorphisms (of reducts, or of elementary extensions). Together they give an exact, symmetry-based formalisation of the reader's "derivable vs independent structure". The equivalence fails in finite-model semantics and in many stronger logics, and it says nothing about learners that are not deductive.

### Cited Findings
- **Beth's definability theorem (first-order).** Let T be a theory in L′ ⊇ L and φ a formula of L′. The following are equivalent. (i) *Implicit:* for any models A, B of T with the same L-reduct, A ⊨ φ[a] iff B ⊨ φ[a] for all tuples a. (ii) *Explicit:* φ is equivalent modulo T to some L-formula ψ. First proved in Beth 1953, "On Padoa's Method in the Theory of Definition" (DOI 10.1016/S1385-7258(53)50042-3). — [Wikipedia, Beth definability](https://en.wikipedia.org/wiki/Beth_definability) [READ-EXTRACT]
- **Hypothesis sensitivity.** "The theorem does not hold if both implicit and explicit definability are restricted to finite models." — [Wikipedia, Beth definability](https://en.wikipedia.org/wiki/Beth_definability) [READ-EXTRACT]
- **Padoa's method (1900).** To show P is *not* definable from L in T, exhibit two models of T with the same L-reduct that interpret P differently. Beth's theorem shows this method is *complete* for first-order logic: whenever P is not definable, such a pair of models exists. — [NOT READ; STANDARD RESULT] (Beth 1953 title as above; Hodges 1993, chapter on interpolation and definability)
- **Craig interpolation (Craig 1957, J. Symbolic Logic 22, DOI 10.2307/2963593 (from memory, verify)).** If φ ⊨ ψ in first-order logic, there is a sentence θ using only non-logical symbols common to φ and ψ such that φ ⊨ θ and θ ⊨ ψ. Degenerate cases are handled with ⊥/⊤ or equality, depending on the formulation. Beth's theorem is a standard corollary of Craig's. — [NOT READ; STANDARD RESULT] (Chang–Keisler; Hodges)
- **Svenonius (1959, "A theorem on permutations in models", *Theoria* 25).** One standard formulation: a relation R ⊆ Mⁿ is first-order definable (without parameters) in M iff every automorphism of every elementary extension of M preserves (the extension of) R. A second formulation is relative to a theory. Suppose P is invariant under all automorphisms of the L-reducts of all models of T. Then T proves that P is defined by one of *finitely many* L-formulas. This is "piecewise" definability, and Beth's theorem follows from it. — Statement and the Beth-as-consequence remark come from a search summary [ABSTRACT ONLY] of [Semenov & Soprunov, "A Combinatorial Version of the Svenonius Theorem on Definability" (arXiv:1301.2412)](https://arxiv.org/abs/1301.2412). The abstract confirms that the theorem "describes the (first-order) definability in a structure in terms of permutations preserving the relations of elementary extensions" [ABSTRACT ONLY]. Exact hypotheses should be checked in Hodges 1993 or in Svenonius's paper (paywalled at Wiley; DOI not verified).
- **Semenov–Soprunov combinatorial version.** A relation is definable in a structure iff it is "almost preserved" by all permutations of sequences over the original structure that almost preserve the structure's relations. This removes any reference to elementary extensions. — [arXiv:1301.2412](https://arxiv.org/abs/1301.2412) [ABSTRACT ONLY]
- **Gergonne, Pasch, Hilbert.** "Implicit definition" goes back to Gergonne. Nineteenth-century mathematicians concluded that axioms "only partially define" their terms. Pasch held that axioms give "*relations* between the concepts" rather than fixing meanings. — [SEP, Model Theory](https://plato.stanford.edu/entries/model-theory/) [READ-EXTRACT]
- **Independence and models (Gödel completeness, 1930).** T ⊬ φ and T ⊬ ¬φ iff both T ∪ {φ} and T ∪ {¬φ} have models. So "logically independent of the records" means exactly that the records' models disagree on φ. — [NOT READ; STANDARD RESULT]

### Inferences
- *(Inference)* Beth and Svenonius give a precise, unconditional (classical first-order) version of the reader's "a text contains the structure it makes derivable". Something is *fixed by* the records exactly when it is *explicitly definable* from the vocabulary they constrain. Equivalently (Svenonius), it is invariant under every symmetry of every model of the records. "Independent" structure is exactly what some pair of models (Padoa) disagrees on. This is the existing rigorous core of the reader's claim (1).
- *(Inference)* Claim (1), "nothing logically independent of the records can be obtained from them", is a tautology once "obtained" is read as "entailed". By completeness it holds unconditionally for first-order logic and needs no further derivation. It becomes substantive, and false as stated, if "obtained" means "reliably produced by a learner". Inductive learners routinely output non-entailed conclusions using priors or inductive bias (generalisation). The defensible version is: no learner can obtain an independent φ *in a way that is guaranteed correct in every model of the records*. Any bias-driven guess is wrong in some model.
- *(Inference)* Svenonius makes the link between the reader's two claims exact. Non-definability is witnessed by automorphisms, but generally only in elementary extensions or other models, not in the given structure. A rigid single world (no non-trivial automorphisms) can still contain non-definable elements, since uncountably many subsets cannot all be definable by countably many formulas. So symmetry *of one world* is sufficient for indeterminacy but not necessary.
- *(Inference)* Beth fails over finite models, and the reader's synthetic worlds are finite. Any claim of the form "fixed ⇔ derivable" for finite-world records must therefore be stated with care. In finite structures every element-orbit fact is first-order expressible (see §2), but implicit-over-finite-models does not imply explicit.

### Gaps
- I did not open the Svenonius paper or Hodges's statement. The exact formulation (with or without parameters, all elementary extensions vs. a sufficiently saturated one) needs checking.
- Craig/Beth for logics beyond first-order (second-order logic fails interpolation; fragments such as guarded logics have their own results) was not researched in this session.

---

## 2. Symmetry and indiscernibility: automorphism invariance, its converses, Black's spheres. Is the symmetric self-location test an instance of a theorem?

### Takeaway
Yes. The negative half is a theorem with very weak hypotheses. Automorphisms preserve satisfaction of every formula, in first-order logic and in any isomorphism-invariant logic (second-order, infinitary). So elements in one automorphism orbit cannot be separated by any description. The converse (same formulas ⇒ same orbit) holds for finite structures, countable homogeneous structures (including countable saturated ones) and countable ω-categorical structures, but not in general. Black's two spheres is the philosophical counterpart of a non-trivial orbit.

### Cited Findings
- **Automorphism invariance lemma.** If σ is an automorphism of M, then for every formula φ(x̄) and tuple ā: M ⊨ φ(ā) iff M ⊨ φ(σā). The proof is a routine induction on formulas. It extends to any logic whose satisfaction is preserved by isomorphism. — [NOT READ; STANDARD RESULT] (Marker 2002, ch. 1; Hodges 1993)
- **Converse in finite structures.** If M is finite and (M, ā) ≡ (M, b̄) (same first-order type), then some automorphism of M sends ā to b̄. Reason: a finite structure in a finite language is described up to isomorphism by one first-order sentence, so its expansions by constants are too. — [NOT READ; STANDARD RESULT]
- **Converse in ω-categorical structures (Engeler, Ryll-Nardzewski, Svenonius 1959).** For a countable complete theory T with infinite models, the following are equivalent: T is ω-categorical; every (equivalently some) countable model has an *oligomorphic* automorphism group ("finitely many orbits on Mⁿ for every n"); T has finitely many n-types for each n; every n-type is isolated; there are finitely many formulas in n free variables up to T-equivalence. Countably infinite structures that are homogeneous over a finite relational language are ω-categorical. — [Wikipedia, Omega-categorical theory](https://en.wikipedia.org/wiki/Omega-categorical_theory) [READ-EXTRACT]. Caveat: the page does not itself state "n-types = orbits on n-tuples". That fact follows from the countable model being atomic and hence homogeneous [NOT READ; STANDARD RESULT].
- **Homogeneous structures.** A structure is (ultra)homogeneous if every isomorphism between finite substructures extends to an automorphism. The graph-theoretic version requires this for induced subgraphs of every finite size. — [Wikipedia, Ultrahomogeneous graph](https://en.wikipedia.org/wiki/Ultrahomogeneous_graph) [READ-EXTRACT]. In countable ω-homogeneous models (e.g. countable saturated models), tuples with the same complete type are in the same orbit. — [NOT READ; STANDARD RESULT] (Marker ch. 4)
- **Converse fails in general.** In non-homogeneous models, two elements can realise the same complete type without being automorphic. The type-vs-orbit gap is what saturation and homogeneity close. — [NOT READ; STANDARD RESULT]
- **PII formulations (Quine).** Absolute discernibility: "no two objects satisfy exactly the same open sentences with one free variable". Relative discernibility uses two free variables in both orders. Weak discernibility (Saunders 2003, 2006; Muller 2015): some irreflexive relation holds between them. — [SEP, Identity of Indiscernibles](https://plato.stanford.edu/entries/identity-indiscernible/) [READ-EXTRACT]
- **Black 1952 (Mind, DOI 10.1093/mind/LXI.242.153, from memory, verify).** "A universe where there are only two iron spheres" alike in all qualities, which "share all their pure properties, both intrinsic and extrinsic". This is the most influential argument against PII. Replies: Hacking 1975 (we cannot tell two spheres from one sphere at a distance from itself); weak discernibility (Saunders, Muller), which the SEP says does not touch the absolute version; scattered-object reply (Hawley 2009). — [SEP, Identity of Indiscernibles](https://plato.stanford.edu/entries/identity-indiscernible/) [READ-EXTRACT]. The SEP entry does not discuss automorphisms.

### Inferences
- *(Inference)* The reader's symmetric-world experiment instantiates the invariance lemma under these hypotheses:
  - (H1) the world-as-described has an automorphism σ moving the narrator's position p to another position q;
  - (H2) everything the learner receives (the record distribution) is invariant under σ, i.e. the text is a function of the isomorphism type plus at most σ-invariant noise;
  - (H3) the learner's map from inputs to an answer about positions is equivariant, so it cannot use position labels that break the symmetry.

  Under H1–H3 the learner's posterior over {p, q, …} is uniform, and chance-level accuracy is *forced*. The experiment therefore checks that the implementation respects H1–H3 more than it tests a hypothesis. It is a good sanity check, not independent evidence for the general claim (2).
- *(Inference)* The theorem supports only the *symmetric* case of claim (2). In a rigid world, the narrator's position may be first-order definable ("the unique x with φ(x)"). The records then do fix which position the narrator occupies. What they still cannot supply is the de se link "I am the φ". That is Lewis's two-gods point (§3), and it is a different, modelling-level claim, not a consequence of automorphism invariance.
- *(Inference)* An indexical in the records ("I", "this narrator", or a token that the learner's architecture treats as referring to itself) breaks H2 or H3. In the reader's terms, that is exactly how "pointing" enters.

### Gaps
- I found no paper that explicitly frames symmetric-world self-location tests for learners as an instance of the invariance lemma. Equivariance results in geometric deep learning (invariant networks cannot separate orbit-mates) are the natural ML analogue but were not researched here.

---

## 3. Self-locating (de se) content: Lewis, Perry, centered worlds, updating, and objections

### Takeaway
The standard formal treatment (Lewis 1979) models self-locating content as sets of *centered* worlds (world, individual, time). A non-centered proposition is a set of worlds and so cannot separate centers within a world. Lewis's two gods, who "know every true possible-worlds proposition" yet do not know which god they are, is an argument rather than a theorem. Under the centered-worlds model the "result" is immediate by construction. There is no deep unconditional theorem. A live opposition (Millikan; Cappelen & Dever; Magidor; decentering views of Stalnaker and Moss) denies that de se is special or tries to reduce it to de dicto content plus haecceities.

### Cited Findings
- **Lewis 1979, "Attitudes De Dicto and De Se" (Phil. Review 88, DOI 10.2307/2184843, from memory, verify).** Objects of belief are properties, i.e. sets of centered worlds. Two gods know every true possible-worlds proposition yet are ignorant of which god they are; Lewis concludes "the lacked knowledge must not be propositional". The SEP presents this as an argument from ignorance, not a formal proof. — [SEP, Self-Locating Beliefs](https://plato.stanford.edu/entries/self-locating-beliefs/) [READ-EXTRACT; first 100k of 119k chars]
- **Perry 1979, "The Problem of the Essential Indexical" (Noûs 13, DOI 10.2307/2214792, from memory, verify).** The messy shopper has all the relevant descriptive and de re beliefs. His behaviour changes only on realising "I am the shopper I was trying to catch". Perry explains this with belief *states* rather than propositions. — [SEP, Self-Locating Beliefs](https://plato.stanford.edu/entries/self-locating-beliefs/) [READ-EXTRACT]
- **Reduction attempts.** Decentering views (Stalnaker 2008; Moss 2012) give each de se belief a de dicto proxy "equivalent given certainties". Stalnaker concedes this requires haecceities. Critics include Weber 2015, Pagin 2016, Torre 2018. — [SEP, Self-Locating Beliefs](https://plato.stanford.edu/entries/self-locating-beliefs/) [READ-EXTRACT]
- **"De se is not special" objections.**
  - Millikan 1990: creatures could have self-locating attitudes using personal names rather than indexicals.
  - Cappelen & Dever 2013 (*The Inessential Indexical*, OUP, ISBN 978-0-19-968674-9, from memory, verify): the cases are "just Frege cases", and self-locating states play no essential role in explaining action.
  - Magidor 2015 makes similar points.
  - Shaw 2019 resists the concession that a good theory of propositions would handle these cases.

  — [SEP, Self-Locating Beliefs](https://plato.stanford.edu/entries/self-locating-beliefs/) [READ-EXTRACT]
- **Updating.**
  - Conditionalization "famously sends propositions to certainty then keeps them there", so it fails for changing self-location.
  - Elga 2000 introduced Sleeping Beauty.
  - Kim 2009 shows Jeffrey conditioning also fails for centered propositions.
  - Proposed schemes: recentering (Kim 2009, Meacham 2010, Schulz 2010, Schwarz 2012); decentering (Halpern 2005, Meacham 2008, Stalnaker 2008, Moss 2012); restriction (Titelbaum 2013).
  - Survey: Titelbaum 2016.

  — [SEP, Self-Locating Beliefs](https://plato.stanford.edu/entries/self-locating-beliefs/) [READ-EXTRACT]
- **Application to LLMs.** Berglund et al. 2023, "Taken out of context: On measuring situational awareness in LLMs", define situational awareness via *self-locating knowledge*. A model may know facts about "a model like M" without applying them to itself. — [arXiv:2309.00667](https://arxiv.org/abs/2309.00667) [ABSTRACT ONLY / search summary]. Laine et al. 2024, "Me, Myself, and AI: The Situational Awareness Dataset (SAD)", test 16 LLMs. Chat models outperform their base models on SAD but not on general knowledge. — [arXiv:2407.04694](https://arxiv.org/abs/2407.04694) [ABSTRACT ONLY / search summary]. A 2025 study of LLM interpretation of indexicals ("I", "you", "here", "tomorrow") reports strong performance on "I" and weaker performance on the others. — [arXiv:2506.01089](https://arxiv.org/html/2506.01089v1) [ABSTRACT ONLY / search summary]

### Inferences
- *(Inference)* An "unconditional derivation" of claim (2) exists only relative to a modelling choice. If record content = a set of (uncentered) worlds, and self-location = a choice of center within a world, then no record content can distinguish centers in the actual world. This is trivially true and is Lewis's point formalised. The substantive question is whether that modelling choice is right, and that is exactly what Cappelen & Dever, Millikan and Stalnaker contest.
- *(Inference)* Claim (2) as stated ("cannot be obtained from any records at all") is too strong. Records that contain a token functioning as an indexical *for the learner* do carry self-location, provided the learner's architecture binds that token to itself. Example: a system prompt saying "you are the assistant in this conversation". The SAD finding that fine-tuned chat models do better than base models fits this reading: fine-tuning installs such a binding. In the reader's vocabulary, the binding is the "pointing", and it lies outside the purely descriptive content. The defensible claim is: no *non-indexical* records yield self-location among descriptively indiscernible (or merely descriptively characterised) candidates.

### Gaps
- I found no paper giving a formal theorem of the form "self-locating information is not entailed by any non-indexical description" beyond the centered-worlds construction. The SEP entry does not cite one.
- I read the last ~19k characters of the SEP entry only partially (truncation).

---

## 4. Structure alone underdetermines: Newman, Putnam, Quine, Löwenheim–Skolem, Ramsey/Carnap, Lewis

### Takeaway
All these results say that structure up to isomorphism fixes a theory's models only up to isomorphism, and fixes the domain only up to cardinality. They threaten the claim that structure fixes reference to a *world*. They do not threaten the claim that meaning *is* the structure, i.e. the isomorphism type or the theory. The standard realist reply (Lewis's naturalness) relies on mind-independent privileged properties, which is not available to someone who sets reference aside. The replies that remain available are the "just more theory" stance, a theory-internal meaning, or an internal simplicity prior.

### Cited Findings
- **Newman 1928 (Mind 37, DOI 10.1093/mind/XXXVII.146.137, from memory, verify).** "Structure is not sufficient to uniquely pick out any relations in the world". Any collection can carry structure W "provided there is the right number of them". Precisely: for any structure (D, R) and any set D′ with |D′| = |D|, there is R′ with (D′, R′) ≅ (D, R) (transport the relation along a bijection). — [SEP, Structural Realism](https://plato.stanford.edu/entries/structural-realism/) [READ-EXTRACT; first 100k of 176k chars]. The bijection-transport formulation is standard [NOT READ; STANDARD RESULT].
- **Ramsey sentence and Demopoulos–Friedman 1985 (Phil. Sci. 52, DOI 10.1086/289281, from memory, verify).** For a theory Π(O; T), the Ramsey sentence is ∃t Π(O; t). If it is consistent and its observational consequences are true, its truth follows from cardinality alone: "Thus on this view, only cardinality questions are open to discovery!" Russell's realism "collapses into a version of phenomenalism or strict empiricism". — [SEP, Structural Realism](https://plato.stanford.edu/entries/structural-realism/) [READ-EXTRACT]
- **Replies to Newman.**
  - Melia & Saatsi 2006: restrict to natural or causal relations.
  - Cruse 2005: do not Ramsify "mixed" predicates.
  - Worrall & Zahar 2001: content is the Ramsey sentence, and that suffices.
  - Ketland 2004: the objection trivialises Ramsey-sentence realism.
  - Ladyman 1998 and Ladyman & Ross 2007 (OSR): the problem does not arise because OSR "eschews an extensional understanding of relations".
  - Ainsworth 2009: overview.

  — [SEP, Structural Realism](https://plato.stanford.edu/entries/structural-realism/) [READ-EXTRACT]
- **Carnap sentence.** C(T) is R(T) → T. T is logically equivalent to R(T) ∧ C(T), and C(T) has no non-trivial observational consequences, so it is "analytic" for Carnap. The SEP extraction did not cover this. — [NOT READ; STANDARD RESULT]
- **Putnam's model-theoretic argument (Putnam 1977/1980 "Models and Reality", JSL 45, DOI 10.2307/2273415 (from memory, verify); 1981 *Reason, Truth and History*).** The realist "cannot distinguish the intended model for his/her total theory of the world from non-standard interlopers". The dilemma: either massive indeterminacy of reference, or an ideal theory could be false. Conclusion: T comes out true "provided we just interpret 'true' as TRUE(SAT)".
  - Permutation argument: define cat*, mat* so that "cherries are cats* and trees are mats*". Then "nothing the realist can do can possibly distinguish" the intended model from the permuted one.
  - "Just more theory": any added constraint is itself only more theory, which a deviant model can also satisfy.
  - Lewis 1984: "it suffices that an intended model exists, even if we cannot specify it". A model making a *description* of a constraint true differs from "its actually conforming to that constraint".
  - Further work: Bays 2008, Button 2013, Taylor 2006.

  — [SEP, Challenges to Metaphysical Realism](https://plato.stanford.edu/entries/realism-sem-challenge/) [READ-EXTRACT]
- **Löwenheim–Skolem.** Downward, as stated in the SEP: "every consistent, countable set of first-order formulae has a denumerable model". Skolem's paradox: ZF proves uncountable sets exist yet has a countable model. Skolem concluded that "set-theoretic notions are indeterminate". — [SEP, Challenges to Metaphysical Realism](https://plato.stanford.edu/entries/realism-sem-challenge/) [READ-EXTRACT]. Upward/full form: a first-order theory in a language of size κ with an infinite model has models of every infinite cardinality ≥ κ, so no first-order theory with an infinite model is categorical. — [NOT READ; STANDARD RESULT]. First-order logic is "hopeless for discriminating between one infinite cardinal and another". — [SEP, Model Theory](https://plato.stanford.edu/entries/model-theory/) [READ-EXTRACT]
- **Lewis's naturalness reply (1983 "New Work for a Theory of Universals"; 1984 "Putnam's Paradox", AJP 62, DOI 10.1080/00048408412340183 (from memory, verify)).** An interpretation is admissible when it strikes the best balance between use (charity) and *eligibility*. The eligibility score "is higher the more natural the semantic values it assigns to words". Natural properties act as "reference magnets", and ties produce indeterminacy. Objections: distant-planet cases (Williams 2007, Hawthorne 2007); recovering belief contents from credences (Dorr & Hawthorne 2013; Schwarz 2014). — [SEP, Natural Properties](https://plato.stanford.edu/entries/natural-properties/) [READ-EXTRACT]
- **Quine's proxy functions (Quine 1969 "Ontological Relativity"; 1992 *Pursuit of Truth*).** For any one-to-one function f on the domain, reinterpret each predicate P as "is f of something that is P". Every sentence keeps its truth value, so reference is inscrutable relative to all evidence. — [NOT READ; STANDARD RESULT]. The SEP Realism entry lists Quine 1969 but does not discuss proxy functions.
- **Lewis 1970, "How to Define Theoretical Terms" (J. Phil. 67, DOI 10.2307/2023861, from memory, verify).** Theoretical terms are defined via the Ramsey sentence as denoting the components of the *unique* realiser of the theory. If there is no unique realiser, the terms are denotationless. — [NOT READ; STANDARD RESULT]

### Inferences
- *(Inference)* Each result constrains a *relational* account of content in one way: relational content is closed under isomorphism and is therefore silent on everything that isomorphism does not preserve (domain identity, and cardinality for infinite first-order content). For the reader, who places reference outside the theory, these results *articulate* rather than refute "meaning is structure". Newman, Putnam and Quine show that structure cannot fix reference, which the reader already concedes. The only reply the reader needs is the "just more theory" or internalist one: content is the theory, or its isomorphism class of models, not a referent. Lewis's naturalness is not available to the reader as stated, because it requires external privileged properties. *(Inference)* A purely internal analogue would be a simplicity prior over interpretations. That is a learner's bias, not content of the records, so by the reader's own claim (1) it adds non-derivable assumptions.
- *(Inference)* Löwenheim–Skolem sharpens "a text contains the structure it makes derivable". For infinite first-order content there is no single "the structure", only an elementary class of non-isomorphic models. The precise object is the deductively closed theory, together with what Beth and Svenonius say is fixed across its models.
- *(Inference)* Lewis 1970 gives a direct formal link to the symmetric-narrator case. "The narrator", treated as a theoretical term, has multiple realisers whenever an automorphism moves the narrator's position. On Lewis's definition the term is then denotationless or indeterminate, which is the reader's claim (2) in Lewis's own terms.

### Gaps
- I did not read Newman 1928, Putnam 1980, Lewis 1984 or Quine 1969 directly. They are paywalled (JSTOR, Wiley, Taylor & Francis); DOIs are given above but were not verified.
- Button's *The Limits of Realism* (OUP 2013, ISBN 978-0-19-967217-9, from memory, verify) is the best modern treatment of the permutation arguments. It was not read.

---

## 5. Implicit definition and existence: Hilbert/Frege, mathematical structuralism, identity of places in symmetric structures

### Takeaway
Hilbert's slogans have precise modern counterparts. "Axioms implicitly define their terms" becomes "axioms define a class of structures". "Consistency implies existence" is *true for first-order theories* by Gödel's completeness theorem (in set theory), but not for second-order theories under standard semantics. For "elements are empty", the sharpest threat is the identity problem for non-rigid structures (Burgess 1999; Keränen 2001). If places have no content beyond their relations, automorphic places such as i and −i, or the two vertices of an edgeless two-vertex graph, seem to collapse into one. Defending numerically distinct but relationally identical positions requires primitive identity, which is non-relational content.

### Cited Findings
- **Hilbert's view.** A set of sentences "implicitly defines an n-place relation" holding of whatever satisfies them. Hilbert to Frege, 29 Dec 1899: "any theory can always be applied to infinitely many systems of basic elements". Hilbert held that consistency suffices for existence. Frege replied that consistency never guarantees existence (an intelligent, omnipresent, omnipotent being is consistent but may not exist) and that "the sense of the axioms is by no means securely fixed". The modern reading: a theory "characterizes an abstract structure that can be instantiated by different ordered collections". — [SEP, Frege's Controversy with Hilbert](https://plato.stanford.edu/entries/frege-hilbert/) [READ-EXTRACT]
- **Hilbert's axioms and the Frege critique.** Hilbert claimed his axioms gave "the exact and mathematically adequate description" of 'lie', 'between' and 'congruent'. Frege's critique "came too late to save Hilbert". — [SEP, Model Theory](https://plato.stanford.edu/entries/model-theory/) [READ-EXTRACT]
- **Structuralism.** Benacerraf 1965 ("What Numbers Could Not Be", Phil. Review 74, DOI 10.2307/2183530, from memory, verify): numbers are "positions in structures". Shapiro (ante rem): structures are "ontologically independent of, indeed prior to, any instantiations". Resnik follows "No entity without identity!" Hellman (modal) gives "structuralism without structures". Parsons separates structuralism from the realism debate. After Gödel, coherence "takes the place of provable consistency". — [SEP, Structuralism in the Philosophy of Mathematics](https://plato.stanford.edu/entries/structuralism-mathematics/) [READ-EXTRACT; first 100k of 125k chars]
- **Identity problem.** Treating structurally indiscernible objects as identical "leads to the identity problem for structuralism" (Burgess 1999; Keränen 2001). Non-rigid structures are the source, e.g. i and −i, or the unlabeled two-vertex edgeless graph. Responses: rigidify by enlarging the vocabulary, which "still seems problematic" with uncountably many indiscernibles; or take identity as primitive (Ladyman, Button, Leitgeb & Ladyman, Shapiro). — [SEP, Structuralism in the Philosophy of Mathematics](https://plato.stanford.edu/entries/structuralism-mathematics/) [READ-EXTRACT]. Citations, from memory, verify: Keränen, "The Identity Problem for Realist Structuralism", *Philosophia Mathematica* 9 (2001), DOI 10.1093/philmat/9.3.308; Burgess, review of Shapiro, *Notre Dame J. Formal Logic* 40 (1999), DOI 10.1305/ndjfl/1038949543; Leitgeb & Ladyman, "Criteria of Identity and Structuralist Ontology", *Philosophia Mathematica* 16 (2008), DOI 10.1093/philmat/nkm039. None of these was read.
- **Graph examples in the PII literature.** The PII debate on numbers and graphs cites Keränen 2001, MacBride 2006, Leitgeb & Ladyman 2008, de Clercq 2012, Duguid 2016 and Assadian 2024. — [SEP, Identity of Indiscernibles](https://plato.stanford.edu/entries/identity-indiscernible/) [READ-EXTRACT]
- **Completeness theorem.** Every syntactically consistent first-order theory has a model (Gödel 1930; Henkin's proof for arbitrary languages). — [NOT READ; STANDARD RESULT]

### Inferences
- *(Inference)* "Every consistent structure is as real as any other" is Hilbert's position. For first-order theories the completeness theorem makes "consistent ⇒ has a model" a theorem, so the reader can claim a rigorous version *within set theory*. Frege's objection, and the failure of completeness for second-order logic, mark where the claim stops being a theorem.
- *(Inference)* "Elements are empty" together with distinct symmetric positions is exactly the configuration that generates the Keränen/Burgess identity problem. The reader's narrator test *presupposes* that the positions are numerically distinct although relationally identical. So the reader is already committed to something beyond relations, namely bare numerical diversity, i.e. primitive identity in the sense of Leitgeb & Ladyman or Shapiro's later view. This is the main internal tension the literature points to. One consistent resolution: treat "emptiness" as "no *qualitative* content beyond relations", while allowing primitive numerical distinctness. Self-location is then precisely the one non-qualitative fact, and it is supplied only by pointing.
- *(Inference)* "Incompleteness of structural objects": structural objects have only their structural properties, so most questions about a place (is it a set? which instantiation?) have no answer. This supports the reader's "emptiness" and is a structural analogue of Benacerraf's point.

### Gaps
- The SEP structuralism extraction did not report "incompleteness of structural objects" under that name. The phrase occurs in the literature (e.g. Linnebo's work on thin objects), but I did not verify a source in this session.

---

## 6. Incompleteness, non-categoricity, and undecidability of equivalence

### Takeaway
The reader's "content is always partial with respect to the space of structures" splits into three distinct facts:
- **Non-categoricity** (Löwenheim–Skolem) holds unconditionally for any first-order theory with an infinite model, even a complete one.
- **Incompleteness** (Gödel) holds only for consistent, effectively axiomatized theories that interpret enough arithmetic.
- **Finite records about a finite world** *can* be categorical. A single first-order sentence pins down a finite structure up to isomorphism, so partiality is not universal.

Church/Turing undecidability of first-order validity implies there is no computable canonical form for first-order content.

### Cited Findings
- **Gödel's first incompleteness theorem (Rosser form).** Every consistent, recursively axiomatizable theory that interprets Robinson arithmetic Q is incomplete: some sentence is neither provable nor refutable in it. — [NOT READ; STANDARD RESULT] (see [SEP, Gödel's Incompleteness Theorems](https://plato.stanford.edu/entries/goedel-incompleteness/); not fetched in this session)
- **Non-categoricity.** First-order logic is "hopeless for discriminating between one infinite cardinal and another". — [SEP, Model Theory](https://plato.stanford.edu/entries/model-theory/) [READ-EXTRACT]. With upward Löwenheim–Skolem, no first-order theory with an infinite model is categorical. — [NOT READ; STANDARD RESULT]
- **Finite categoricity.** For a finite structure M in a finite relational language there is a first-order sentence whose models are exactly the structures isomorphic to M. — [NOT READ; STANDARD RESULT]
- **Church 1936 / Turing 1936.** The set of valid first-order sentences (in a language with at least one binary relation) is undecidable, though recursively enumerable. Trakhtenbrot 1950: validity over finite structures is not even r.e. Propositional and monadic first-order validity are decidable. — [NOT READ; STANDARD RESULT]. Church, "A note on the Entscheidungsproblem", JSL 1 (1936), DOI 10.2307/2269326 (from memory, verify).

### Inferences
- *(Inference)* There is no computable canonical form for first-order content. Suppose a computable c satisfied c(φ) = c(ψ) iff ⊨ φ ↔ ψ. Then φ would be valid iff c(φ) = c(⊤), which would decide validity and contradict Church. So "the structure a text makes derivable" cannot, in general, be computed into a unique normal form. Equivalence is only semi-decidable (provable equivalences can be enumerated). For finite propositional content a canonical form exists (e.g. reduced ordered BDDs for a fixed variable order), though computing it is worst-case hard.
- *(Inference)* Gödel incompleteness is not what makes records partial in the reader's sense. Non-categoricity (Löwenheim–Skolem; automorphisms; Padoa pairs) is the relevant notion, and it holds even for complete theories. Conversely, for finite synthetic worlds the records can fix the world up to isomorphism. The residual partiality is then exactly automorphism orbits, which brings the analysis back to §2 and §5. So "content is always partial" is true for infinite first-order content. For finite content it holds only modulo automorphisms. Both are inferences from standard results.

### Gaps
- The SEP Gödel entry was not fetched. All statements in this section are standard but were not re-verified against a source in this session.

---

## 7. Recent work (2020–2026) applying these ideas to language models

### Takeaway
There is a modest literature linking LLMs to conceptual-role, inferentialist and structuralist semantics. There is one formal impossibility paper (Merrill et al. 2021) on emulating meaning from ungrounded assertions, and an empirical line on situational awareness and self-location. I found no paper that applies Beth/Svenonius definability or automorphism-orbit arguments to what LMs can learn from text. That appears to be an open niche (based on two searches; not exhaustive).

### Cited Findings
- **Merrill, Goldberg, Schwartz & Smith 2021, "Provable Limitations of Acquiring Meaning from Ungrounded Form" (TACL; DOI 10.1162/tacl_a_00412, from memory, verify).** Assertions let a system emulate semantic representations for languages satisfying "strong semantic transparency". Where an expression's value can vary with context, "emulation can become uncomputable". — [arXiv:2104.10809](https://arxiv.org/abs/2104.10809) [ABSTRACT ONLY]
- **Piantadosi & Hill 2022, "Meaning without reference in large language models".** LLMs plausibly capture aspects of meaning in the way conceptual-role semantics describes, and meaning should be assessed by how internal states relate to one another. Written against Bender & Koller 2020. — [arXiv:2208.02957](https://arxiv.org/abs/2208.02957) [ABSTRACT ONLY / search summary]
- **Arai & Tsugawa 2024/2025, "Do Large Language Models Advocate for Inferentialism?"** Inferential semantics explains meaning without reference in LLMs. The authors also propose a consensus theory of truth. — [arXiv:2412.14501](https://arxiv.org/abs/2412.14501) [ABSTRACT ONLY / search summary]
- **Millière & Buckner 2024, "A Philosophical Introduction to Language Models, Part I".** Questions whether the similarity structure of vector representations amounts to conceptual roles, which require inferential and compositional relations. — [arXiv:2401.03910](https://arxiv.org/abs/2401.03910) [ABSTRACT ONLY / search summary]
- **Williams 2025.** Structural correspondence between a model's states and the world does not by itself establish world-involving content. Whether text-only LLMs represent the world remains an open empirical question. — [arXiv:2506.16370](https://arxiv.org/abs/2506.16370) [ABSTRACT ONLY / search snippet; author attribution from snippet, verify]
- **Li et al. 2024 (TACL).** Larger LMs' embedding spaces become more structurally similar (closer to isomorphic) to vision models' spaces. — [ACL Anthology 2024.tacl-1.68](https://aclanthology.org/2024.tacl-1.68.pdf) [ABSTRACT ONLY / search snippet]
- **Situational awareness and self-location in LLMs.** Berglund et al. 2023 ([arXiv:2309.00667](https://arxiv.org/abs/2309.00667)) and Laine et al. 2024, SAD ([arXiv:2407.04694](https://arxiv.org/abs/2407.04694)); see §3. Both [ABSTRACT ONLY].

### Inferences
- *(Inference)* Merrill et al.'s context-dependence result is the closest formal ancestor of the reader's claim (2) in the ML literature. Context-varying values (indexical-like) are exactly where emulation from assertions breaks down. The reader should read the full paper (open on arXiv) to compare hypotheses. I read only the abstract.
- *(Inference)* Combining Svenonius (§1) with equivariance arguments (§2) would give a clean "what can be learned from text" theorem: a learner whose outputs depend only on the isomorphism type of the record-generating structure can recover exactly the automorphism-invariant (∅-definable, in the ω-categorical case) relations. I did not find this stated in the 2020–2026 literature.

### Gaps
- All 2020–2026 items above were seen only as abstracts or snippets. None was read in full.
- Search coverage was two queries. The equivariance/invariance literature in ML (e.g. invariant graph networks and the Weisfeiler–Leman indistinguishability results, which are a combinatorial analogue of "same orbit / same type") was not searched. It is likely the most relevant formal ML connection to claim (2).
