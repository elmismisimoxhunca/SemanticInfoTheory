# Semantic information and what can be identified from text alone

Reading-status legend, used on every item:
- **BODY**: I read the relevant sections of the source text in this session.
- **PARTIAL BODY**: I read part of the text (say which part).
- **ABSTRACT ONLY**: I read only the abstract or landing page.
- **NOT READ (background)**: I did not open this source in this session. The statement comes from standard background knowledge and must be checked before anyone relies on it. Each one has a URL or DOI so it can be checked.

Mappings to the reader's programme are labelled **[Inference]**.

Budget note: I made about 18 tool calls. The central sources I read in the body are the two SEP entries (partly), Merrill et al. 2021, Finzi et al. 2026 (epiplexity), Dębowski 2018, Vafa et al. 2024 and Roeder et al. 2020. Many classical items are marked NOT READ (background). Treat those as pointers to check, not as verified quotations.

---

## Q1. Classical semantic information: Carnap–Bar-Hillel, Hintikka, the scandal of deduction, depth-bounded logics, Floridi, Dretske and situation theory

### Takeaway
- Carnap and Bar-Hillel defined content in a way that has nothing to do with truth. Content is the set of possibilities a sentence excludes. Their measures cont and inf are both functions of a logical (a priori) probability. This has two consequences: (a) contradictions get maximal content, and (b) logically valid inferences carry zero information.
- Hintikka's depth information, D'Agostino and Floridi's depth-bounded logics, and Jago's syntactically individuated worlds all try to separate what is stated from what is derivable. They do it by bounding the inference resources of the agent.
- Floridi's strongly semantic information makes truth a requirement (the veridicality thesis). Dretske and situation/channel theory define information as reliable correlation between situations.
- None of these frameworks defines content as relations within a body of records with no probability measure at all. Carnap's set-valued Cont(s) is the closest match.

### Cited Findings
- **Carnap and Bar-Hillel 1952 (as reported by the SEP)** [PARTIAL BODY of the SEP entry; original NOT READ]
  - The theory is stated for monadic predicate logic. With n predicate letters there are 2^(2^n) "state descriptions" (possible worlds).
  - Cont(s) is the set of worlds that entail ¬s. The intension of s and Cont(s) partition the set of worlds W.
  - The quantitative measures, from the a priori probability p(s):
    - cont(s) = 1 − p(s)
    - inf(s) = log₂(1/(1 − cont(s)))
  - cont is additive over *content-independent* sentences. inf is additive over *inductively independent* sentences.
  - Inverse range principle: information goes down as probability goes up.
  - Bar-Hillel–Carnap paradox: Cont(⊥) = W, cont(⊥) = 1, inf(⊥) = ∞. Their reply (1952:229): a contradiction "asserts too much; it is too informative to be true."
  - Logical truths: cont(⊤) = inf(⊤) = 0. This is the scandal of deduction. Their reply (1952:223) is that there is another, "psychological" sense of information that may be non-zero.
  - Sources: [SEP, Semantic Conceptions of Information](https://plato.stanford.edu/entries/information-semantic/). Original: Carnap & Bar-Hillel, *An Outline of a Theory of Semantic Information*, MIT RLE Tech. Rep. 247 (1952), [MIT DSpace handle 1721.1/4821](https://dspace.mit.edu/handle/1721.1/4821) (NOT READ).
- **Hintikka 1970 and 1973, surface and depth information** [SEP PARTIAL BODY; original NOT READ]
  - Hintikka extended Carnap–Bar-Hillel to full polyadic first-order logic.
  - The SEP calls the attempt "technically heroic if ultimately unsuccessful."
  - The SEP (citing Sequoiah-Grayson 2008) says only a fragment of first-order deductions get non-zero information. All deductions in monadic predicate logic and in propositional logic still get 0.
  - Sources: [SEP, Logic and Information](https://plato.stanford.edu/entries/logic-information/); [SEP, Semantic Conceptions](https://plato.stanford.edu/entries/information-semantic/).
  - Background, NOT READ: surface information is computed over "constituents" (normal-form disjunctions) up to a given quantificational depth. Some of those constituents are inconsistent, but the inconsistency only shows at greater depth. Depth information is the limit after all inconsistent constituents have been eliminated. A deduction can raise surface information because it eliminates trivially inconsistent constituents. Original: Hintikka, "Surface information and depth information", in Hintikka & Suppes (eds.), *Information and Inference*, Synthese Library vol. 28, Reidel 1970. Verify the chapter DOI on [SpringerLink](https://link.springer.com/book/10.1007/978-94-010-3296-4); I did not confirm the chapter DOI.
- **D'Agostino and Floridi 2009, depth-bounded logics** [SEP PARTIAL BODY]
  - They give a hierarchy of propositional logics, each decidable in polynomial time, ordered by the inferential resources needed.
  - They claim the hierarchy represents increasing levels of informativeness of deduction.
  - Source: [SEP, Logic and Information](https://plato.stanford.edu/entries/logic-information/).
  - Original: D'Agostino & Floridi, "The enduring scandal of deduction", *Synthese* 167 (2009) 271–315. The DOI I recall, 10.1007/s11229-008-9409-4, was NOT verified in this session.
  - Background, NOT READ: depth k is the number of nested uses of "virtual information", meaning case splits on information the agent does not actually hold. Depth 0 uses only "actual" information via introduction and elimination rules. The limit of the hierarchy is classical propositional logic.
- **Jago 2009** [SEP PARTIAL BODY]
  - Deduction eliminates epistemically possible worlds. Those worlds are individuated syntactically, as possible results of step-wise rule-governed inference.
  - Which rules an agent can access determines its "range of discrimination."
  - Source: [SEP, Logic and Information](https://plato.stanford.edu/entries/logic-information/).
- **Sequoiah-Grayson** [SEP PARTIAL BODY]
  - 2007: a contingency requirement on informativeness.
  - 2008: the limits of Hintikka's measure.
  - 2013 and 2016: categorial information theory, where a grammar is a set of processing constraints and information is held as a database.
  - Source: [SEP, Logic and Information](https://plato.stanford.edu/entries/logic-information/).
- **The SEP's three stances on information** [SEP PARTIAL BODY]
  - Information as *range* (Carnap–Bar-Hillel, epistemic and dynamic epistemic logic).
  - Information as *correlation* (situation theory, channel theory, Dretske).
  - Information as *code* (categorial and substructural logics, labelled deduction, justification logic).
  - The entry says the three are "by no means incompatible, but neither are they necessarily reducible to each other."
  - Source: [SEP, Logic and Information](https://plato.stanford.edu/entries/logic-information/).
- **Floridi 2004 and 2005, strongly semantic information** [SEP PARTIAL BODY]
  - Information is "well-formed, meaningful, and truthful data."
  - Θ(σ) is the distance between σ and the situation it describes, ranging over [−1, 1].
  - Informativeness ι(σ) = 1 − Θ(σ)². This avoids the paradox because contradictions get ι = 0.
  - A false statement can still be more informative than a true but vague one.
  - Veridicality thesis: semantic information must be true.
  - Sources: [SEP, Semantic Conceptions](https://plato.stanford.edu/entries/information-semantic/). Original: Floridi, "Outline of a theory of strongly semantic information", *Minds and Machines* 14 (2004) 197–221. The DOI I recall, 10.1023/B:MIND.0000021684.50925.c9, was NOT verified.
- **Dretske 1981 and informational semantics** [SEP PARTIAL BODY]
  - Meaning rests on information-carrying causal or nomic relations.
  - This runs into the disjunction problem (Fodor's answer is asymmetric dependence).
  - Source: [SEP, Semantic Conceptions](https://plato.stanford.edu/entries/information-semantic/).
- **Barwise 1993, channel theory** [SEP PARTIAL BODY]
  - An information channel is a relation x ⇢ y between situations.
  - Soundness axiom: c: φ → ψ holds iff for all x, y, if x ⇢ y and x:φ, then y:ψ.
  - Barwise & Seligman (1997) develop this into "Information Flow." Restall and Mares connect it to Routley–Meyer ternary semantics.
  - Source: [SEP, Semantic Conceptions](https://plato.stanford.edu/entries/information-semantic/).

### Inferences
- **[Inference] Content without truth.**
  - Carnap–Bar-Hillel's *Cont(s)* is a set of excluded state descriptions. It is defined without truth and without frequencies.
  - The quantitative *cont* and *inf* need a measure, but it is a logical a priori measure (m-function), not an empirical frequency.
  - So "the man bit the dog" and "the dog bit the man" get equal cont under any symmetric m-function. This is the closest classical support for "content ≠ surprise."
  - Floridi's account is the opposite: content is tied to truth. It contradicts the reader's truth-free notion.
- **[Inference] Stated vs derivable.**
  - In Carnap–Bar-Hillel, Cont is closed under logical consequence. A body of records therefore "contains" every consequence. This is exactly the reader's thesis that "records contain whatever is derivable." It is also exactly what generates the scandal of deduction: deriving a conclusion adds nothing.
  - Hintikka, D'Agostino–Floridi and Jago put the stated/derivable distinction back in by indexing it to inference depth or resources.
  - The reader needs both levels. Depth-unbounded content (Hintikka's depth information, or Carnap's Cont) is "what the records contain." Depth-bounded content is "what a given learner has extracted."
  - The depth-bounded hierarchy is the best existing formal model of the gap between the two.
- **[Inference] Contradictions.**
  - The reader must decide how to handle the Bar-Hillel–Carnap paradox. Under a consequence-closed notion, inconsistent records contain everything.
  - Options: a paraconsistent or relevant consequence relation (channel theory connects to relevance logic), or depth-bounded content.

### Gaps
- I did not read the Hintikka 1970 original, D'Agostino–Floridi 2009, Jago 2009, or Floridi's original papers. Their statements above are as summarised by the SEP, plus labelled background.
- The second half of the SEP Logic and Information entry was not read (characters 100,000 onward).
- I did not check 2020–2026 work on surface and depth information (Panahy 2023, Hernandez & Quiroz 2022, Negro 2022 and Ramos Mendonça 2022 are cited in the SEP but not read).

---

## Q2. Algorithmic accounts of structure vs randomness, and resource dependence

### Takeaway
- Classical algorithmic information splits K(x) into a "model" part and a "noise" part. The tools are two-part codes, Kolmogorov structure functions, sophistication and effective complexity. Logical depth instead measures how long it takes to compute x from a short description.
- These quantities are uncomputable and sensitive to definitional constants. Sophistication-type measures are also unstable under small changes of the significance parameter.
- The 2026 epiplexity proposal (Finzi et al.) is the most direct formalisation so far of "structure a bounded learner can extract." It is explicitly observer-dependent: it depends on the time bound T and on the model class. It is *not* invariant under computable bijections unless the inverse is also efficiently computable.

### Cited Findings
- **Epiplexity (Finzi, Qiu, Jiang, Izmailov, Kolter, Wilson; arXiv:2601.03220 v2, March 2026)** [PARTIAL BODY: about the first 100k of 270k characters] — RECENT
  - *Definition 7 (T-time model).* A prefix-free program P that can both sample x and evaluate P(x) within T(n) steps on a fixed universal prefix-free TM, and that defines a normalized distribution.
  - *Definition 8.*
    - P* = argmin over P ∈ 𝒫_T of { |P| + E[log 1/P(X)] }, with ties broken by the shorter program.
    - Epiplexity S_T(X) = |P*|.
    - Time-bounded entropy H_T(X) = E[log 1/P*(X)].
    - MDL_T = S_T + H_T.
  - *Conditional version (Definition 11).* H_T(Y,X) − H_T(X) ≠ H_T(Y|X) in general. Symmetry of information fails under time bounds.
  - *Properties.*
    - MDL_T is non-increasing in T.
    - For a bijection f computable in time, MDL_{T'}(f⁻¹(X)) ≤ MDL_T(X) + |f| + c.
    - The paper stresses that a short, efficient program for f⁻¹ does not give one for f.
  - *Theorem 9.* For a cryptographically secure PRG output, polynomial-time-bounded entropy is near-maximal and epiplexity is near-constant.
  - *Theorem 10.* Assuming non-uniformly secure one-way functions, there exist X_n with S_Poly(X_n) = Ω(log n). The proof is non-constructive.
  - *Theorem 12 ("computation creates information").* H_Poly(G(U_k)) − H_Poly(U_k) > n − k − nε(k) − c.
  - The paper also claims, at abstract level, that data *ordering* matters for bounded learners and that likelihood modelling can produce programs more complex than the generating process. I did not read those sections (5.2, App. A.5).
  - *Estimation.* Prequential: area under the training-loss curve above the final loss. Requential: sum of KL divergences between teacher and student checkpoints.
  - *Stated limitations.* Prequential estimates are heuristic. The two estimators differ by several times. The random/structure split depends on compute and model class. Epiplexity is not a guarantee of out-of-distribution generalisation. Sophistication-style quantities are hard to pin down because of Chaitin incompleteness.
  - Sources: [arXiv HTML](https://arxiv.org/html/2601.03220); [abs](https://arxiv.org/abs/2601.03220).
  - Search results also showed 2026 follow-ups ("Financial Epiplexity", arXiv 2607.02695; "Thermodynamic Limits of Physical Intelligence", arXiv 2602.05463). NOT READ.
- **Kolmogorov structure functions and algorithmic sufficient statistics (NOT READ, background)**
  - h_x(α) = min{ log|S| : x ∈ S, K(S) ≤ α }.
  - A set S is an algorithmic sufficient statistic if K(S) + log|S| = K(x) + O(1).
  - Vereshchagin & Vitányi (2004) prove that the structure function can take essentially any shape allowed by the constraints, and that it is not computable, though it is upper semicomputable in suitable form.
  - Sources: Vereshchagin & Vitányi, "Kolmogorov's structure functions and model selection", *IEEE Trans. IT* 50 (2004), [arXiv cs/0204037](https://arxiv.org/abs/cs/0204037); Gács, Tromp & Vitányi, "Algorithmic statistics", *IEEE Trans. IT* 47 (2001), [arXiv math/0006233](https://arxiv.org/abs/math/0006233).
- **Sophistication (Koppel 1987) and coarse sophistication (Antunes & Fortnow 2009) (NOT READ, background)**
  - soph_c(x) is the minimal K(p) over total programs p such that x is a "typical" member, i.e. K(p) + |d| ≤ K(x) + c for some datum d with p(d) = x.
  - Sophistication depends heavily on c. Antunes & Fortnow relate a parameter-free version to Bennett's busy-beaver computational depth.
  - Source: Antunes & Fortnow, "Sophistication revisited", *Theory Comput. Syst.* 45 (2009). I did not verify a URL.
- **Effective complexity (Gell-Mann & Lloyd 1996, 2003) (NOT READ, background)**
  - The length of a minimal description of the "ensemble of regularities" of x, subject to the total information being near-minimal.
  - Ay, Müller & Szkoła (2010) showed that effective complexity is essentially equivalent to sophistication-type quantities and can be large only for strings with very large logical depth.
  - Source: Ay, Müller, Szkoła, "Effective complexity and its relation to logical depth", *IEEE Trans. IT* 56 (2010), [arXiv 0810.5663](https://arxiv.org/abs/0810.5663). The arXiv number was NOT verified in this session.
- **Bennett's logical depth (1988) (NOT READ, background)**
  - depth_s(x) is the minimal running time of a program for x whose length is within s bits of the shortest.
  - It captures "derivable but costly to derive": deep objects are those whose short descriptions take long to unfold.
  - Its slow-growth law says depth cannot be created quickly by deterministic computation and is unlikely to be created quickly by random processes.
  - Source: Bennett, "Logical depth and physical complexity", in R. Herken (ed.), *The Universal Turing Machine: A Half-Century Survey*, Oxford UP 1988. I did not verify an ISBN or URL.
- **Invariance theorem (NOT READ, background; standard)**
  - K_U(x) ≤ K_V(x) + c_{U,V} for universal machines U and V.
  - For a computable bijection f, |K(f(x)) − K(x)| ≤ K(f) + O(1).
  - Reference text: Li & Vitányi, *An Introduction to Kolmogorov Complexity and Its Applications*, 4th ed., Springer 2019, ISBN 978-3-030-11297-4, DOI 10.1007/978-3-030-11298-1. This is paywalled. The relevant parts are ch. 2 (invariance) and ch. 5 (algorithmic statistics, structure functions).

### Inferences
- **[Inference] The reader's "records contain whatever is derivable, whether or not anyone derives it" is the unbounded case.**
  - In that case, derived structure adds nothing to K: K(f(x)) ≤ K(x) + K(f). Information is invariant up to a constant under computable recodings.
  - Epiplexity shows that once the learner is time-bounded, this invariance fails *asymmetrically*. Bounded learners can find *more* structure after a computation (Theorem 12 and the f vs f⁻¹ asymmetry).
  - This sharpens the reader's thesis. "Any learner arrives at the same structure whatever its architecture" can hold only in the resource-unbounded limit, where it holds up to an additive constant. For bounded learners it is false in general.
- **[Inference] Logical depth separates "contained" from "readily extracted."**
  - Logical depth and depth-bounded logic (Q1) are the algorithmic and proof-theoretic versions of the same distinction.
  - A canonical skeleton that is "well defined but not computable" fits sophistication and structure-function quantities, which are well defined but uncomputable.
- **[Inference] The earlier byte-level compression experiment measured something close to H_T (time-bounded entropy), not S_T.**
  - The prequential area-under-loss estimator of S_T is a ready-made, if heuristic, way to quantify "structure extracted" rather than "surprise."
  - Two caveats: S_T still depends on the frequency distribution of the data, and it is model-class-dependent. So it is not the reader's frequency-free content.

### Gaps
- Sections 5–6 and the appendices of the epiplexity paper were not read: the data-ordering results, the "programs more complex than the generator" claim, and the experiments.
- None of the classical algorithmic-statistics sources were opened in this session.
- I did not find a source applying structure functions or sophistication to natural-language *meaning*. I did not search for one specifically.

---

## Q3. Information-theoretic laws of language bearing on facts (Dębowski)

### Takeaway
Dębowski proves inequalities that bound the number of independent "facts" inferable from a text of length n by its block mutual information (Hilberg's law), and bound that in turn by the PPM-detected vocabulary. Both statements use power-law growth exponents. This is the one existing theorem that links "facts described" to measurable statistics of text. But its "facts" are random bits that fix a persistent topic, not relational content.

### Cited Findings
- **Dębowski, "Is natural language a perigraphic process? The theorem about facts and words revisited", *Entropy* 20(2):85 (2018)** [BODY, main theorem sections] — [MDPI](https://www.mdpi.com/1099-4300/20/2/85); [arXiv 1706.04432](https://arxiv.org/abs/1706.04432); DOI 10.3390/e20020085.
  - *Strongly nonergodic (Definition 1).* A stationary process is strongly nonergodic if there are g: ℕ × X* → {0,1,2} and IID fair bits (Z_k) with lim_n P(g(k; X_i^{i+n−1}) = Z_k) = 1 for all i, k.
  - *Inferable facts.* U(X_1^n) = {l : g(k; X_1^n) = Z_k for all k ≤ l}. The algorithmic version U_a replaces (Z_k) with an algorithmically random sequence.
  - *Hilberg exponent.* hilb s(n) = limsup log⁺ s(2^n) / log 2^n.
  - *Theorem 9.* For a stationary strongly nonergodic process over a finite alphabet:
    hilb E card U(X_1^n) ≤ hilb E I(X_1^n; X_{n+1}^{2n}) ≤ hilb [E G_PPM(X_1^n) + card V_PPM(X_1^n)].
  - *Theorem 10.* The algorithmic analogue, which holds for any stationary finite-alphabet process.
  - Almost-sure versions are left open.
  - *Santa Fe process.* X_i = (K_i, Z_{K_i}), with K_i distributed as a Zipf law with exponent α > 1. All exponents equal 1/α.
  - For an ergodic modification of the Santa Fe process, hilb E I = 1/α but hilb E card U = 0. So the first inequality can be strict, and mutual information can grow by a power law without any inferable facts.
  - *Perigraphic (Definition 2).* hilb E card U_a > 0. *Theorem 5:* a perigraphic process has an uncomputable measure.
  - *Empirical.* Shakespeare's PPM vocabulary grows as a stepwise power law, while a shuffled text gives exponent 0. The author says this is "only a form of a weak inductive inference."
- **Dębowski, "On the vocabulary of grammar-based codes and the logical consistency of texts", *IEEE Trans. IT* 57 (2011) 4589–4599**, DOI 10.1109/TIT.2011.2145170 [ABSTRACT ONLY] — [arXiv 0810.3125](https://arxiv.org/abs/0810.3125).
  - If a text of length n describes n^β independent facts "in a repetitive way", it contains at least n^β/log n distinct words.
  - Postulates: words are the nonterminals of the shortest grammar-based code, and the source is finite-energy and strongly nonergodic.
  - The full text (paywalled IEEE version) was not read. The arXiv version is open.

### Inferences
- **[Inference] Dębowski's "facts" are frequency-defined.** A fact is a bit recoverable from the empirical distribution of an infinite text. The theorem is therefore about how much *stable, repeatedly described* content forces statistical dependence and vocabulary growth.
  - *Supports:* the reader's intuition that content lower-bounds measurable structure.
  - *Limits:* it says nothing about relational content of a single span, and the facts are independent bits, not derivable consequences.
- **[Inference] The strictness example is a cautionary result.** Mutual information can grow as a power law while zero facts are inferable. Statistical dependence is therefore not content, which matches the reader's judgement on the earlier byte-predictor experiment.

### Gaps
- I did not search for 2024–2026 developments by Dębowski. I recall a 2021 book, *Information Theory Meets Power Laws* (Wiley, ISBN 978-1-119-62527-8), which I did not verify or read. I also did not check whether the almost-sure versions have been resolved.

---

## Q4. Identifiability of meaning or structure from form

### Takeaway
- *Merrill et al. 2021:* even with a perfect equality-assertion oracle, a learner can emulate meaning only for "strongly transparent" languages. Once expressions can denote different things in different contexts (variable binding), emulation is uncomputable.
- *Merrill et al. 2022 and 2024:* entailment is recoverable from an ideal LM's sentence co-occurrence probabilities only under strong Gricean speaker assumptions. Empirically the test works but with its sign flipped.
- *Roeder et al.:* representations from the canonical softmax family (including GPT-style next-token prediction) are identifiable only up to an invertible linear map, given a diversity condition.
- *Marconato et al.:* certain linear properties hold in all or none of the distribution-equivalent next-token predictors.
- *Vafa et al. 2024:* exact next-token prediction is equivalent to recovering a DFA world. Near-perfect next-token accuracy does not imply near-recovery, as shown by Myhill–Nerode boundary metrics.

### Cited Findings
- **Merrill, Goldberg, Schwartz & Smith, "Provable limitations of acquiring meaning from ungrounded form: what will future language models understand?", TACL 2021** [BODY, sections 2–6 and parts of the appendices] — [arXiv 2104.10809](https://arxiv.org/abs/2104.10809).
  - *Setup.* A language L ⊆ Σ*. A contextual denotation ⟦e | κ⟧_L ∈ Y for a context κ = ⟨l, r⟩, with ∅ meaning invalid. Denotations depend only on linguistic context, not on world state (the authors' own footnote).
  - *Definition 1 (strong transparency).* For all e and κ, either ⟦e|κ⟧ = ⟦e|λ²⟧ ≠ ∅ or ⟦e|κ⟧ = ∅. Every valid expression has one context-independent denotation.
  - *Definition 2 (assertion oracle).* ℵ_L(e, e′ | κ) = 1 iff ⟦e|κ⟧ = ⟦e′|κ⟧.
  - *Definition 3 (ℵ-emulation).* There are an oracle TM μ and a TM δ such that for all L in the class, all κ, and all e, e′ ∈ supp_L(κ): δ(μ_L(e), μ_L(e′) | κ) ⇔ ⟦e|κ⟧ = ⟦e′|κ⟧. No errors are allowed.
  - *Theorem 1.* The class TRANSPARENT is ℵ-emulatable, with representation size linear in |e|.
  - *Theorem 2.* L_EQ = {L_m : m ∈ ℕ ∪ {∞}} (Python templates `def leq(): return n < M`) is not ℵ-emulatable. Any fixed finite set of queries cannot separate L_m′ from L_∞.
  - The authors say the result extends to a modal oracle in one interpretation and becomes ill-posed in another. It also extends to other relations, including entailment (Appendix B, Theorem 5).
  - *Explicit idealisations.* The authors grant full oracle access, an "upper bound" setup. Denotation is standing meaning. The result is about exact emulation, not approximation.
- **Merrill, Wu, Naka, Kim & Linzen, "Can you learn semantics through next-word prediction? The case of entailment", 2024** [ABSTRACT ONLY] — [arXiv 2402.13956](https://arxiv.org/abs/2402.13956).
  - The theory (Merrill et al. 2022) says an optimal LM's sentence co-occurrence probabilities encode entailment *if speakers always avoid redundancy*.
  - Empirically, a test of this kind decodes entailment "well above random chance, though not perfectly", but the test that works runs in the opposite direction to the theoretical one. The authors attribute this to explanatory redundancy in human text.
  - I believe it was published in Findings of ACL 2024; not verified.
  - The 2022 theory paper is Merrill, Warstadt & Linzen, "Entailment semantics can be extracted from an ideal language model", CoNLL 2022, [arXiv 2209.12407](https://arxiv.org/abs/2209.12407). NOT READ.
- **Roeder, Metz & Kingma, "On linear identifiability of learned representations"** [BODY, sections 2–3] — [arXiv 2007.00810](https://arxiv.org/abs/2007.00810).
  - The paper appeared at ICML 2021 (PMLR 139). This is from memory; the arXiv page lists no venue.
  - *Canonical form.* p_θ(y | x, S) = exp(f_θ(x)ᵀ g_θ(y)) / Σ_{y′∈S} exp(f_θ(x)ᵀ g_θ(y′)).
  - *Definition 1.* θ′ ~_L θ* iff f′ = A f* and g′ = B g* for invertible M×M matrices A and B.
  - *Diversity condition.* One can sample M pairs (y_A, y_B) whose difference vectors g(y_A) − g(y_B) form invertible matrices, under both parameterisations. For a K-class classifier this needs K ≥ M + 1.
  - *Theorem 1.* Under the diversity condition, p′ = p* ⇒ θ′ ~_L θ*.
  - The authors say the family covers CPC, BERT, GPT-2/3 and XLNet. Their GPT-2 experiments use SVCCA and find high correlation across model sizes.
- **Marconato, Lachapelle, Weichwald & Gresele, "All or none: identifiable linear properties of next-token predictors in language modeling", AISTATS 2025** [ABSTRACT ONLY] — RECENT — [arXiv 2410.23501](https://arxiv.org/abs/2410.23501).
  - They characterise distribution-equivalent next-token predictors and drop the diversity requirement.
  - "Under suitable conditions", linear properties (refined relational linearity, e.g. parallel easy→easiest and lucky→luckiest offsets) hold in all or none of the distribution-equivalent models.
- **Vafa, Chen, Rambachan, Kleinberg & Mullainathan, "Evaluating the world model implicit in a generative model", 2024** [BODY, sections 2–5] — RECENT — [arXiv 2406.03689](https://arxiv.org/abs/2406.03689).
  - This was NeurIPS 2024 as far as I recall; the arXiv page names no venue.
  - *Setting.* The world is a DFA.
  - *Myhill–Nerode boundary.* For states q₁ ≠ q₂, the minimal suffixes accepted from q₁ but not q₂ (all proper prefixes accepted by both).
  - *Metrics.*
    - Compression precision: for prefixes reaching the same state, the fraction of the model-implied boundary that is truly in the boundary.
    - Distinction precision and recall: for prefixes reaching different states.
  - *Proposition 2.3.* A model recovers the DFA iff it does exact next-token prediction (legal continuations).
  - *Connect-4 example.* A uniformly random policy proposes valid moves in >99% of states but encodes no state.
  - *Results.*
    - NYC taxi transformers have next-token validity of 1.00, but compression precision of only 0.10 / 0.05 / 0.50 for the shortest-path / noisy / random-walk training sets.
    - Othello trained on championship games: compression 0.00, distinction recall 0.27. Trained on synthetic games: 0.98 / 0.99 / 1.00.
  - *Limitations.* The results are DFA-only and threshold-dependent. Compression precision is an upper bound.
- **Bender & Koller, "Climbing towards NLU: on meaning, form, and understanding in the age of data", ACL 2020** [NOT READ] — [ACL Anthology 2020.acl-main.463](https://aclanthology.org/2020.acl-main.463/).
  - This is a non-formal argument (the "octopus test"). Meaning is the relation between form and communicative intent, so it cannot be learned from form alone.
  - Merrill et al. 2021 cast part of this formally: even an omniscient oracle about intents does not allow emulation in the non-transparent case.
- **Gold 1967, identification in the limit** [NOT READ, background] — "Language identification in the limit", *Information and Control* 10:447–474, DOI [10.1016/S0019-9958(67)91165-5](https://doi.org/10.1016/S0019-9958(67)91165-5).
  - No class containing all finite languages and at least one infinite language is identifiable in the limit from positive text.
  - Angluin's (1980) tell-tale characterisation gives the exact criterion for identifiability of indexed families from positive data.
  - Stochastic positive presentations change the picture: Horning 1969 and Angluin 1988 show probabilistic identification of broader classes. Not verified here.
- **Co-occurrence statistics up to transformations** [NOT READ, background]
  - Levy & Goldberg (NeurIPS 2014): skip-gram with negative sampling implicitly factorises a shifted PMI matrix. A factorisation W Cᵀ is determined only up to an invertible M (W M, C M⁻ᵀ).
  - This is the same linear indeterminacy as Roeder et al. I did not verify a URL in this session.

### Inferences
- **[Inference] On the reader's claim that "any learner extracting structure from the same records arrives at the same structure."**
  - The strongest formal support is Roeder et al. and Marconato et al. If two models induce the *same predictive distribution* and are in the canonical family, their representations agree up to an invertible linear map, and certain linear relational properties are shared.
  - Note the hypotheses: equality of the *learned distribution*, a specific parametric form, and diversity. Architecture-invariance is proved only modulo GL(M), and only for distribution-equivalent models, not for finite-sample learners with different inductive biases.
  - These results are also *frequency-based*. They identify representations of the distribution, which the reader regards as surprise, not content.
- **[Inference] Merrill 2021 directly limits "structure is derivable from records."**
  - If the records are assertions (equalities in context), context-dependent reference makes the semantics non-emulatable by any computable learner.
  - This does not contradict the claim that the structure is *contained* in the records, since it is information-theoretically determined by the full oracle. It does show that the containment is not effectively extractable.
  - This matches "well defined but not computable".
- **[Inference] Vafa et al.'s Myhill–Nerode criterion is a natural precise candidate for "same structure up to equivalence."**
  - Two learners have the same world model iff they induce the same right-congruence on prefixes.
  - It is behavioural and canonical (the minimal DFA is unique up to isomorphism). That is an existing example of a canonical, encoding-invariant skeleton, for regular languages.

### Gaps
- I did not read the Merrill 2022 and 2024 bodies, the Marconato body, Bender & Koller, Gold, or Levy & Goldberg in this session.
- I did not survey other 2023–2026 identifiability results for LMs, e.g. causal-representation-learning results on LMs or follow-ups to Vafa et al.
- I did not survey formal responses to Bender & Koller beyond Merrill 2021, e.g. Piantadosi & Hill 2022 "Meaning without reference" or Sahlgren & Carlsson 2021.

---

## Q5. Invariance of learned structure to encoding, and the role of inductive bias

### Takeaway
- Unbounded algorithmic information (K, Solomonoff's universal prior) is invariant under computable recodings up to an additive constant that depends on the recoding.
- No-free-lunch theorems say no learner is better than another averaged over all targets, so invariance of the learned structure must come from shared inductive bias or from unbounded resources.
- Under time bounds, epiplexity proves that invariance fails: recoding by a function whose inverse is hard changes the extractable structure, and the abstract claims ordering of the data matters too.

### Cited Findings
- Epiplexity's bijection bound and its asymmetry, Theorem 12, and the claim that data ordering matters — see Q2. [PARTIAL BODY] [arXiv 2601.03220](https://arxiv.org/html/2601.03220).
- **Solomonoff induction and the invariance theorem** [NOT READ, background]
  - M_U(x) ≥ 2^{−c} M_V(x), so universal priors agree up to a multiplicative constant.
  - The total expected squared prediction error is bounded by (ln 2 / 2) K(μ) for any computable measure μ (Solomonoff 1978).
  - Sources: Li & Vitányi ch. 4–5 (ISBN 978-3-030-11297-4); Hutter, *Universal Artificial Intelligence* (Springer 2005, ISBN 978-3-540-22139-5).
- **No-free-lunch** [NOT READ, background]
  - Wolpert, "The lack of a priori distinctions between learning algorithms", *Neural Computation* 8 (1996) 1341–1390, DOI 10.1162/neco.1996.8.7.1341.
  - Averaged uniformly over all target functions, the off-training-set error of any two algorithms is equal.
- **Kolmogorov invariance under bijections** [background]: K(f(x)) ≤ K(x) + K(f) + O(1).

### Inferences
- **[Inference]** The reader's architecture- and encoding-invariance thesis is a theorem only in the resource-unbounded algorithmic setting, and only up to an encoding-dependent constant. For the asymptotic per-symbol rate that constant vanishes. For a single finite span it does not.
- **[Inference]** For bounded learners, the thesis is false as a general claim, by the epiplexity paper's PRG and bijection results. A defensible version would restrict to recodings that are efficiently computable in both directions, e.g. symbol bijections and finite-state resegmentation, and to learners with sufficient resources.
- **[Inference]** I found no theorem stating invariance of *learned representations* under resegmentation or reordering of a natural-language corpus.

### Gaps
- I did not find or read empirical or theoretical work specifically on tokenisation or segmentation invariance of LM representations. Many 2023–2025 tokenisation papers exist but were not checked.

---

## Q6. Paraphrase-invariant canonical forms and measures of "amount of content"; complexity of semantic equivalence

### Takeaway
- Meaning-representation frameworks aim at paraphrase invariance only approximately: AMR, UMR, DRT/DRS, inquisitive semantics, expressives.
- The only standard size or overlap measure on them is graph-matching similarity (Smatch), which is NP-hard to compute exactly and is not a content measure.
- Semantic equivalence for any first-order-expressive representation is undecidable, by the undecidability of first-order validity. This supports "well defined but not computable".

### Cited Findings (all NOT READ in this session; background, verify)
- **AMR** (Banarescu et al. 2013) — [ACL Anthology W13-2322](https://aclanthology.org/W13-2322/).
  - Rooted, directed, labelled graphs that abstract away from syntax. The guidelines admit many non-identical AMRs for paraphrases.
  - AMR has no quantifier scope, tense or aspect. It represents questions with `amr-unknown` and imperatives with `:mode imperative`, and has a `:polarity` role.
- **Smatch** (Cai & Knight 2013) — [ACL Anthology P13-2131](https://aclanthology.org/P13-2131/).
  - Triple-overlap F-score under the best variable alignment. Finding the optimal alignment is NP-complete, so a hill-climbing heuristic is used.
- **UMR** (Van Gysel et al. 2021, *Künstliche Intelligenz*) adds tense, aspect, modality, scope and document-level coreference to AMR. URL not verified.
- **AMR to FOL:** Bos 2016, "Expressive power of Abstract Meaning Representations", *Computational Linguistics* 42(3), [ACL Anthology J16-3006](https://aclanthology.org/J16-3006/). It translates AMR with polarity into FOL.
- **DRT:** Kamp & Reyle 1993, *From Discourse to Logic* (Kluwer, ISBN 978-0-7923-1028-0). DRSs translate into FOL. The Parallel Meaning Bank provides DRS annotation.
- **Inquisitive semantics:** Ciardelli, Groenendijk & Roelofsen, *Inquisitive Semantics*, OUP 2018 (open access), [OUP link](https://academic.oup.com/book/11463).
  - Propositions are downward-closed sets of information states, so statements and questions share one content type.
  - The *informative content* of a proposition is the union of its states. The *inquisitive content* is its non-trivial alternatives.
  - This gives a principled "content" for questions. I did not verify the URL.
- **Expressive dimension:** Potts, *The Logic of Conventional Implicatures* (OUP 2005) and "The expressive dimension" (*Theoretical Linguistics* 2007). Expressive content is a separate dimension that is not truth-conditional.
- **Undecidability:** validity, and hence logical equivalence, of first-order sentences is undecidable (Church 1936; Turing 1936). Equivalence of AMR or DRS readings via FOL inherits this.

### Inferences
- **[Inference]** There is no existing paraphrase-invariant canonical form with a proven normal-form property for natural language.
  - The closest exact canonical forms are in restricted logics: the minimal DFA (Myhill–Nerode), and reduced ordered BDDs for propositional functions under a fixed variable order.
  - The reader's "semantic load" = size of a canonical skeleton is therefore analogous to a minimal-representation size. Examples: number of Myhill–Nerode classes, ROBDD size, or Kolmogorov complexity of the equivalence class, i.e. the minimal K over all paraphrases. That last one is well defined and uncomputable, exactly as the reader expects.
- **[Inference]** Inquisitive semantics is the best-developed formal account in which statements and questions get a common notion of content that is defined without frequencies. Speech-act force and expressives need extra dimensions.

### Gaps
- All Q6 items are unverified background. I could not fit reading these sources into the session's budget.

---

## Q7. Existing counterpart to "semantic load" and to "text contains the structure it makes derivable"

### Takeaway
No existing theory has a quantity that is simultaneously (i) relational content, (ii) frequency-free, (iii) paraphrase-invariant, and (iv) a size of a canonical skeleton. The closest pieces are listed in the Inferences below.

### Cited Findings
- Carnap–Bar-Hillel Cont(s) and cont/inf; the scandal of deduction — [SEP](https://plato.stanford.edu/entries/information-semantic/).
- Hintikka depth vs surface; D'Agostino–Floridi depth-bounded hierarchy — [SEP](https://plato.stanford.edu/entries/logic-information/).
- Epiplexity S_T — [arXiv 2601.03220](https://arxiv.org/html/2601.03220).
- Dębowski's facts/words inequalities — [Entropy 2018](https://www.mdpi.com/1099-4300/20/2/85).
- Merrill 2021's emulation theorems — [arXiv 2104.10809](https://arxiv.org/abs/2104.10809).
- Myhill–Nerode metrics — [arXiv 2406.03689](https://arxiv.org/abs/2406.03689).

### Inferences
- **[Inference] Closest existing counterparts:**
  - (a) *Content as excluded possibilities, closed under consequence:* Carnap–Bar-Hillel Cont(s) and Hintikka's depth information. This is the formal statement that text contains everything it entails. Its known costs are the scandal of deduction and the contradiction paradox.
  - (b) *Size of minimal structure:* the algorithmic sufficient statistic or the model part of the structure function, sophistication, and effective complexity. All are well defined and uncomputable, like the reader's semantic load. But they are defined on strings, not on paraphrase classes, and they depend on a choice of universal machine and a significance constant.
  - (c) *Learner-relative extracted structure:* epiplexity, which is frequency- and compute-dependent.
  - (d) *Canonical skeleton up to behavioural equivalence:* Myhill–Nerode for regular worlds.
- **[Inference] Formal statement of "text contains derivable structure":** Carnap's Cont closure, or equivalently K(f(x)) ≤ K(x) + K(f) for computable derivations f. Both make derivation free, so both inherit the scandal of deduction.
  - The reader's programme separates "contained" (unbounded) from "extracted" (learner-bounded). It should adopt this two-level structure explicitly: depth- or compute-indexed content, à la Hintikka, D'Agostino–Floridi, or epiplexity.
- **[Inference] Main contradicting risks:**
  - (i) Merrill 2021 Theorem 2: contained but not computably extractable meaning, under context-dependent reference.
  - (ii) Epiplexity's non-invariance for bounded learners.
  - (iii) Identifiability results hold only up to GL(M) and only for distribution-equivalent learners.

### Gaps
- I did not search for any paper explicitly defining a paraphrase-invariant information measure for NL, e.g. "semantic entropy" over meaning clusters (Kuhn, Gal & Farquhar 2023 cluster LM outputs by bidirectional entailment). Their measure is frequency-based and was not checked here.
