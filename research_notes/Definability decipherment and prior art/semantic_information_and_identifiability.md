# Semantic information and what can be identified from text alone

**Reading-status legend (used on every item)**

- **BODY** — I read the relevant sections of the source text in this session.
- **PARTIAL BODY** — I read part of the text. The item says which part.
- **ABSTRACT ONLY** — I read only the abstract or landing page.
- **SECONDARY** — I did not read the original. The statement was checked against a named secondary source that I did read; that source is cited with it.
- **NOT READ** — I did not open the source. The statement is from background knowledge and must be checked. Very few of these remain, and each is flagged.

**Other conventions**

- Mappings to the reader's programme are labelled **[Inference]**.
- "DOI verified" means I looked up the DOI's metadata on the Crossref API (api.crossref.org) and it matched the title, authors, volume and pages.
- **RECENT** marks 2020–2026 work.

**Revision note (second pass).** Most items that the first pass marked as background are now checked against a source I read. The main changes:

- Hintikka, the scandal of deduction and depth-bounded logic: now checked against the D'Agostino–Floridi body.
- Floridi 2004: body read.
- Structure functions, sufficient statistics, effective complexity, logical depth and sophistication: Vereshchagin–Vitányi, Gács–Tromp–Vitányi and Ay–Müller–Szkoła bodies read; Antunes et al. abstract.
- Solomonoff: Rathmanner–Hutter body read.
- Gold and Angluin: checked against a secondary source; DOIs verified.
- AMR guidelines, UMR (Van Gysel et al.) and inquisitive semantics (Ciardelli et al. 2013): read.
- Epiplexity: second 100k characters read.
- Merrill et al. 2024 and Marconato et al.: bodies read.
- New items: Dębowski 2025/26 (JMLR), Vafa et al. 2025, tokenisation theory (Gastaldi et al.), Kallini et al. 2024, Sinha et al. 2021, Kleinberg–Mullainathan 2024, Søgaard 2023, Piantadosi–Hill 2022, Coghill 2025.
- DOIs and venues verified where stated.

---

## Q1. Classical semantic information: Carnap–Bar-Hillel, Hintikka, the scandal of deduction, depth-bounded logics, Jago, Floridi, Dretske, situation and channel theory

### Takeaway

**Carnap–Bar-Hillel.** Content is the set of excluded possibilities. It is defined with no reference to truth, and its numerical measures use a logical a priori probability, not frequencies. Content is closed under consequence. Two results follow: contradictions get maximal content, and logical truths, and so valid deductions, carry zero information.

**Hintikka.** Depth information equals Carnap–Bar-Hillel information. It is not computable and deduction does not increase it. Surface information is computable and deduction can increase it, but only for polyadic first-order inferences that introduce new individuals.

**D'Agostino–Floridi (2009).** They give a provable hierarchy ⊢₀ ⊆ ⊢₁ ⊆ … of propositional consequence relations.
- Each level is decidable in O(n^{2k+2}).
- The levels are indexed by how deeply "virtual information" may be used.
- The hierarchy converges to classical logic.
- At depth 0, "shallow information content" is the formal object for "what is stated and trivially unpacked", as opposed to "what is derivable".

**Floridi's strongly semantic information** makes truth a requirement and so contradicts truth-free content.

**Answer to the key question.**
- The frameworks that separate what is stated from what is derivable are Hintikka (surface vs depth), D'Agostino–Floridi (depth-k), and Jago (syntactically individuated epistemic space).
- The frameworks that define content without truth are Carnap–Bar-Hillel's Cont and the depth-bounded "informational" semantics of D'Agostino–Floridi. The latter uses partial valuations, not truth in a world.

### Cited Findings

**Carnap and Bar-Hillel 1952** — via the SEP entry, PARTIAL BODY. The original technical report was NOT READ: Carnap & Bar-Hillel, *An Outline of a Theory of Semantic Information*, MIT RLE Tech. Rep. 247, [DSpace 1721.1/4821](https://dspace.mit.edu/handle/1721.1/4821). See [SEP: Semantic Conceptions of Information](https://plato.stanford.edu/entries/information-semantic/).
- Stated for monadic predicate logic. With n predicate letters there are 2^(2^n) state descriptions.
- Cont(s) is the set of worlds that entail ¬s.
- cont(s) = 1 − p(s) and inf(s) = log₂(1/(1 − cont(s))).
- cont is additive for content-independent sentences. inf is additive for inductively independent sentences.
- Bar-Hillel–Carnap paradox: Cont(⊥) = W, cont(⊥) = 1, inf(⊥) = ∞. Their response (1952:229) is that a contradiction "asserts too much; it is too informative to be true."
- Logical truths get cont = inf = 0. Their response (1952:223) is that there is another, "psychological" sense of information.
- Floridi 2004 (BODY, see below) quotes the same passages.

**Hintikka 1970, "Surface information and depth information"** — SECONDARY. In J. Hintikka & P. Suppes (eds.), *Information and Inference*, Reidel, pp. 263–297, DOI [10.1007/978-94-010-3296-4_8](https://doi.org/10.1007/978-94-010-3296-4_8) (DOI verified; paywalled; original not read).

Checked against D'Agostino & Floridi 2009 (BODY, §2):
- Depth information "coincides with Carnap's and Bar-Hillel's semantic information." It "is a kind of potential information, which is non-computable and is not increased by deductive inference."
- Surface information "is effectively computable and is increased by deductive inference."
- Growth of surface information comes from inference steps that introduce new individuals, which Hintikka relates to Kant's "synthetic a priori."
- For Boolean (propositional) sentences, surface and depth information coincide. Propositional inference is therefore uninformative on Hintikka's account.
- Hintikka is quoted saying the relevant "measures of information are non-recursive" (Hintikka 1973, p. 228). The "scandal of deduction" quotation is from Hintikka 1973, p. 222 (*Logic, Language-Games and Information*, Clarendon Press).

Checked against Sequoiah-Grayson 2008 (ABSTRACT ONLY): "The scandal of deduction", *J. Philos. Logic* 37:67–94, DOI [10.1007/s10992-007-9060-4](https://doi.org/10.1007/s10992-007-9060-4) (DOI verified; paywalled).
- Hintikka's account applies only to a restricted set of polyadic deductions, and not at all to monadic or propositional ones.
- Measuring the information yield of deduction "remains an open one."
- The paper recommends a semantic rather than purely syntactic approach.

**D'Agostino & Floridi 2009, "The enduring scandal of deduction: is propositional logic really uninformative?"** — BODY (§§1–2, 6, 10–11). *Synthese* 167:271–315, DOI [10.1007/s11229-008-9409-4](https://doi.org/10.1007/s11229-008-9409-4) (DOI verified; the SEP bibliography's page range "317–315" is a typo). Open copy: [Univ. of Hertfordshire repository PDF](https://uhra.herts.ac.uk/id/eprint/2273/1/903002.pdf).
- *Problem.* If deduction is "analytic" (the conclusion is contained in the premises), this clashes with the undecidability of first-order logic and the likely intractability of Boolean logic.
- *Virtual information.* Information "by no means contained in the premises" that is temporarily introduced, e.g. case-splitting on an atom P. "Analytical" inferences in their strict sense are exactly those that need no essential use of virtual information.
- *Intelim logic (depth 0).*
  - Natural deduction with introduction and elimination rules based on the "informational meaning" of the connectives.
  - Semantics: partial "shallow information states" (admissible partial valuations), not Boolean valuations.
  - Decidable in O(n²) (§8 and Appendix).
- *Shallow information content.* SI(P) is the lattice meet of all shallow information states v with v(P) = 1.
- *Proposition 5 and its corollary.* P is intelim-deducible from Γ iff SI(P) ⊑ SI(∧Γ). Uninformative ("truly analytical") reasoning is reasoning that does not increase shallow information.
- *Depth k (§11).*
  - An information state of depth k is an admissible valuation closed under (D_k): if for some atomic P every depth-(k−1) refinement v′ of v on P gives v′(Q) = i, then v(Q) = i.
  - Γ ⊨_k P iff every depth-k state satisfying Γ satisfies P.
  - ⊢_k ⊆ ⊢_{k+1}, and the inclusion is proper.
  - Γ ⊨_k P iff Γ ⊢_k P.
  - Each ⊢_k is a Tarskian consequence relation (reflexivity, monotonicity, cut).
- *Proposition 6.* Depth-k intelim deducibility is decidable in O(n^{2k+2}) for each fixed k. The proof details are "given in a subsequent paper."
- The hierarchy "converge[s] towards classical propositional logic."
- Follow-up named in a search result but NOT READ: D'Agostino 2010, "Tractable depth-bounded logics and the problem of logical omniscience."

**Jago 2009, "Logical information and epistemic space"** — ABSTRACT ONLY, plus the SEP summary (PARTIAL BODY). *Synthese* 167:327–341, DOI [10.1007/s11229-008-9411-x](https://doi.org/10.1007/s11229-008-9411-x) (DOI verified; paywalled; [PhilArchive record](https://philarchive.org/rec/JAGLIA); the PDF download was blocked).
- Chalmers's epistemic space, being a space of a priori possibility, cannot account for information gained by logical inference.
- Jago proposes a more inclusive space based on Priest's open worlds. It contains only scenarios that are "not obviously impossible", so its boundaries are vague.
- SEP: worlds are individuated syntactically as possible results of step-wise rule-governed inference, and accessible rules fix the agent's range of discrimination ([SEP: Logic and Information](https://plato.stanford.edu/entries/logic-information/)).
- Later work: Berto & Jago, *Impossible Worlds* (OUP 2019); Jago 2015, "Impossible worlds", *Noûs* 49(4):713–728, doi:10.1111/nous.12051. Both are from the SEP bibliography and NOT READ.

**Floridi 2004, "Outline of a theory of strongly semantic information"** — BODY (§§1–8). *Minds and Machines* 14:197–221, DOI [10.1023/B:MIND.0000021684.50925.c9](https://doi.org/10.1023/B:MIND.0000021684.50925.c9) (DOI verified). Open copy: [UH repository PDF](https://uhra.herts.ac.uk/id/eprint/2232/1/901817.pdf).
- Floridi contrasts a "theory of weakly semantic information" (TWSI, Carnap–Bar-Hillel) with his "TSSI." He says TWSI rests on the principle that "truth-values supervene on information", which he calls too weak.
- *Discrepancy ϑ(σ) ∈ [−1, 1]* relative to a fixed situation w:
  - tautology: ϑ = +1 (maximal "vacuity");
  - contradiction: ϑ = −1 (maximal "inaccuracy");
  - contingent truths: 0 < ϑ < 1;
  - contingent falsehoods: −1 < ϑ < 0;
  - fully accurate, precise truth: ϑ = 0.
- *Vacuity of a contingently true σ* is n/s^l, the fraction of situations, including w, that support σ.
- *Degree of informativeness* (DI): ι(σ) = 1 − ϑ²(σ).
- *Quantity of semantic information* ι*(σ) = 1 sbit − ϑ*(σ), where ϑ* is the integral of ι over [0, ϑ] (the area above the curve).
- *His resolution of the paradox.* Cont (a priori, "total ignorance") and ι* (a priori relative to a fixed state, "localised omniscience") are two different explications, so they can coexist. Contradictions get ι = 0.
- The veridicality thesis (semantic information must be true) is stated in [SEP: Semantic Conceptions](https://plato.stanford.edu/entries/information-semantic/), PARTIAL BODY.

**Coghill, "Towards a measure theory of semantic information"** — ABSTRACT ONLY. arXiv [2508.00525](https://arxiv.org/abs/2508.00525) (v1 Aug 2025, v2 Oct 2026). RECENT.
- A measure space on the unit circle, by analogy with von Neumann quantum probability.
- Claimed to meet Floridi's requirements and to remove the paradox: tautologies and contradictions both get zero informativeness, and mutually contradicting messages are equally informative.
- Unverified beyond the abstract.

**SEP "three stances"** — PARTIAL BODY (both halves read; the second half added nothing on Hintikka or depth-bounded logic).
- Information as range, as correlation, and as code. They are "by no means incompatible, but neither are they necessarily reducible to each other."
- Recent items from its bibliography (NOT READ): Jago 2020, "Truthmaker semantics for relevant logic", *J. Philos. Logic* 49:681–702; Sequoiah-Grayson 2016, "Epistemic relevance and epistemic actions."
- [SEP: Logic and Information](https://plato.stanford.edu/entries/logic-information/).

**Dretske 1981 and Barwise channel theory** — SEP PARTIAL BODY.
- Dretske: meaning rests on nomic or causal information-carrying relations.
- Barwise 1993 soundness axiom: c: φ → ψ iff for all x, y, if x ⇢ y and x:φ, then y:ψ.
- Floridi 2004 notes that his ι* "is not immediately identified with all information that is nomically or analytically nested in σ, as in Dretske [1981]."

### Inferences

**[Inference] Content without truth.**
- Carnap's Cont(s) is the closest classical object to "content as the set of relations entered, frequencies playing no part". It is a set of excluded state descriptions, with no truth requirement and no empirical frequencies.
- "The man bit the dog" and "the dog bit the man" exclude the same number of state descriptions under any m-function that is symmetric across individuals. They therefore get equal cont and inf. This matches the reader's claim.
- Floridi's TSSI contradicts the reader: content there is truth-relative to a fixed situation.

**[Inference] "Records contain whatever is derivable."**
- This is exactly Carnap / Hintikka *depth* information. The literature's verdict on it is consistent: it is non-computable (Hintikka), and it makes deduction uninformative (the scandal).
- D'Agostino–Floridi give the cleanest formal two-level model the reader could adopt:
  - "contained" = classical consequence, the limit of ⊢_k;
  - "explicitly carried" = shallow information content SI;
  - "extracted at effort k" = ⊢_k, each level polynomial.
- That is a precise, proven instance of "well defined but not computable in general" at the top, with tractable approximants below. For propositional logic the top is decidable but (likely) intractable. For first-order logic it is undecidable.

**[Inference] Contradictions.**
- Any consequence-closed notion of content inherits the Bar-Hillel–Carnap paradox when the records are inconsistent.
- D'Agostino–Floridi's depth-k states can be "inconsistent at depth k" while being consistent at lower depth. That gives a graded alternative.

### Gaps

- I did not read the Hintikka 1970 and 1973 originals or the Sequoiah-Grayson 2008 body (both paywalled; DOIs above).
- I did not open the follow-up papers on depth-bounded logic. In particular, the published proof of Proposition 6 was not seen.
- Jago's body was not read (the PDF download was blocked).
- The SEP Philosophy of Information entry was not read. Its Hintikka material is covered here through D'Agostino–Floridi.

---

## Q2. Algorithmic accounts of structure vs randomness, and dependence on resources

### Takeaway

Algorithmic statistics splits K(x) into model plus noise.
- The Kolmogorov structure function, algorithmic sufficient statistics, sophistication and effective complexity are all ways of saying how much of x is "structure".
- They are well defined only up to additive O(log n) terms (or constants).
- They are uncomputable. The structure function is only upper semicomputable, and the randomness-deficiency function is not semicomputable at all.
- They are unstable under the choice of precision parameter.

Logical depth measures the computation time needed to unfold a near-shortest description, and obeys a slow-growth law. Effective complexity above a small threshold forces astronomically large depth.

The 2026 **epiplexity** proposal makes structure explicitly learner- and compute-relative. It proves that, for bounded observers, the following hold:
- recoding by a function whose inverse is hard changes the measurable structure;
- factorisation order changes it;
- deterministic computation can increase time-bounded entropy.

### Cited Findings

**Vereshchagin & Vitányi 2004, "Kolmogorov's structure functions and model selection"** — BODY (§§I–III, VII headline results). *IEEE Trans. IT* 50:3265–3290, DOI [10.1109/TIT.2004.838346](https://doi.org/10.1109/TIT.2004.838346) (DOI verified). Open: [arXiv cs/0204037](https://arxiv.org/abs/cs/0204037).
- *Setting.* Data are finite binary strings. Models are finite sets S ∋ x.
- *Definitions.*
  - Structure function h_x(α) = min{log|S| : S ∋ x, K(S) ≤ α}.
  - MDL function λ_x(α) = min{K(S) + log|S| : S ∋ x, K(S) ≤ α}.
  - Minimum randomness deficiency β_x(α) = min{δ(x|S) : S ∋ x, K(S) ≤ α}, where δ(x|S) = log|S| − K(x|S).
- For every S ∋ x, K(x) ≤ K(S) + log|S| + O(1).
- *Sufficient statistic.* S with K(S) + log|S| = K(x) + O(1). Then K(x|S) = log|S| + O(1) (x is typical for S) and K(S|x*) = O(1) (S is almost determined by x). The *minimal sufficient statistic* is the one with least α. It "expresses all meaningful information in x."
- *Main equality (III.2).* β_x(α) = h_x(α) + α − K(x) = λ_x(α) − K(x), within additive terms logarithmic in |x|. Every witness of h_x is also a witness of β_x.
- *All shapes are possible.* Up to O(log n) precision, every non-increasing f with f(0) ≤ n and f(i) = k for i ≥ k is realised by some x of length n and complexity k.
- *Computability.* h_x and λ_x are upper semicomputable "but not computable up to any reasonable precision." β_x is neither upper nor lower semicomputable. The set B_x is not computable from (x, k), but is computable from (x, k, α₀), where α₀ is the complexity of the minimal sufficient statistic.

**Gács, Tromp & Vitányi 2001, "Algorithmic statistics"** — PARTIAL BODY (§§I–II). *IEEE Trans. IT* 47 (2001). Open: [arXiv math/0006233](https://arxiv.org/abs/math/0006233). I did not verify the DOI.
- K(·) is "machine-independent up to an additive constant."
- *Information non-increase (§II-B).* "the information in one object about another cannot be increased by any deterministic algorithmic method by more than a constant", and with randomisation this holds with overwhelming probability.
- The expectation of algorithmic mutual information equals Shannon mutual information up to an additive constant depending on the complexity of the (computable) distribution.

**Ay, Müller & Szkoła 2010, "Effective complexity and its relation to logical depth"** — PARTIAL BODY (§§I–II, Definitions 1–5 and 15, Theorems 10, 14, 18, §VI). *IEEE Trans. IT* 56:4593–4607, DOI [10.1109/TIT.2010.2053892](https://doi.org/10.1109/TIT.2010.2053892) (DOI verified). Open: [arXiv 0810.5663](https://arxiv.org/abs/0810.5663).
- *Total information.* Σ(E) = K(E) + H(E) for a computable ensemble E.
- *δ-typical.* x is δ-typical for E if E(x) ≥ 2^{−H(E)(1+δ)}.
- *Effective complexity (Definition 4).* E_{δ,Δ}(x) = inf{K(E) : x is δ-typical for E and Σ(E) ≤ K(x) + Δ}. This formalises Gell-Mann & Lloyd.
- *Theorem 10.* Incompressible strings are effectively simple.
- *Theorem 14.* There exist strings with effective complexity close to their length.
- *Logical depth, following Bennett (Definition 15).* Depth_z(x) = min{T(p) : ℓ(p) − C(x) ≤ z, V(p) = x}, where T(p) is the halting time and C is plain complexity.
- *Theorem 18.* If x is k-well-behaved and E_{δ, k+z+K(z)+K(f)+ω+1}(x) > K(C(x)) + K(z) + K(f) + ω, then Depth_z(x) > f(C(x)) for any computable strictly increasing f.
  - In the authors' gloss: effective complexity above a small explicit threshold forces "astronomically large depth"; below it, depth can be arbitrarily small.
- *§VI.* The Kolmogorov minimal sufficient statistic is "approximately the minimal program of the minimizing set within the minimization domain of effective complexity" (Lemma 21).

**Bennett, "Logical depth and physical complexity"** — original NOT READ. It is in R. Herken (ed.), *The Universal Turing Machine: A Half-Century Survey*, Oxford UP 1988. I found no open authoritative copy; the copies I found were on Scribd only. The definition above is as restated in Ay et al. (BODY).
- *Slow-growth law.* As stated in Doty & Moser, "Feasible depth" (PARTIAL BODY, intro), [arXiv cs/0701123](https://arxiv.org/abs/cs/0701123): "no fast process can transform a shallow sequence into" a deep one.
- Doty & Moser prove finite-state and polynomial-time analogues of depth, and slow-growth laws for them (their Theorems 3.7 and 4.3).

**Sophistication**
- *Antunes & Fortnow, "Sophistication revisited".* *Theory Comput. Syst.* 45:150–161 (online 2007, print 2009), DOI [10.1007/s00224-007-9095-5](https://doi.org/10.1007/s00224-007-9095-5) (DOI verified; paywalled; NOT READ).
- *Antunes, Bauwens, Souto & Teixeira, "Sophistication vs logical depth"* — ABSTRACT ONLY. [arXiv 1304.8046](https://arxiv.org/abs/1304.8046) (v3 2017).
  - Sophistication is "the minimal complexity of a computable function that defines a two-part description" for x that is shortest within some precision.
  - Busy-Beaver(sophistication) exceeds logical depth, and logical depth exceeds BB(sophistication), when precision is increased by a logarithmic amount. The relations fail with only constant increases (for plain complexity).
  - Sophistication is unstable: constant changes in precision can change it by a term linear in |x|.

**Epiplexity (Finzi, Qiu, Jiang, Izmailov, Kolter, Wilson), arXiv 2601.03220 v2 (Mar 2026)** — PARTIAL BODY (characters 0–200k of 270k: main text and the theoretical appendices up to the experiments; the last ~70k of appendices not read). [arXiv HTML](https://arxiv.org/html/2601.03220). RECENT.
- *Definition 8.* P* = argmin over T-time models P of {|P| + E[log 1/P(X)]}.
  - Epiplexity S_T(X) = |P*|.
  - Time-bounded entropy H_T(X) = E[log 1/P*(X)].
  - In the conditional version, symmetry of information fails.
- *Recoding.*
  - For a bijection f computable in time, MDL_{T′}(f⁻¹(X)) ≤ MDL_T(X) + |f| + c.
  - The authors stress that a short, efficient program for f⁻¹ does not give one for f.
  - Theorems 12 and 18 (stated as Theorem 12 in §3 and Theorem 18 in the appendix; same content): for a CSPRNG G, H_Poly(G(U_k)) − H_Poly(U_k) > n − k − nε(k) − c. Deterministic computation creates time-bounded entropy.
  - Theorem 9: for PRG output, epiplexity is near-constant.
- *Factorisation order.*
  - Shannon entropy and K satisfy symmetry of information, so factorisation order does not change total information for them.
  - Theorem 13: for a one-way permutation f with X = U_n and Y = f(X), the sum of time-bounded entropies over the reverse factorisation exceeds that over the forward factorisation by ω(log n). The hypothesis is that one-way permutations exist.
  - Corollary 26: no poly-time probability model fitting the forward direction of a one-way function can satisfy Bayes' theorem.
- *"Likelihood modelling yields more structure than the generator."*
  - Experiments: elementary cellular automaton rule 30 "hard induction" and Markov-chain "easy induction". The model learns an induction strategy absent from the generating program, and epiplexity is higher at intermediate hidden bits h.
  - A "Limited Epiplexity Increase Property" is stated as a conjecture ("seems likely").
  - Emergence (Definition 14) is discussed. Game of Life is not proven to satisfy it.
- *Experiments.*
  - Rule 15: near-zero S and H. Rule 30: maximal H and no S. Rule 54: substantial S.
  - Rule 30 reverse-order prediction keeps a gap, though rule 30 is only believed one-way.
  - Chess: board-then-moves ordering gives higher S and H than moves-then-board. Higher-S ordering matches forward on puzzles and is better on centipawn evaluation.
  - Datasets at 5B tokens and 6×10¹⁸ FLOPs: OpenWebText > Lichess > CIFAR-5M in epiplexity. CIFAR-5M is ">99% random."
  - Scaling extrapolation: language has the highest S and images the lowest.
  - Asymptotic fit: S_∞(X) = β/(1−β)·D₀^β·𝒟^{1−β}.
- *Stated limitations.*
  - Epiplexity is "not a measure of generalization, or a complete theory of learning."
  - Estimates on natural data rely on prequential estimates and scaling-law fits.
  - The cryptographic results need one-way functions or CSPRNGs.
  - The emergence and induction claims are partly conjectural.

### Inferences

**[Inference] No unbounded measure of structure is computable.**
- Every measure in this family that is not resource-bounded (h_x, minimal sufficient statistic, sophistication, effective complexity, depth) is well defined only up to O(log n) or constant terms, and is uncomputable.
- This supports the reader's expectation that "semantic load" is well defined but not computable.
- It also warns that such quantities are only defined up to slack, and some (sophistication) are unstable in their precision parameter. A canonical skeleton's "size" will need a robust variant, e.g. coarse sophistication.

**[Inference] Unbounded derivation adds no information.**
- Gács–Tromp–Vitányi's information non-increase is a precise form of "derived structure adds no information". Algorithmic processing cannot increase what x says about y by more than a constant.
- The scandal of deduction therefore reappears in algorithmic form.
- Logical depth (and its slow-growth law) is the algorithmic measure of "contained but costly to derive".

**[Inference] Epiplexity is the only measure of learner-extractable structure that has theorems attached.** It proves the reader's invariance claim false for bounded learners, at least under standard cryptographic assumptions.
- Order: Theorem 13.
- Recoding: the f / f⁻¹ asymmetry.
- Computation: Theorem 12.
- Epiplexity is also frequency-dependent: it is defined on distributions.

### Gaps

- Bennett's 1988 original was not read. The definition and slow-growth law are taken from Ay et al. and Doty–Moser.
- The Antunes–Fortnow body was not read. The definition of coarse sophistication was checked only via a search summary, so treat it as unverified.
- The last ~70k characters of the epiplexity paper were not read.

---

## Q3. Information-theoretic laws of language bearing on facts (Dębowski), including 2025–2026 work

### Takeaway

Dębowski's facts-and-words theorems bound the growth exponent of the number of inferable independent "facts" by the exponent of block mutual information (Hilberg's law), and that in turn by the PPM vocabulary.

His 2025–26 JMLR paper derives a chain:
- Zipf ⇒ Heaps (Theorems 1–3), for IID and pseudo-mixing processes;
- Heaps ⇒ Hilberg (Theorem 4), for Santa Fe processes;
- Hilberg ⇒ neural scaling lower bounds (Theorem 5), in an information-theoretic framework.

The "facts" are random topic bits. They are not relational content.

### Cited Findings

**Dębowski 2018, *Entropy* 20(2):85** — BODY (theorem sections). [MDPI](https://www.mdpi.com/1099-4300/20/2/85), DOI 10.3390/e20020085, [arXiv 1706.04432](https://arxiv.org/abs/1706.04432).
- *Theorem 9.* For a stationary strongly nonergodic process over a finite alphabet:
  hilb E card U ≤ hilb E I(X₁ⁿ; X_{n+1}^{2n}) ≤ hilb [E G_PPM + card V_PPM].
- *Theorem 10.* The algorithmic analogue, for any stationary finite-alphabet process.
- *Santa Fe process.* All exponents equal 1/α.
- *Ergodic modification.* hilb E I = 1/α but hilb E card U = 0, so the inequality is strict there.
- *Perigraphic processes* have uncomputable measures (Theorem 5).
- Almost-sure versions are open.
- *Definitions.*
  - A fact is a preset IID fair bit Z_k that is recoverable from long text.
  - U(X₁ⁿ) is the initial segment of facts correctly inferred by a fixed g.
  - "Strongly nonergodic" means infinitely many such facts are needed to describe the persistent topic.

**Dębowski 2011, *IEEE Trans. IT* 57:4589–4599** — ABSTRACT ONLY. DOI [10.1109/TIT.2011.2145170](https://doi.org/10.1109/TIT.2011.2145170) (DOI verified; paywalled; open at [arXiv 0810.3125](https://arxiv.org/abs/0810.3125)).
- A text of length n that describes n^β independent facts "in a repetitive way" has at least n^β/log n distinct words.
- This holds under two postulates: words are the nonterminals of the shortest grammar-based code, and the source is finite-energy and strongly nonergodic.

**Dębowski, "From Zipf's law to neural scaling through Heaps' law and Hilberg's hypothesis"** — PARTIAL BODY (§3.1–3.2 and Theorem 1). *JMLR* 27(194):1–35, 2026 ([JMLR page](https://www.jmlr.org/papers/v27/25-3192.html), venue from arXiv/JMLR listing), [arXiv 2512.13491](https://arxiv.org/abs/2512.13491) (v1 Dec 2025, v3 Jun 2026). RECENT.
- *Theorem 1.* Zipf's law with Mandelbrot correction, A⁻_Z k^{−1/β} ≤ p_k ≤ A⁺_Z k^{−1/β} for β ∈ (0,1), implies two "structural inequalities" on the tail mass of the distribution.
- *Theorems 2–3.* Heaps' law for IID and pseudo-mixing processes.
- *Theorem 4.* Hilberg's law for stationary Santa Fe processes.
- *Theorem 5.* Information-theoretic lower bounds on the rate of improvement of cross-entropy with data, model size and compute. It is stated for processes with a lower bound on block entropy, possibly non-stationary. It "does not predict the exact scaling exponents."
- The paper uses *differential* forms of Heaps' and Hilberg's laws.
- From the v2 text via search: Hilberg's hypothesis estimated with PPM "holds more universally and uniformly than Zipf's or Heaps' laws", with β_H ≈ 0.8 across languages.

**Dębowski, multiperiodic processes with sublinear block entropy** — ABSTRACT ONLY. [arXiv 2302.09049](https://arxiv.org/abs/2302.09049) (v5 Jan 2026). Known only from a search snippet: it constructs such processes and notes that Hilberg's law "is deemed to hold for statistical language models."

### Inferences

- **[Inference] Supports:** stable described content forces power-law statistical dependence and vocabulary growth (Theorems 9 and 10).
- **[Inference] Limits:** the facts are frequency-defined random bits, and mutual information can grow by a power law with zero inferable facts. Statistical dependence (what a byte predictor measures) therefore cannot be identified with content. This is consistent with the reader's verdict on the earlier experiment.
- **[Inference] The 2026 result** ties the same statistics to learning curves. It is about predictive loss (surprise), not content.

### Gaps

- I found no 2024 Dębowski paper in the searches.
- I did not read the proofs or the exact assumptions (31)–(32) of Theorem 5 in the 2026 paper.

---

## Q4. Identifiability of meaning, structure or world state from form

### Takeaway

- **Merrill et al. 2021:** a perfect equality-assertion oracle permits emulation of meaning only for strongly transparent languages. With context-dependent reference, emulation is impossible for a constructed class.
- **Merrill et al. 2024:** entailment is recoverable from sentence co-occurrence only under a redundancy-avoiding speaker model. Empirically the sign of the test flips, because of explanatory redundancy.
- **Roeder et al. 2021 and Marconato et al. 2025:**
  - softmax next-token models with equal distributions agree up to invertible linear maps, given diversity;
  - without diversity, they agree up to an "extended linear equivalence" on certain subspaces;
  - relational linear properties hold in all or none of the distribution-equivalent models, but parallelism in the full space does not.
- **Gold 1967 and Angluin 1980:** identification from positive text is impossible for any class containing an infinite chain of languages plus its union. Angluin's tell-tale condition characterises learnable indexed families.
- **Kleinberg–Mullainathan 2024:** *generation* in the limit is possible for every countable collection.
- **Vafa et al. 2024 and 2025:** exact next-token prediction is equivalent to recovering a DFA world, but near-perfect prediction is not near-recovery. Foundation models trained on orbital trajectories do not acquire a Newtonian inductive bias.

### Cited Findings

**Merrill, Goldberg, Schwartz & Smith, TACL 2021** — BODY (§§2–6, App. B headline). [arXiv 2104.10809](https://arxiv.org/abs/2104.10809).
- *Setup.* Contextual denotation ⟦e|κ⟧_L, which depends only on linguistic context (the authors' footnote says it does not depend on world state).
- *Definition 1 (strong transparency).* ⟦e|κ⟧ = ⟦e|λ²⟧ ≠ ∅ or ⟦e|κ⟧ = ∅.
- *Definition 2 (assertion oracle).* ℵ_L(e, e′|κ) = 1 iff ⟦e|κ⟧ = ⟦e′|κ⟧.
- *Definition 3 (ℵ-emulation).* There are an oracle TM μ and a TM δ such that for all L in the class, all κ, and all e, e′ ∈ supp_L(κ): δ(μ_L(e), μ_L(e′)|κ) ⇔ ⟦e|κ⟧ = ⟦e′|κ⟧. Exactness is required.
- *Theorem 1.* TRANSPARENT is ℵ-emulatable, with representation size linear in |e|.
- *Theorem 2.* L_EQ, a Python-based family using `def leq(): return n < M`, is not ℵ-emulatable. A fixed finite set of queries cannot separate L_{m′} from L_∞.
- Extensions: to modal oracles (one model works, the other is ill-posed) and to general relations including entailment (Theorem 5).
- The setup is explicitly an "upper bound" because full oracle access is granted.

**Merrill, Wu, Naka, Kim & Linzen, "Can you learn semantics through next-word prediction? The case of entailment"** — BODY. *Findings of ACL 2024*, pp. 2752–2773, DOI 10.18653/v1/2024.findings-acl.161 (venue verified via the [ACL Anthology page](https://aclanthology.org/2024.findings-acl.161)), [arXiv 2402.13956](https://arxiv.org/abs/2402.13956).
- *Speaker model (from Merrill et al. 2022).* Gricean speakers with belief world w choose y with p(y|x, w) ∝ exp(i_ℓ(y|x, w) − c(y)), where i_ℓ is informativity and c is cost. The corpus is p(z) = E_w ∏ p(z_i|z_{<i}, w).
- *Test.* Ê_p(x, y) = log p(xy) − log p(x$) − log p(yy) + log p(y$), where $ is end of text.
- *Proposition 1.* For a Gricean speaker, Ê_p = E(x, y), and E = 0 indicates entailment. Per the authors' erratum, E = 0 can also arise from near-contradiction, so the test is valid only if near-contradictions are unlikely.
- *Empirical.*
  - The *flipped* test works across RTE, MNLI, WaNLI and ANLI, with GPT-2, OPT, Llama-1/2, Vicuna and Llama-2-Chat.
  - The original direction works for connectives.
  - Flipped ROC-AUC rises during Pythia training, jumping around 1B tokens.
  - Exact AUCs are reported only in figures.
- *Corpus study.* Entailed sentence pairs make up 0.24% (Wikipedia) to 1.88% (Multi-News) of pairs after filtering. That is "orders of magnitude" above the Gricean prediction. Categories: repetition 44.44%, summaries or conclusions 35.56%.
- *Explanatory speakers.* Ê_p = E + Δ(x, y) − Δ(y, y), with Δ(x, y) = c(y) − c(y|x). This can produce the flip. Experimental support is weak.
- The 2022 theory paper is [arXiv 2209.12407](https://arxiv.org/abs/2209.12407) (CoNLL 2022). Its body was NOT READ; its result is as summarised in the 2024 body.

**Roeder, Metz & Kingma, "On linear identifiability of learned representations"** — BODY (§§2–3). *ICML 2021*, PMLR 139:9030–9039 (venue verified via the [PMLR page](https://proceedings.mlr.press/v139/roeder21a.html)), [arXiv 2007.00810](https://arxiv.org/abs/2007.00810).
- *Model family.* p_θ(y|x, S) = exp(f(x)ᵀg(y)) / Σ_{y′∈S} exp(f(x)ᵀg(y′)).
- *Equivalence ~_L.* f′ = Af* and g′ = Bg* for invertible M×M matrices A, B.
- *Diversity condition.* M difference vectors g(y_A) − g(y_B) form invertible matrices under both parameterisations. For a K-class classifier this needs K ≥ M+1.
- *Theorem 1.* Under diversity, p′ = p* ⇒ θ′ ~_L θ*.
- The authors state the family covers CPC, BERT, GPT-2/3 and XLNet.

**Marconato, Lachapelle, Weichwald & Gresele, "All or none: identifiable linear properties of next-token predictors in language modeling"** — PARTIAL BODY (main text to ~100k of 204k characters). *AISTATS 2025*, PMLR 258:4123–4131 (venue verified via the [PMLR page](https://proceedings.mlr.press/v258/marconato25a.html)), [arXiv 2410.23501](https://arxiv.org/abs/2410.23501). RECENT.
- *Model.* p_{f,g}(x_{t+1}|x_{1:t}) ∝ exp(f(x_{1:t})ᵀg(x_{t+1})), with f and g nonparametric and dimension d. Pivoted unembedding g₀(y) = g(y) − g(y₀).
- *Theorem 5.* For models of any dimensions d and d̃, p_{f,g} = p_{f̃,g̃} iff (f, g) ~_EL (f̃, g̃).
  - ~_EL is *extended linear equivalence*: equal dim of M = Im(P_F P_G), and full-rank maps relating the projections of f onto M and of g₀ onto N = ker(P_F P_G)^⊥.
  - No diversity condition is needed, and d ≠ d̃ is allowed.
- *Corollary 6.* With diversity and d = d̃, this reduces to Roeder's ~_L: f = M f̃ and g₀ = M^{−⊤} g̃₀.
- *Relational linearity (Γ-lr, Definition 9).* For a context ⌢ query ⌢ reply split, P_Γ f(s⌢q) = P_Γ(A_q f(s) + a_q) for all s.
- *Theorem 14 ("all or none").* If (f, g) ~_EL (f̃, g̃), f represents q on Γ ⊆ N, and Γ_q ⊆ M, then f̃ represents q on Γ̃ = Im(N⁺P_Γ). The same holds for linear subspaces (ls) and linear probing (lp).
- *Theorem 15.* Vector parallelism is preserved only within N, not in the full space. The authors note that parallelism is observed empirically anyway, and suggest that inductive biases select a subset of models.
- *Stated limitations.*
  - Models must share the same vocabulary; extension to different vocabularies is hypothesised.
  - The model class is misspecified for real data, since it assigns nonzero probability everywhere.
  - Optimisation is ignored.
  - Without diversity, nonlinear distortions are possible (App. B.5).

**Gold 1967, "Language identification in the limit"** — SECONDARY. *Information and Control* 10:447–474, DOI [10.1016/S0019-9958(67)91165-5](https://doi.org/10.1016/S0019-9958(67)91165-5) (DOI verified; ScienceDirect returned 403 so the original was not read; a 1964 RAND version is [RM-4136](https://www.rand.org/pubs/research_memoranda/RM4136.html), not read).
- Checked against [Wikipedia: Language identification in the limit](https://en.wikipedia.org/wiki/Language_identification_in_the_limit) (BODY of the secondary).
- *Text* = an enumeration of all strings of L. *Complete presentation (informant)* = all strings labelled for membership.
- *Identification in the limit.* Finitely many wrong guesses, then the learner sticks to a correct representation, without announcing convergence.
- *Gold Theorem I.8.* A class containing L₁ ⊊ L₂ ⊊ … together with ∪L_i is not learnable from text. Finite languages are learnable from text; regular languages are not. With complete presentation, primitive recursive, context-sensitive, context-free and regular classes are listed as learnable.
- The SEP entry on Formal Learning Theory (PARTIAL BODY, [SEP](https://plato.stanford.edu/entries/learning-formal/)) frames this as "reliable" convergence from complete data. It covers statistical "identification in chance" (Genin & Kelly 2017), not Gold's text result.

**Angluin 1980, "Inductive inference of formal languages from positive data"** — SECONDARY. *Information and Control* 45:117–135, DOI [10.1016/S0019-9958(80)90285-5](https://doi.org/10.1016/S0019-9958(80)90285-5) (DOI verified; not read). Via Wikipedia:
- An indexed family of recursive languages is learnable in the limit from text iff a tell-tale finite set exists for each language. The effective version requires the tell-tales to be uniformly enumerable.
- Finite thickness suffices for learnability.
- Finite elasticity suffices for learnability of r.e. classes (Wright).

**Kleinberg & Mullainathan, "Language generation in the limit"** — ABSTRACT ONLY. [arXiv 2404.06757](https://arxiv.org/abs/2404.06757) (2024). RECENT.
- An adversary enumerates a target L from a countable candidate list.
- There is an agent that, after finitely many steps, produces only new strings of L, for *every* countable list.
- The authors contrast this with the negative results for identification.
- Venue not verified.

**Vafa, Chen, Rambachan, Kleinberg & Mullainathan, "Evaluating the world model implicit in a generative model"** — BODY. *NeurIPS 2024* (venue verified via the [NeurIPS proceedings page](https://proceedings.neurips.cc/paper_files/paper/2024/hash/2f6a6317bada76b26a4f61bb70a7db59-Abstract.html)), [arXiv 2406.03689](https://arxiv.org/abs/2406.03689).
- *Proposition 2.3.* A model recovers the DFA iff it does exact next-token prediction (legal continuations).
- *Myhill–Nerode boundary metrics.* Compression precision; distinction precision and recall.
- *NYC taxi.* Next-token validity 1.00, but compression precision 0.10 / 0.05 / 0.50 for the shortest-path / noisy / random-walk training sets.
- *Othello.* Trained on championship games: compression 0.00, distinction recall 0.27. Trained on synthetic games: 0.98 / 0.99 / 1.00.
- *Limitations.* DFA worlds only; results are threshold-dependent.

**Vafa, Chang, Rambachan & Mullainathan, "What has a foundation model found? Using inductive bias to probe for world models"** — ABSTRACT ONLY. *ICML 2025* (as listed on arXiv), [arXiv 2507.06952](https://arxiv.org/abs/2507.06952). RECENT.
- The "inductive bias probe" adapts the model to synthetic tasks generated from a postulated world model.
- Models trained on orbital trajectories fail to apply Newtonian mechanics to new tasks. The authors conclude the models learn "task-specific heuristics that do not generalize."
- Another 2025 follow-up found by search: chess state-tracking evaluation, [arXiv 2508.19851](https://arxiv.org/abs/2508.19851). NOT READ.

**Formal and theoretical responses to Bender & Koller 2020** ([ACL 2020.acl-main.463](https://aclanthology.org/2020.acl-main.463/); NOT READ in this session, except as characterised by the responses below):
- **Søgaard 2023**, "Grounding the vector space of an octopus: word meaning from raw text" — ABSTRACT ONLY. *Minds and Machines* 33:33–54, DOI [10.1007/s11023-023-09622-4](https://doi.org/10.1007/s11023-023-09622-4) (DOI verified; abstract read via Crossref).
  - He conjectures that reference "is probably learnable from raw text alone." His argument: "higher-order concept co-occurrence statistics are stable across languages and across modalities", and such statistics "are sufficient to establish what words refer to."
  - Support is a literature survey, a thought experiment and an experiment. There is no theorem.
- **Piantadosi & Hill 2022**, "Meaning without reference in large language models" — ABSTRACT ONLY. [arXiv 2208.02957](https://arxiv.org/abs/2208.02957).
  - Conceptual-role account: meaning comes from relations among internal states and "cannot be determined from a model's architecture, training data, or objective function."
  - No formal results in the abstract.
- **Search-level only:** Sahlgren & Carlsson 2021 and Gubelmann 2023 argue that the octopus applies at most to referential, not inferential, meaning. NOT READ.
- Merrill et al. 2021 remains the only *formal* impossibility result in this set.

### Inferences

**[Inference] "Any learner from the same records arrives at the same structure."**
- *Strongest formal support:* Marconato et al. Theorem 5. All softmax next-token predictors that induce the same distribution are related by an explicit extended-linear equivalence, even across dimensions. Relational linear structure (Γ-lr, linear probes) is shared all-or-none.
- *What it does not cover:*
  - It holds only for *distribution-equivalent* models. Finite learners differ.
  - It fails for full-space parallelism.
  - It requires the same vocabulary, so it says nothing yet about recoded or resegmented corpora.
  - It is about the frequency distribution, which the reader treats as surprise, not content.
- *Further limit:* Vafa et al. 2025 show that matching training-task performance does not yield the same inductive bias.

**[Inference] Contained but not extractable.**
- Merrill 2021 Theorem 2 and Gold/Angluin give the "contained but not extractable" boundary.
- With context-dependent reference, a structure fully determined by an ideal oracle is not computably emulatable.
- From positive text alone, superfinite-type classes are not identifiable.
- Kleinberg–Mullainathan show that *producing* valid new strings is easier than identifying the language. Fluent generation is therefore not evidence that the structure was recovered.

**[Inference] Canonical skeleton.** The Myhill–Nerode congruence is the best existing exact example of an encoding-invariant canonical skeleton recoverable from behaviour. It is unique up to isomorphism and its size is the number of states. It applies only to regular worlds.

### Gaps

- The second half of the Marconato body was not read: appendices, including steering.
- I did not read the Kleinberg–Mullainathan body, its follow-ups (e.g. arXiv 2505.21819, 2501.04179, seen in search), or the Vafa 2025 body.
- Bender & Koller and Sahlgren & Carlsson were not read in this session.
- Stochastic positive-presentation results (Horning 1969; Angluin 1988) were not checked.

---

## Q5. Invariance of learned structure under recoding, resegmentation and reordering; inductive bias

### Takeaway

**Unbounded case.**
- Kolmogorov complexity and the Solomonoff prior are machine-independent up to additive or multiplicative constants.
- But for any single string there is a universal machine making it trivially simple. Invariance is asymptotic, not per-object.

**Bounded case.** Epiplexity proves non-invariance under hard-to-invert recodings and under reordering (cryptographic assumptions).

**Tokenisation.** Gastaldi et al. prove exactly when a tokenizer preserves consistency of LM estimation: the tokenizer must round-trip the true distribution, κτp* = p*.

**Empirical work on reordering.**
- MLMs trained on word-shuffled sentences still do well downstream (Sinha et al. 2021).
- GPT-2 learns deterministic "impossible" reorderings worse than English and nondeterministic shuffles worst (Kallini et al. 2024).

**No-free-lunch** makes the learner's bias indispensable.

### Cited Findings

**Rathmanner & Hutter 2011, "A philosophical treatise of universal induction"** — PARTIAL BODY (§§6–8). *Entropy* 13:1076–1136, DOI [10.3390/e13061076](https://doi.org/10.3390/e13061076) (DOI verified), [arXiv 1105.5721](https://arxiv.org/abs/1105.5721).
- *Deterministic total bound.* Σ_t |1 − M(x_t|x_{<t})| ≤ K(x_{1:∞}) ln 2 for computable deterministic x.
- *Solomonoff 1978 bound.* For any computable μ, Σ_t Σ_{x_{1:t}} μ(x_{<t})(M(x_t|x_{<t}) − μ(x_t|x_{<t}))² < K(μ) ln 2 + O(1). So M converges to μ with μ-probability 1.
- *Reference machine.* "as measured against the UTM U there is another UTM machine U′ for which x has Kolmogorov complexity 1." The authors treat this as handled only by a "short compiler assumption" for "natural" machines. They state that choice of reference machine "is equivalent to a choice of encoding scheme" and call it "one of the outstanding problems."
- The universal prior "approximately satisfies both, reparametrization and regrouping invariance."
- Gács–Tromp–Vitányi (above): K is "machine-independent up to an additive constant", and algorithmic processing cannot increase mutual information by more than a constant.
- Li & Vitányi, *An Introduction to Kolmogorov Complexity and Its Applications*, 4th ed., Springer 2019, DOI [10.1007/978-3-030-11298-1](https://doi.org/10.1007/978-3-030-11298-1) (DOI verified; paywalled; not read).

**Wolpert 1996, "The lack of a priori distinctions between learning algorithms"** — NOT READ (paywalled). *Neural Computation* 8:1341–1390, DOI [10.1162/neco.1996.8.7.1341](https://doi.org/10.1162/neco.1996.8.7.1341) (DOI verified). The content summary (uniform averaging over targets equalises off-training-set error) is from memory and must be checked.

**Epiplexity** (Q2) — PARTIAL BODY.
- Bijection bound MDL_{T′}(f⁻¹(X)) ≤ MDL_T(X) + |f| + c, with the f / f⁻¹ asymmetry.
- Theorem 13: order-dependence for one-way permutations.
- Chess ordering experiment. [arXiv 2601.03220](https://arxiv.org/html/2601.03220).

**Gastaldi, Terilla, Malagutti, DuSell, Vieira & Cotterell, "The foundations of tokenization: statistical and computational concerns"** — PARTIAL BODY (to 100k of 135k). [arXiv 2407.11606](https://arxiv.org/abs/2407.11606). Search results list it at ICLR 2025 ([ICLR proceedings](https://proceedings.iclr.cc/paper_files/paper/2025/hash/b3748cdac932d91f0a51a37db90dec50-Abstract-Conference.html)); arXiv v4 names no venue. RECENT.
- *Definitions.*
  - A tokenizer is a pair of stochastic maps: encoder τ: Σ* ⇝ Δ* and decoder κ: Δ* ⇝ Σ*.
  - Consistent w.r.t. p: κτp = p.
  - Exact: κτ = id.
- *Proposition 3.1.* Exact iff consistent for every p.
- *Theorem 3.1 (fundamental principle).* If {q_n} is a consistent estimator of τp*, then {κq_n} is a consistent estimator of p* iff κτp* = p*. Consistency here means pointwise convergence.
- *Proposition 3.2.* If exact, then κ is deterministic on supp τ, τ is injective, and κ is surjective.
- *Definition 4.1.* "Bijective" = τ-deterministic and exact.
- Non-injective τ can break consistency. Ambiguity from non-injective κ can be spurious, stochastic or linguistic.
- *Computational results.* For multiplicative decoders with trivial kernel, each text has finitely many preimages (Corollary 5.0.1). Bounded-variation maps that preserve rational sets are subsequential (finite-state transducers).

**Sinha, Jia et al. 2021, "Masked language modeling and the distributional hypothesis: order word matters pre-training for little"** (the extracted text shows only the first two authors, Koustuv Sinha and Robin Jia; the rest of the author list was not verified) — ABSTRACT and intro read. [arXiv 2104.06644](https://arxiv.org/abs/2104.06644).
- MLMs pre-trained on sentences with randomly shuffled word order "still achieve high accuracy after fine-tuning on many downstream tasks." They also do "surprisingly well" on some parametric syntactic probes.
- The authors conclude that "purely distributional information largely explains the success of pretraining."
- I believe the venue is EMNLP 2021; not verified.

**Kallini, Papadimitriou, Futrell, Mahowald & Potts, "Mission: impossible language models"** — ABSTRACT and search summary only. *ACL 2024*, pp. 14691–14714, [ACL Anthology 2024.acl-long.787](https://aclanthology.org/2024.acl-long.787), [arXiv 2401.06416](https://arxiv.org/abs/2401.06416). RECENT.
- GPT-2 small on BabyLM-derived "impossible languages": sentence-level word shuffles, full and partial reversals, and count-based rules. It "struggles to learn impossible languages when compared to English."
- Nondeterministic shuffle has the highest perplexity, followed by the deterministic shuffles.

### Inferences

**[Inference] What the reader can claim.**
- *Unbounded learners:* for a bijective computable recoding f, structure changes by at most K(f) + O(1). That constant is negligible per symbol asymptotically, but not per finite span.
- *Bounded learners:* only recodings that are efficiently computable in both directions are safe. Theorem 13 shows reordering is not safe.
- *Tokenisation:* resegmentation preserves what a consistent estimator converges to iff the tokenizer round-trips the true distribution (Gastaldi Theorem 3.1). That is a precise, checkable condition for "same records, different segmentation."

**[Inference] Reordering and inductive bias.** Sinha shows a downstream-task learner barely needs word order. Kallini shows a predictor's loss is sensitive to reorderings. Together they say the answer depends on the learner's inductive bias and on the read-out task. This is exactly what no-free-lunch predicts.

### Gaps

- I found no theorem on invariance of *learned representations* (as opposed to estimated distributions) under symbol bijection or resegmentation across *different vocabularies*. Marconato et al. explicitly leave different vocabularies as a hypothesis.
- The Wolpert body was not read.

---

## Q6. Paraphrase-invariant canonical forms, coverage of questions, commands and affect, measures of content, and complexity of equivalence

### Takeaway

- AMR and UMR aim at abstraction from syntax, but they do not guarantee a unique representation per meaning.
- AMR covers:
  - questions, via `amr-unknown`;
  - commands, via `:mode imperative`;
  - expressives, via `:mode expressive`;
  - negation, via `:polarity -`.
- AMR omits tense, quantifier scope, number and cross-sentence coreference.
- UMR adds aspect, scope, document-level coreference, temporal dependencies, and modal dependencies with epistemic strength.
- Smatch, the standard similarity score, needs a variable alignment that is NP-complete to find. It is not a content measure.
- Inquisitive semantics gives a single truth-conditional-style content type for statements and questions.
- I found no "amount of content" measure defined on any of these representations.

### Cited Findings

**AMR guidelines** — BODY (the guideline document, partly truncated by the tool). [amr-guidelines/amr.md](https://github.com/amrisi/amr-guidelines/blob/master/amr.md).
- *Questions.* "AMR uses the concept `amr-unknown` (in-place!) to indicate questions."
  - Wh-questions place it at the questioned argument.
  - Yes/no questions use `:polarity (amr-unknown)`.
  - Whether-clauses use `truth-value` with `:polarity-of`.
- *Commands.* `:mode imperative`.
- *Expressives.* `:mode expressive` is for interjections like "ah, ha, hmm, oh, wow, yippee". It is explicitly not for emphasis, "!" or disfluency.
- *Other roles.* `:polite` exists. Modals map to frames such as `possible-01`, `obligate-01`, `permit-01`, `recommend-01`, `likely-01`.
- *Not represented:* tense and aspect except an explicit `:time`, articles, number, quantifier scope, cross-sentence coreference.
- *Paraphrase.* One AMR "may represent any number of natural language sentences." The guidelines admit similar sentences may get different AMRs.
- Original paper: Banarescu et al. 2013, [ACL Anthology W13-2322](https://aclanthology.org/W13-2322/). NOT READ.

**Van Gysel et al. 2021, "Designing a Uniform Meaning Representation for natural language processing"** — PARTIAL BODY (§§3–5). *KI – Künstliche Intelligenz* 35:343–360, DOI [10.1007/s13218-021-00722-w](https://doi.org/10.1007/s13218-021-00722-w) (DOI verified). Open copy: [NSF PAR](https://par.nsf.gov/servlets/purl/10288269).
- UMR is based on AMR, extended cross-lingually, and adds a document-level graph.
- *Aspect.* Five base values (State, Habitual, Activity, Endeavor, Performance) arranged in a lattice of coarser values.
- *Scope.* An optional `scope` node, which supports conversion to first-order logic.
- *Document level.* Entity and event coreference, temporal dependencies (in lieu of tense), and modal dependencies.
- *Modal dependencies.* They link events to conceivers, with strength and polarity values from FactBank: AFF, PARTAFF, NEUTAFF, NEUTNEG, PARTNEG, NEG.
- The pages I read did not discuss how speech-act mode is handled in UMR beyond AMR's roles.

**Ciardelli, Groenendijk & Roelofsen 2013, "Inquisitive semantics: a new notion of meaning"** — BODY (§§2–3). *Language and Linguistics Compass* (open copy at [ILLC project PDF](https://projects.illc.uva.nl/inquisitivesemantics/assets/files/papers/CiardelliGroenendijkRoelofsen2013_Compass.pdf)). Book: Ciardelli, Groenendijk & Roelofsen, *Inquisitive Semantics*, OUP 2019, open access at [OAPEN](https://library.oapen.org/handle/20.500.12657/25127) (not read).
- **One-paragraph summary.**
  - An information state is a set of worlds.
  - An issue over s is a non-empty, downward-closed set of enhancements of s that covers s.
  - A discourse context c is a non-empty, downward-closed set of states. Its information info_c = ∪c, and it is inquisitive iff info_c ∉ c.
  - A meaning is a context-update function satisfying a compatibility condition, f(c′) = f(c) ∩ c′ for c′ ≥ c. So each meaning is identified with a static proposition f(c_⊤).
  - Propositions are non-empty, downward-closed sets of states (Definition 15).
  - The informative content of a proposition is the union of its states. A proposition is inquisitive when that union is not itself in it, i.e. it offers several maximal alternatives.
  - Statements and questions thus share one content type, ordered by inclusion (entailment). This gives a frequency-free, truth-condition-based "content" for questions.

**Cai & Knight 2013, "Smatch: an evaluation metric for semantic feature structures"** — PARTIAL BODY. [ACL Anthology P13-2131](https://aclanthology.org/P13-2131/).
- The score is the maximum F-score of triple overlap over one-to-one variable matchings.
- The authors state that finding the optimal alignment "is NP-complete." They use ILP and hill-climbing.

**Undecidability of equivalence** — standard background, NOT READ here. Validity, and hence logical equivalence, of first-order sentences is undecidable (Church 1936; Turing 1936). Any meaning representation with a sound and complete translation into full first-order logic inherits undecidable equivalence. UMR's scope annotation is explicitly designed to support FOL conversion (Van Gysel et al., above).

### Inferences

**[Inference] No guaranteed canonical forms.**
- Neither AMR nor UMR guarantees canonical forms. Paraphrase invariance is an annotation aspiration, and graph identity up to Smatch alignment is NP-hard to test.
- A provably canonical skeleton exists only in restricted settings:
  - minimal DFA (Myhill–Nerode);
  - classical propositions as sets of worlds (Carnap Cont);
  - inquisitive propositions as downward-closed sets of states.
- In each of these, "size" must be chosen: the number of excluded worlds, or the number of alternatives. That is Carnap-style counting, not description length.

**[Inference] Coverage of the reader's categories.**
- The reader's semantic load over statements, questions, commands and affect has the following formal homes:
  - inquisitive content for statements and questions;
  - AMR/UMR `:mode` and modal dependency for commands and epistemic stance;
  - AMR `:mode expressive` for interjections.
- There is no integrated content measure across them.

### Gaps

- I did not read the UMR guideline document itself; the article was read instead.
- I did not read the AMR original, Bos 2016 (AMR-to-FOL; [ACL J16-3006](https://aclanthology.org/J16-3006/)), discourse representation theory sources, or Potts on expressives (*The Logic of Conventional Implicatures*, OUP 2005).

---

## Q7. Is there an existing quantity playing the role of "semantic load", and an existing formal statement that "text contains the structure it makes derivable"?

### Takeaway

No existing quantity is at once:
- relational,
- frequency-free,
- paraphrase-invariant,
- the size of a canonical skeleton, and
- defined for natural-language spans.

There are, however, exact formal statements of "contains what it makes derivable", and each carries a proven cost. The candidate pieces are listed under Inferences.

### Cited Findings

- Carnap–Bar-Hillel Cont: [SEP](https://plato.stanford.edu/entries/information-semantic/).
- Hintikka depth vs surface information, as stated in D'Agostino–Floridi 2009 (BODY): [UH PDF](https://uhra.herts.ac.uk/id/eprint/2273/1/903002.pdf).
- Shallow information content and the ⊢_k hierarchy, from the same paper.
- Information non-increase, Gács–Tromp–Vitányi: [arXiv math/0006233](https://arxiv.org/abs/math/0006233).
- Structure functions and the minimal sufficient statistic, Vereshchagin–Vitányi: [arXiv cs/0204037](https://arxiv.org/abs/cs/0204037).
- Effective complexity and depth, Ay et al.: [arXiv 0810.5663](https://arxiv.org/abs/0810.5663).
- Epiplexity: [arXiv 2601.03220](https://arxiv.org/html/2601.03220).
- Merrill 2021 Theorem 2: [arXiv 2104.10809](https://arxiv.org/abs/2104.10809).
- Marconato Theorem 5: [arXiv 2410.23501](https://arxiv.org/abs/2410.23501).

### Inferences

**[Inference] Formal statements that "text contains what it makes derivable".**
- (a) Cont closed under consequence, equivalently Hintikka's depth information. Proven costs: non-computable, and deduction is uninformative.
- (b) K(f(x)) ≤ K(x) + K(f) + O(1), and information non-increase. Cost: derivation adds nothing up to a constant.
- The reader's thesis is (a) or (b). To avoid the scandal, the programme should state a two-level theory:
  - unbounded content (depth information or the minimal sufficient statistic);
  - effort-indexed extracted content (D'Agostino–Floridi ⊢_k or SI, or epiplexity S_T).

**[Inference] Candidate stand-ins for "semantic load".** Each needs a definition chosen to be invariant under paraphrase (and under recoding, where that applies).
- (i) Size of a minimal sufficient statistic or sophistication of a paraphrase-class representative. Well defined to within O(log n), uncomputable, and unstable in its precision parameter.
- (ii) Number of excluded state descriptions (Carnap). Exact, but relative to a chosen language and m-function.
- (iii) Number of Myhill–Nerode classes. Exact and canonical, but only for regular worlds.
- (iv) Epiplexity. Computable as an estimate, but frequency- and compute-dependent, so it is not the reader's notion.

**[Inference] Main formal threats to the programme.**
- Merrill 2021 Theorem 2: content determined but not emulatable.
- Gold Theorem I.8: non-identifiability from positive text.
- Epiplexity Theorems 12 and 13: non-invariance for bounded learners.
- Marconato Theorem 5: architecture-invariance only modulo extended-linear equivalence, only for distribution-equivalent models with a shared vocabulary.

### Gaps

- I did not search specifically for paraphrase-invariant information measures in NLP. For example, Kuhn, Gal & Farquhar's "semantic entropy" clusters outputs by bidirectional entailment, but it is frequency-based; not checked.
