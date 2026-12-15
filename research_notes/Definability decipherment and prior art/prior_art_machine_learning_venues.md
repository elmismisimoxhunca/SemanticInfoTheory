# Prior-art check in machine-learning and NLP venues (2019-2026) for three experimental designs (third pass, 2026-12-15)

Scope and conventions
- This note extends `research_notes/Latent composition and encoding invariance/novelty_prior_art_check.md` (items 1, 3 and 4 there map onto designs 1, 3 and 2 here). It does not repeat that note's findings except where it corrects or deepens them.
- Nothing here says a design is novel. "Not found" means not found by the searches listed, which are noisy (see Sources reached and not reached).
- Reading labels: BODY READ = main text read through (appendices not). PARTIAL BODY = PDF converted to text, and abstract, introduction, the method/data-generation passages and results passages located by keyword were read. ABSTRACT ONLY = abstract or abstract plus one passage. SNIPPET ONLY = search-engine summary only, which an intermediary model wrote, so it is UNVERIFIED.
- Ratings use three levels: same design, partial overlap, thematically related only.

Sources reached and not reached
- OpenReview. The public search endpoint `https://api2.openreview.net/notes/search?term=...` was reachable and was used for 32 queries (listed under each design). The `notes?forum=` endpoint returned "403 ChallengeRequiredError", so I could read OpenReview abstracts only through the search endpoint and could not open OpenReview PDFs. The term search is keyword-based. It matched across all of DBLP-imported records, so most hits were irrelevant.
- arXiv. The export API and PDFs were reachable. Some API calls were rate-limited (HTTP 429). PDFs were converted with pdftotext and read as described per item.
- Semantic Scholar API returned HTTP 429 (rate limited) on the first call, so no citation trails were followed through it. Citation trails were followed by hand through the reference lists of the papers read (Kassner et al.; Huang et al.; McCoy et al.).
- I ran no direct ACL Anthology or proceedings-site searches. ACL, EMNLP, NeurIPS, ICLR and ICML items were reached through OpenReview records, arXiv and the general web search tool (6 queries, listed below).
- No paywalled items were needed. Every item below is open access on arXiv, OpenReview or the ACL Anthology.

## Design 1. Paired dissociation between derivable and logically independent unstated items in one from-scratch model, with an equivalence test for chance

### Takeaway
The closest work found is Kassner, Krojer and Schütze (2020). They pretrain BERT from scratch on synthetic triples, hold out rule-derivable facts (stored premises only, nothing in context), and also include "random" relations that obey no rule. On the random relations, the model predicts the rule-derived answer in close to 100% of cases. It does not stay at chance. So the closest prior result points the opposite way from the predicted dissociation. That paper has no logically-independent-by-construction items, no item-level pairing and no equivalence test. Huang et al. (NeurIPS 2025) frame "generalization versus hallucination" as the same associative mechanism. Their "hallucination" items are still supported by the training text, so they are not logically independent items. The provable/disprovable/unknown benchmarks (ProofWriter, FLD, FOLIO) all put the facts and rules in context. I found no paper that ports the three-way label to knowledge stored by training. Rating: partial overlap (Kassner et al.); thematically related (the rest).

### Cited Findings
- **Kassner, Krojer, Schütze, "Are Pretrained Language Models Symbolic Reasoners Over Knowledge?" (CoNLL 2020; arXiv 2006.10413). BODY READ.**
  - Setup: BERT is pretrained from scratch with masked-LM on synthetic subject-relation-object triples. There are 5,000 entities, 500 relations and 1,000 attributes, all artificial strings such as e14 and r3. There is one corpus per rule: equivalence, symmetry, inversion, negation, implication, composition. Training holds all premises plus 90% of the conclusions; the other 10% of conclusions are tested by cloze query, with precision at m. The paper stresses that, unlike RuleTaker, the premises are not given at inference time.
  - Test precision on held-out derivable facts: EQUI 98.28, SYM 98.40, INV 87.21, IMP 80.53, NEG 20.54, COMP 0.01.
  - Unruled relations: "of the total of 500 relations, 250 are symmetric and 250 are used to generate random facts". For a random-relation fact (e, r, f), prompting "(f, r, [MASK])" yields e "in close to 100% of cases. So BERT has simply learned that any relation is symmetric".
  - ANTI variant: adds anti-symmetric relations. BERT "only recognizes 14.85% of ANTI facts as non-symmetric", that is, it still generalizes symmetry to 85.15% of them.
  - Differs from design 1:
    - The unruled queries are not built as logically independent of the records. Random relations may simply lack the reverse fact.
    - There is no per-item pairing of derivable and independent items in a scored dissociation.
    - The outcome on unruled items is overgeneration, not chance.
    - There is no equivalence test.
    - It is one architecture (BERT; layer count tuned).
  — [arXiv](https://arxiv.org/abs/2006.10413); code at github.com/BennoKrojer/reasoning-over-facts (as given in the paper).
- **Huang, Zhu, Guo, Jiao, Sojoudi, Jordan, Russell, Mei, "Generalization or Hallucination? Understanding Out-of-Context Reasoning in Transformers" (NeurIPS 2025; arXiv 2506.10887; OpenReview ZkGHzGIaMB). PARTIAL BODY (abstract, introduction, Section 2 with Table 1, Section 3.1 setup; the theory sections were not read).**
  - Setup: five pretrained LLMs (Gemma-2-9B, OLMo-7B, Qwen-2-7B, Mistral-7B-v0.3, Llama-3-8B) are fine-tuned on fictitious-name facts (s, r1, b_i) for all subjects and implications (s, r2, c_i) for 20% of subjects. The test asks for the implications of the other 80%, scored by mean rank (0 = top).
  - "Generalization" uses a real association (City-Language: mean rank 0.00-0.13). "Hallucination" uses fictitious associations: City-Language counterfactual, Country-Code, Profession-Color, Sport-Music, with mean ranks roughly 0.15 to 4.55 (standard errors over 3 seeds).
  - Second part: a one-layer, single-head, attention-only transformer trained on the symbolic version. It solves the task with factorized output and value matrices and fails with a combined matrix. The authors explain this by gradient descent's nuclear-norm implicit bias.
  - Differs from design 1:
    - Its "hallucinated" implication is supported by the training text (the fact-implication association holds for every training subject). It is "wrong" only against the real world, so the paper's dissociation is causal versus spurious, not derivable versus independent.
    - The LLM experiments are fine-tuning, not training from scratch.
    - There are no items whose answer is unconstrained by the records, and no equivalence test.
  — [arXiv](https://arxiv.org/abs/2506.10887), [OpenReview](https://openreview.net/forum?id=ZkGHzGIaMB).
- **Morishita, Morio, Yamaguchi, Sogawa, "Learning Deductive Reasoning from Synthetic Corpus based on Formal Logic" (FLD; ICML 2023; arXiv 2308.07336; OpenReview a6PvWIHFsF). PARTIAL BODY. Corrects the earlier note, which had not opened FLD.**
  - Each example gives a fact set, a hypothesis, a proof and a label proved, disproved or unknown. For "unknown" the generator randomly drops "some of the leaf nodes so that the hypothesis cannot be proved or disproved by the proof sequence". Distractor facts are added.
  - The facts are in the input. Provers are pretrained T5 (base or large), fine-tuned.
  - In Table 4, a fine-tuned T5 reaches answer accuracy 91.6 (FLD) and 72.2 (FLD*); random guessing is 33.3. GPT-3.5-Turbo at 10-shot reaches 35.8 and 37.6.
  - The authors note that GPT-4 "seldom answered 'unknown'".
  - Differs from design 1: rules and facts are given in context, the models are pretrained, and nothing is stored by training.
  — [arXiv](https://arxiv.org/abs/2308.07336).
- **Morishita et al., "Enhancing Reasoning Capabilities of LLMs via Principled Synthetic Logic Corpus" (FLD×2 successor; NeurIPS 2024; arXiv 2411.12498).** I downloaded it but read no more than the title page. Treat as ABSTRACT ONLY. The general search summary says a logic-corpus study excluded loss on "unknown facts" so that the model would not learn to generate them; I did not verify that this is this paper (UNVERIFIED) — [arXiv](https://arxiv.org/abs/2411.12498).
- **Han et al., "FOLIO: Natural Language Reasoning with First-Order Logic" (EMNLP 2024; arXiv 2209.00840). PARTIAL BODY (abstract, example, baseline section and table). Corrects the earlier note, which had not opened FOLIO.**
  - 1,430 expert-written conclusions with FOL annotations. Labels are True, False or Unknown, and the premises are given in context.
  - Baselines: random 33.3%; fine-tuned BERT-base 56.8, RoBERTa-large 62.1; GPT-4 61.3 to 64.2 (two rows); GPT-4 with tree-of-thought 70.0.
  - Differs from design 1: in-context premises, pretrained models, and no from-scratch storage.
  — [arXiv](https://arxiv.org/abs/2209.00840).
- **ProofWriter and RuleTaker:** read selectively in the earlier pass (see the first note). Nothing new here, except that ProofWriter's open-world "Unknown" is the same logical category as design 1's independent items, applied to context, not weights.
- **Yuan et al., "Can Pretrained Language Models (Yet) Reason Deductively?" (EACL 2023; arXiv 2210.06442). ABSTRACT ONLY.** Controlled experiments on learnable deductive reasoning in pretrained LMs. Deduction fine-tuning improves reasoning over unseen knowledge facts but causes catastrophic forgetting of earlier knowledge. Per the search summary (UNVERIFIED), the paper states that current deduction models cannot model negation. This is the nearest item found that tries deduction over stored knowledge, but it is fine-tuned and has no three-way label — [arXiv](https://arxiv.org/abs/2210.06442).
- **Wang et al., "Grokked Transformers are Implicit Reasoners" (NeurIPS 2024; arXiv 2405.15071). ABSTRACT ONLY in this pass.** From-scratch transformers on synthetic stored facts. Composition and comparison are learned only through grokking. Out of distribution, composition fails to generalize systematically while comparison succeeds. This is derivable-item evidence only; no independent items — [arXiv](https://arxiv.org/abs/2405.15071).
- **Kalai, Nachum, Vempala, Zhang, "Why Language Models Hallucinate" (arXiv 2509.04664). ABSTRACT plus Section 3.3.1.** Gives an "Arbitrary Facts" model in which "there is no succinct pattern that explains the target function". It bounds hallucination below by the "singleton rate" (prompts seen exactly once). This is the theoretical counterpart of facts that the training data leave undetermined. It is theory over pretrained pipelines and does not pair derivable with independent items — [arXiv](https://arxiv.org/abs/2509.04664).
- **"Learning Rules, Memorizing Facts: An Information-Theoretic View of Hallucination" (ICLR 2027 withdrawn submission; OpenReview wUDL7dIIQ5). ABSTRACT ONLY; authors not visible.**
  - Proposes a conditional-mutual-information framework. In a "rules-and-facts setting" it decomposes model-data information into rule learning, atomic-fact memory and excess memorization.
  - It claims a nonvanishing false-positive rate for random facts, and mentions "controlled relational experiments".
  - Conceptually adjacent: rule-derivable versus atomic facts. Whether it trains from scratch, or has logically independent probes, could not be checked because the PDF is behind the OpenReview challenge.
  — [OpenReview](https://openreview.net/forum?id=wUDL7dIIQ5).
- **Abstention on facts not in training.**
  - Langlais et al., "It's All Training" (arXiv 2609.37891). PARTIAL BODY (abstention passages). Models trained from scratch on a synthetic Wikipedia-derived corpus. Outside its seed articles, one model (BAGUETTOTRON-MoE) abstains on 67% of 600 held-out real entities, against 20% in-seed and 7% for a web-trained MoE (Table 6). Thematically related: the held-out entities are real and unseen, not logically independent of a record body, and there is no derivable counterpart.
  — [arXiv](https://arxiv.org/abs/2609.37891).
  - Zheng, Shao, Ritter, Xu, "Parallel Universes for Temporal Evaluation and Knowledge Updating in LLMs" (PARALLEL EVENTS / SYNAPSE; arXiv 2609.00184). ABSTRACT plus keyword passages. Instruction-tunes pretrained models on fictional future events, with 40% of training pairs enforcing abstention on unknown entities or events, and evaluates a PARALLEL ABSTAIN set. Fine-tuned, and "unknown" means absent, not logically independent.
  — [arXiv](https://arxiv.org/abs/2609.00184).
  - Gekhman et al., "Does Fine-Tuning LLMs on New Knowledge Encourage Hallucinations?" (EMNLP 2024; arXiv 2405.05904). PDF downloaded; not read beyond the title. ABSTRACT ONLY by my standard — [arXiv](https://arxiv.org/abs/2405.05904).
  - PREREQ-TUNE (ICLR 2025, fictitious synthetic data, "I don't know" targets). SNIPPET ONLY — [ICLR proceedings PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/98ecdc722006c2959babbdbdeb22eb75-Paper-Conference.pdf).
- **Equivalence testing.**
  - "Equivalence testing and run-count design for stochastic machine-learning experiments" (arXiv 2610.23700). ABSTRACT ONLY. TOST for per-run metrics, with a two-level seed-by-item variance model, checked on MultiBERTs and a CIFAR-10 seed zoo. It is used to certify equivalence of two training methods, not chance-level recovery — [arXiv](https://arxiv.org/abs/2610.23700).
  - "Untrained Models Pass the Chance Test" (InterpScience 2026; OpenReview obqyrKfUXH). ABSTRACT ONLY. Shows that one-sided tests against chance declare a concept present in 60-100% of untrained model copies. It argues 50% is the wrong baseline for probes and proposes comparison with K untrained copies. This is relevant to how a "chance" baseline for independent items should be set — [OpenReview](https://openreview.net/forum?id=obqyrKfUXH).
  - I found no paper that uses TOST to establish that a model trained on synthetic records is at chance on underdetermined items.

### Inferences
- How close the logic benchmarks come, once context versus weights is taken into account: ProofWriter, FLD and FOLIO share design 1's logical category (Unknown = neither provable nor disprovable), but every one of them supplies the premises in the input to a pretrained or fine-tuned model. None tests what a model trained on the records does on such items with the records absent at test time.
- Kassner et al. come closest on the training side: from scratch, premises only in weights, held-out derivable facts. Their unruled relations show the opposite of chance-level behaviour. That makes their setup the most informative published precedent for what design 1's independent side might look like in practice, and a reason to expect a risk of rule overgeneration rather than chance.
- Has anyone ported provable/disprovable/unknown to knowledge stored by training? In the sources searched, no. The nearest attempts are Yuan et al. 2023 (deduction over stored knowledge by fine-tuning; abstract only) and the abstention-on-unseen-entities line (fine-tuned or from-scratch, but "unknown" means unseen, not undetermined).

### Gaps
- OpenReview queries (design 1): "unknown facts trained from scratch synthetic knowledge"; "provable unprovable knowledge stored in weights"; "abstention synthetic facts pretraining from scratch"; "equivalence test chance performance language model"; "out-of-context reasoning hallucination synthetic facts"; "closed-world assumption unknown label transformer"; "knowledge stored in parameters undetermined queries hallucination fine-tuning new knowledge"; "unknown answers synthetic knowledge graph language model trained"; "logically underdetermined question language model unanswerable"; "two-hop curse latent reasoning from scratch"; "arbitrary facts hallucination singleton rate"; "learning symmetry relations from facts trained from scratch".
- Web queries (design 1): "language model trained from scratch synthetic facts unanswerable questions abstain 'unknown' knowledge not in training data"; "deductive reasoning over parametric knowledge facts memorized in weights not in context 'unknown' provable disprovable language model"; "equivalence testing TOST 'chance' performance neural network probe or language model evaluation null result".
- Not read in body: FLD×2 (2411.12498), Gekhman et al., Wang et al. (beyond abstract), "Learning Rules, Memorizing Facts" (PDF blocked), Two-Hop Curse (OpenReview HVblmL5Rws, title only), "When Does Fine-Tuning Extract Stored Knowledge?" (NeurIPS 2026, OpenReview aFLMTsDeTk, title only), "Teaching LLMs New Knowledge Without Hallucinations" (ICLR 2027 submission, OpenReview rw4heZqYlP, title only). Kassner et al.'s appendix was not read.

## Design 2. Opposing rules (XOR and its complement) in corpora with matched token histograms, plus a no-rule control, learned in weights from scratch

### Takeaway
No study was found that trains the same learner from scratch on three corpora with identical token histograms and queries (rule, complement rule, no rule) and tests for recovery of each corpus's own rule on fresh entities.

Nearest pieces:
- Kassner et al. (2020) put rule (symmetric), anti-rule (anti-symmetric) and random relations into one from-scratch corpus, not three matched corpora. The no-rule relations were not learned as no-rule.
- Treutlein et al. (NeurIPS 2024) show that pretrained LLMs fine-tuned only on records (x, f(x)), including a parity task, recover the latent rule in weights.
- Huang et al. (2025) contrast real and counterfactual (re-paired) associations under fine-tuning.
- Sinha et al. (EMNLP 2021) use a corpus that keeps the unigram distribution but destroys co-occurrence, as a pretraining-from-scratch control.

Rating: partial overlap (Kassner et al.; Treutlein et al.). Thematically related (Sinha et al.; Huang et al.; the earlier note's Kallini et al. and Deng et al.).

### Cited Findings
- **Kassner et al. 2020 (arXiv 2006.10413). BODY READ; details under design 1.**
  - Their ANTI corpus mixes symmetric relations, anti-symmetric relations ("(e, r, f), (f, r, g) with e ≠ g", never a symmetric example) and random relations. BERT is pretrained from scratch.
  - Result: ANTI facts are memorized in training (train precision 100.00) but only 14.85% are recognized as non-symmetric at test.
  - This is the closest found to "rule versus complement versus no rule" learned in weights.
  - Differs from design 2: one mixed corpus rather than three; relation identity separates the conditions; token histograms are not matched; there is no fresh-entity rule test across bodies; the rule is symmetry, not XOR over kind properties.
  — [arXiv](https://arxiv.org/abs/2006.10413).
- **Treutlein, Choi, Betley, Marks, Anil, Grosse, Evans, "Connecting the Dots: LLMs can Infer and Verbalize Latent Structure from Disparate Training Data" (NeurIPS 2024; arXiv 2406.14546; OpenReview 7FokMz6U8n). PARTIAL BODY (abstract, introduction, baselines, Coins/Parity passage, GPT-3.5 versus GPT-4).**
  - "Inductive out-of-context reasoning": GPT-3.5 and GPT-4 (Llama 3 for Parity) are fine-tuned on documents that only exemplify a latent: distances to an unknown city, coin flips, pairs (x, f(x)), or parity observations. The models are then asked downstream questions with no in-context examples.
  - Parity Learning: models "infer Boolean variable assignments from observations of the sum modulo 2 of tuples of variables". Fine-tuned GPT-3.5 assigned on average 80% probability to correct variable values.
  - Fine-tuning beat in-context learning on the same documents.
  - Baselines are untrained or differently trained models. For function-definition questions the baseline evaluates to chance (1/19).
  - Differs from design 2: pretrained models; the latent rule is learned per variable, not as a property-of-kind XOR applied to fresh entities; no complement-rule corpus; no matched-histogram no-rule control.
  — [arXiv](https://arxiv.org/abs/2406.14546), [OpenReview](https://openreview.net/forum?id=7FokMz6U8n).
- **Huang et al. 2025 (arXiv 2506.10887). PARTIAL BODY.**
  - Includes "City-Language (CF)", built by "re-pairing each city with an incorrect language from the original set", and fictitious associations. It thus contrasts a real rule with a counterfactual one under fine-tuning (mean rank 0.00-0.13 real versus 0.19-4.55 CF).
  - Differs from design 2: fine-tuned pretrained LLMs, so the real rule is also in pretraining; no matched histograms; no no-rule control.
  — [arXiv](https://arxiv.org/abs/2506.10887).
- **Sinha, Jia, Hupkes, Pineau, Williams, Kiela, "Masked Language Modeling and the Distributional Hypothesis: Order Word Matters Pre-training for Little" (EMNLP 2021; arXiv 2104.06644). PARTIAL BODY (abstract; construction of the unigram baseline).**
  - RoBERTa-base is pretrained from scratch on sentences with shuffled word order (which keeps each sentence's tokens). There is also a baseline M_UG built by sampling words from the corpus's unigram distribution, "such that it has exactly the same" unigram statistics but no co-occurrence information.
  - M_UG is about 18 points worse than the natural-order model overall but still reaches up to 71.9 on MNLI after fine-tuning.
  - A precedent for histogram-preserving pretraining controls. It does not test a hidden rule, a complement rule or fresh-entity rule recovery.
  — [arXiv](https://arxiv.org/abs/2104.06644).
- **"Recoverable but Unreadable: Exact Accessibility Laws in Noisy Latent Parity Codes and Beyond" (ICLR 2027 submission; OpenReview nwB4racPv4). ABSTRACT ONLY.** Theory of when an XOR-synthesized latent becomes readable by restricted probes. Every sub-threshold local view of a balanced target is independent of it (chance Bayes accuracy). Relevant to why an XOR rule can be fully carried by records yet invisible to low-order statistics. It is not a corpus-training experiment — [OpenReview](https://openreview.net/forum?id=nwB4racPv4).
- **Generalization versus memorization in in-weights rule learning.** The OpenReview search surfaced "Representation Without Capability, Then Capability Without Abstraction: Parity in GPT-2" (ICLR 2027 submission, wteTfM1uZR) and "When rule learning breaks: Diffusion Fails to Learn Parity of Many Bits" (OpenReview LjqX8OhPPi). TITLE ONLY; not read.
- **From the earlier note, unchanged:** Deng et al. arXiv 2602.17653 (18 from-scratch corpora with mirrored typological rule variants, matched data scale), Xu et al. TACL 2026 (typologically implausible counterfactual languages), Kallini et al. arXiv 2401.06416 (impossible languages with near-English controls).

### Inferences
- The elements of design 2 exist separately:
  - From-scratch rule-versus-anti-rule-versus-random in one corpus (Kassner et al.).
  - In-weights recovery of a latent parity from records only, in pretrained models (Treutlein et al.).
  - Unigram-preserving pretraining controls (Sinha et al.).
  - Mirrored-rule corpora at matched scale (Deng et al.).
- I found no work joining them into three histogram-matched bodies with identical queries.
- Kassner et al.'s finding, that a from-scratch BERT generalizes symmetry to non-symmetric relations, is directly relevant to whether a "no rule" body yields chance or a default rule.

### Gaps
- OpenReview queries (design 2): "counterfactual rules synthetic corpus trained from scratch"; "XOR parity rule learned from text"; "implicit meta-learning facts in weights"; "shuffled corpus control token statistics preserved"; "rule induction counterfactual world language model training"; "connecting the dots latent structure disparate training data"; "parity hidden rule in-weights learning text records"; "rule versus anti-rule synthetic corpus transformer"; "latent rule exemplified not stated pretraining from scratch".
- Web query: "counterfactual rule reversed rule control corpus trained from scratch transformer learns latent rule from examples unigram-matched shuffled control". It surfaced 2609.37832 (already in the earlier note) and a preference-data paper with a "token multiset fixed" control. The latter was SNIPPET ONLY and its identity was not established, so it is not cited.
- Not read: Krasheninnikov et al. "implicit meta-learning" (arXiv 2310.15047, from memory of the literature, not opened). I am not citing its content. The parity OpenReview submissions above were seen by title only.

## Design 3. Agreement on derived content across learners and encodings as a diagnostic of where derivation rules reside

### Takeaway
There is a well-developed literature on item-level agreement between independently trained models (error consistency, predictive multiplicity, churn, seed variance on out-of-distribution sets). Several papers compare architectures from scratch on the same synthetic data, but they report aggregate accuracy, not item-level agreement on derived items. I found no study that holds a record body fixed, varies architecture and encoding (renaming, reordering, resegmentation), and reads item-level agreement on derived content as evidence about whether the data or the learner supplies the rules.

There is no single accepted seed-pair baseline for held-out reasoning items in from-scratch models. The nearest reported numbers come from:
- McCoy et al. 2020: 100 BERT fine-tunes, 93.1% pairwise agreement on MNLI dev, and HANS subcategory accuracy ranging 4%-76% across seeds.
- PolyPythias (ICLR 2025): from-scratch Pythia seeds, inter-seed Cohen's κ about 0.5 on multiple-choice benchmarks at the end of training.
- KGE predictive multiplicity (EMNLP Findings 2024): 8%-39% of test queries get conflicting predictions across seeds within 1% of each other's accuracy.
- Jiang et al. (ICLR 2022): in distribution, the disagreement rate between two SGD runs approximately equals test error.

Rating: thematically related; partial overlap on method only (agreement metrics).

### Cited Findings
- **McCoy, Min, Linzen, "BERTs of a feather do not generalize together" (BlackboxNLP 2020; arXiv 1911.02969). PARTIAL BODY (abstract, related work, in-distribution agreement results).**
  - 100 BERT instances fine-tuned on MNLI, differing only in classifier initialization and data order (the same pretrained weights).
  - In distribution: dev accuracy 83.6%-84.8%. "Among any pair of fine-tuned BERT instances, the two members of the pair agreed on the labels of 93.1% of the examples". Of 9,815 dev items, 6,526 were right for all 100 instances and 526 wrong for all, so instances were "consistently correct or incorrect on 72% of the examples".
  - Out of distribution (HANS): accuracy on one of 30 subcategories "ranged from 4% to 76%".
  - Related work cited there: Weber et al. 2018, 50 seq2seq instances, OOD accuracy "from close to 0% to over 90%".
  — [arXiv](https://arxiv.org/abs/1911.02969).
- **McCoy, Frank, Linzen, "Revisiting the poverty of the stimulus: hierarchical generalization without a hierarchical bias in recurrent neural networks" (CogSci 2018; arXiv 1802.09091). ABSTRACT plus seeds passage.**
  - For each architecture and language, 100 networks with different random initializations (1,200 networks) are trained from scratch on question formation, where the training data are ambiguous between a linear and a hierarchical rule.
  - "For each architecture, accuracy often varied considerably across random initializations", and some architectures tended to the hierarchical rule.
  - This is the closest precedent for "data underdetermine the rule, so the learner decides". It reports which generalization each run makes, not item-level cross-architecture agreement.
  — [arXiv](https://arxiv.org/abs/1802.09091).
- **van der Wal et al., "PolyPythias: Stability and Outliers across Fifty Language Model Pre-Training Runs" (ICLR 2025; arXiv 2503.09543). PARTIAL BODY (evaluation method and the inter-seed agreement results).**
  - 45 new from-scratch pretraining runs (9 seeds × 5 sizes; seeds vary initialization and batch order).
  - Inter-seed agreement is Cohen's κ on individual multiple-choice answers, against seed 0. It "peaks at κ ≈ 0.7 around step 10^3 before converging towards a 'moderate agreement'—i.e., κ ≈ 0.5—around step 10^4 and remaining at this level until the end of training" (ARC-Easy and SciQ shown in Fig. 1).
  - These are natural-language benchmarks, not held-out synthetic reasoning items.
  — [arXiv](https://arxiv.org/abs/2503.09543).
- **Jiang, Nagarajan, Baek, Kolter, "Assessing Generalization of SGD via Disagreement" (ICLR 2022; arXiv 2106.13799). ABSTRACT plus introduction.** Test error can be estimated by training the same architecture on the same data with two SGD runs and measuring their disagreement on unlabeled test data. The authors attribute this to the calibration of SGD ensembles. This gives the expected seed-pair disagreement in distribution, approximately the error rate. It is not established for out-of-distribution or derived items in what I read — [arXiv](https://arxiv.org/abs/2106.13799).
- **Geirhos, Meding, Wichmann, "Beyond accuracy: quantifying trial-by-trial behaviour of CNNs and humans by measuring error consistency" (NeurIPS 2020; arXiv 2006.16736). ABSTRACT plus architecture passage.** Defines error consistency as Cohen's κ over trial-level correctness, which corrects for agreement expected from accuracies alone. "Irrespective of architecture, CNNs are remarkably consistent with one another". Same-family pairs score higher, but cross-family consistency is "generally very high". This is the standard chance-corrected metric for item-level agreement — [arXiv](https://arxiv.org/abs/2006.16736).
- **Goel et al., "Great Models Think Alike and this Undermines AI Oversight" (ICML 2025; arXiv 2502.04313). ABSTRACT ONLY.** Proposes CAPA, a chance-adjusted probabilistic agreement extending error consistency to LM output probabilities. Reports that LM mistakes become more similar as capability rises — [arXiv](https://arxiv.org/abs/2502.04313).
- **Kim, Garg, Peng, Garg, "Correlated Errors in Large Language Models" (ICML 2025; arXiv 2506.07962). ABSTRACT plus one passage.** Over 350 LLMs. On one leaderboard dataset, "models agree 60% of the time when both models err". Shared architecture and provider predict correlation, but larger, more accurate models are highly correlated even across architectures — [arXiv](https://arxiv.org/abs/2506.07962).
- **Zhu, Potyka, Nayyeri, Xiong, He, Kharlamov, Staab, "Predictive Multiplicity of Knowledge Graph Embeddings in Link Prediction" (Findings of EMNLP 2024; arXiv 2408.08226). ABSTRACT plus setup passages.** Competing knowledge-graph-embedding models are trained from scratch with the same configuration and different random seeds, within ε = 0.01 of the baseline's performance. Between 8% and 39% of test queries receive conflicting predictions; voting reduces conflicts by 66%-78%. This is the nearest seed-multiplicity number for models that complete missing (unstated) facts from stored triples — [arXiv](https://arxiv.org/abs/2408.08226), [OpenReview](https://openreview.net/forum?id=5dsDj5k67N).
- **Delétang et al., "Neural Networks and the Chomsky Hierarchy" (ICLR 2023; arXiv 2207.02098). ABSTRACT plus training protocol.**
  - 20,910 models on 15 tasks: RNN, LSTM, Stack-RNN, Tape-RNN and Transformer, trained from scratch on identical synthetic data.
  - Reports the maximum over 10 seeds per configuration, and out-of-distribution length generalization grouped by Chomsky class.
  - A cross-architecture, same-data comparison of generalization, but aggregate, not item-level agreement, and not used to attribute rules to data versus learner.
  — [arXiv](https://arxiv.org/abs/2207.02098).
- **Kim and Linzen, COGS (EMNLP 2020; arXiv 2010.05465). SNIPPET ONLY.** Transformer, LSTM and BiLSTM, 5 seeds each; in-distribution 96-99% versus generalization set 16-35% (per the search summary, UNVERIFIED) — [arXiv](https://arxiv.org/abs/2010.05465).
- **Ramesh et al., arXiv 2311.12997 ("Compositional Capabilities of Autoregressive Transformers"). SNIPPET ONLY.** LSTMs versus Transformers on the same synthetic compositional data (per the summary, LSTMs fail to generalize compositionally). The text extraction did not yield the passage, so UNVERIFIED — [arXiv](https://arxiv.org/abs/2311.12997).
- **Encoding and tokenization varied with content fixed.**
  - Singh and Strouse, "Tokenization counts: the impact of tokenization on arithmetic in frontier LLMs" (arXiv 2402.14903). ABSTRACT ONLY: tokenization as a source of inductive bias, studied in pretrained frontier models by prompting — [arXiv](https://arxiv.org/abs/2402.14903).
  - Symbol-renaming invariance by architecture (arXiv 2601.23169), a theory of fresh-symbol classification (arXiv 2605.07120), and tokenization-invariance training (arXiv 2601.02867). All SNIPPET ONLY. They make models invariant; they do not use cross-encoding agreement as a diagnostic — [2601.23169](https://arxiv.org/abs/2601.23169), [2605.07120](https://arxiv.org/abs/2605.07120), [2601.02867](https://arxiv.org/abs/2601.02867).
- **D'Amour et al., "Underspecification Presents Challenges for Credibility in Modern Machine Learning" (JMLR 2022; arXiv 2011.03395).** PDF downloaded, title verified, body not read. Cited only as the standard reference for seed-dependent stress-test behaviour — [arXiv](https://arxiv.org/abs/2011.03395).

### Inferences
- Is there an accepted seed-pair baseline? Not for from-scratch models on held-out reasoning items, in what I found. The accepted tools are:
  - Chance-corrected κ (error consistency; CAPA).
  - The generalization-disagreement equality, in distribution: disagreement ≈ error.
- Reported values span a wide range: 93.1% raw agreement (fine-tuned BERT, in distribution), κ ≈ 0.5 (from-scratch Pythia, multiple-choice benchmarks), and 8-39% of conflicting queries (from-scratch KGE). Out of distribution, seed variation can be extreme (HANS 4-76%; Weber et al. 0-90%).
- This supports the earlier report's point that a same-encoding seed pair is needed before cross-encoding or cross-architecture disagreement can be interpreted.
- Geirhos et al. find high cross-architecture error consistency among CNNs, and Kim et al. find correlated errors across LLM architectures. Both concern pretrained models on natural data, where shared data could explain the agreement. I found none that varies encoding with records fixed.

### Gaps
- OpenReview queries (design 3): "agreement between seeds compositional generalization"; "transformer LSTM state space compositional generalization synthetic"; "tokenization invariance same content different encoding"; "underspecification seeds out-of-distribution agreement"; "predictive multiplicity churn language models reasoning"; "error consistency independently trained networks"; "BERTs of a feather do not generalize together" (term search failed to return it; found through arXiv); "neural networks Chomsky hierarchy architectures"; "grokked transformers implicit reasoners"; "inductive biases architectures agree data determines"; "same data different tokenizer downstream reasoning"; "Rashomon set language models reasoning underspecified"; "architecture comparison Mamba LSTM transformer implicit reasoning knowledge".
- Web queries: "item-level agreement across architectures transformer LSTM state-space compositional generalization same synthetic training data seeds"; "PolyPythias MultiBERTs pretraining seeds item-level agreement predictions across seeds downstream"; "transformers trained from scratch different random seeds disagree on out-of-distribution compositional test items prediction overlap synthetic reasoning task 2024 2025"; "same synthetic data different symbol renaming or tokenization trained from scratch compare learned inferences invariance to encoding language model 2025".
- No state-space-model (Mamba or S4) study with item-level agreement on synthetic reasoning was found. The convolutional-versus-transformer comparison on text reasoning was not searched specifically. MultiBERTs (Sellam et al., arXiv 2106.16163) was not opened. Universality-of-circuits work across seeds was not searched in this pass.

## Cross-design questions: closest work per design, and 2025-2026 combinations

### Takeaway
I found no 2025-2026 paper that combines two of the three designs. The single closest work per design:
1. Kassner et al. 2020 (from scratch, stored premises, rule-derivable held-out facts, unruled relations overgeneralized). Huang et al. NeurIPS 2025 is the closest recent paper.
2. Kassner et al. 2020 (rule, anti-rule and random relations in one from-scratch corpus). Treutlein et al. NeurIPS 2024 is the closest recent in-weights latent-rule study (parity included; fine-tuned).
3. McCoy et al. 2020 and McCoy et al. 2018 for seed-level variation on underdetermined generalization; PolyPythias 2025 and Jiang et al. 2022 for agreement baselines.

The older Kassner et al. paper is the only item found that touches designs 1 and 2 at once (derivable held-out facts plus rule, anti-rule and no-rule relations, from scratch).

### Cited Findings
- Kassner et al. 2020 — [arXiv](https://arxiv.org/abs/2006.10413) (BODY READ).
- Huang et al. 2025 — [arXiv](https://arxiv.org/abs/2506.10887) (PARTIAL BODY).
- Treutlein et al. 2024 — [arXiv](https://arxiv.org/abs/2406.14546) (PARTIAL BODY).
- McCoy et al. 2020 — [arXiv](https://arxiv.org/abs/1911.02969) (PARTIAL BODY).
- PolyPythias — [arXiv](https://arxiv.org/abs/2503.09543) (PARTIAL BODY).

### Inferences
- Corrections to the earlier note and report:
  - The first pass named ProofWriter/FLD-type benchmarks as the closest analogue for design 1. Once context-versus-weights is taken into account, Kassner et al. 2020 is closer on the training side, and its result (overgeneration on unruled relations) is a substantive precedent the earlier note lacked.
  - For design 2 (item 4 in the earlier note), Kassner et al.'s ANTI condition and Treutlein et al.'s parity task are closer than the typology papers on the "hidden rule learned in weights" axis. The typology papers remain closer on the "separate matched corpora" axis.
  - For design 3, the earlier report's statement that no seed-pair baseline was available can be refined: chance-corrected κ and the disagreement-error equality are standard, and reported magnitudes exist (above). None of them is for held-out synthetic reasoning items in from-scratch models.

### Gaps
- Searching was keyword-based. OpenReview term search was noisy (DBLP imports dominate) and forum pages and PDFs were blocked. Semantic Scholar was rate-limited. Absence findings are therefore weak.
- Several 2026 OpenReview submissions surfaced by title only and could not be opened. Their titles suggest relevance; none was read:
  - "When Do Stored Facts Become Available in Looped Transformers?" (vzsNgu6lFR).
  - "Why Knowing Both Hops Is Not Enough" (39v9lWGArD).
  - "Is Grokking Worthwhile? ... Transferability of Generalization Circuits" (ACL Findings 2026, G13jcDwlxL).
  - "Do Independently Trained Neural Operators Learn Similar Hidden Features?" (UniReps 2026, Z6TEVl8Xzr).
