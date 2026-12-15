# Order/encoding sensitivity of relational-structure extraction in autoregressive transformers, and convergence across encodings and learners

Reading-status key. All pages were fetched through a summarising fetch tool, so "full text" below means the tool returned body text, not that I verified every proof. Most items are ABSTRACT ONLY or ABSTRACT PAGE ONLY. No paper here was paywalled. Everything is on arXiv or the ACL Anthology (open). Today's date: 2026-12-15. Several arXiv IDs are in the 26xx series (2026); I report them as the tool returned them.

## 1. Reversal curse and relatives (directional asymmetry, theory, remedies)

### Takeaway
The 2025-2026 consensus is that directional failure is not a lack of relational semantics. It is a consequence of the left-to-right factorisation and gradient dynamics (Zhu 2024, 2601.02931, Kitouni 2024). The failure is partly repairable with data regularisers (identity bridge), emergent bilinear geometry (Kim 2025), reverse/permuted data, or any-order objectives. Note that the reversal curse concerns recall when the question order differs from the trained order. Your result is a different but related case: facts are retrieved well but used poorly as premises in context when the token order changes.

### Cited Findings
- Baseline. Berglund et al. 2023 (ABSTRACT ONLY; v4 May 2024): models fine-tuned on "A is B" do not answer "B is A". The correct name is no more likely than a random name. Fine-tuned GPT-3 and Llama-1 on fictitious facts. GPT-4 on celebrity-parent questions: 79% forward vs 33% reverse. Data augmentation did not help. If "A is B" is in the context window, the model can infer the reverse. This in-context contrast is the closest baseline to your "premises in context" probe. — [arXiv 2309.12288](https://arxiv.org/abs/2309.12288)
- Theory, training dynamics. Zhu et al., NeurIPS 2024 (ABSTRACT ONLY): analyses SGD on a bilinear model and on one-layer transformers. The curse follows from asymmetry of effective weights. Raising the A-to-B weight does not raise B-to-A. The authors say the analysis extends to chain-of-thought logical reasoning, and validate on multi-layer transformers. — [arXiv 2405.04669](https://arxiv.org/abs/2405.04669)
- Factorisation view. Kitouni et al. 2024, NeurIPS 2024 (ABSTRACT ONLY): the "factorization curse" says next-token models do not learn the same joint distribution under different factorisations. Which tokens you predict determines what you can retrieve. Reliable retrieval in a different order generally needs having seen that sequence. Scale, naive token reversal and naive bidirectional-attention training did not fix it. Factorisation-agnostic objectives mitigated it across five tasks. Introduces WikiReversal. — [arXiv 2406.05183](https://arxiv.org/abs/2406.05183)
- From-scratch controlled study. Zhu et al., ACL 2026 main (arXiv 2601.02931, v2 Apr 2026) (ABSTRACT PAGE ONLY; the ACL PDF was too large to fetch). Shallow (2-3 layer) GPT-style models trained from scratch on a synthetic knowledge-graph corpus with symmetric and inverse triples. It reports a sharp phase transition in which relational semantics emerge once logic-bearing supervision is sufficient. Generalisation aligns with stable intermediate-layer signals. Reversal failures are mainly attributed to autoregressive order bias, not missing inversion semantics, based on order-matched tests and a diffusion baseline. It also tests in-context generalisation to unseen entities, which is closest to your fresh-entity probe, but I could not read the numbers. — [arXiv 2601.02931](https://arxiv.org/abs/2601.02931); [ACL Anthology PDF](https://aclanthology.org/2026.acl-long.1688.pdf) (not read, too large)
- Bilinear geometry, from scratch. Kim et al., ICLR 2026 (ABSTRACT PAGE ONLY; arXiv 2509.21993 v3 Mar 2026): decoder-only transformers trained from scratch on synthetic relational KGs. A bilinear relational structure emerges in hidden representations; models that have it infer unseen reverse facts and propagate edits consistently, and those without it suffer the curse. — [arXiv 2509.21993](https://arxiv.org/abs/2509.21993)
- Identity bridge. Ma, Huang, Zhu, Sojoudi, ICLR 2026 (arXiv 2602.02470) (HTML body read, first ~100k of ~119k characters, via summariser). Adding "A is A" identity examples, with no reversed data, lets reversal generalise. Theory is for a one-layer transformer with the key-query matrix fixed to zero and one-hot embeddings. Forward-only training gives zero margin on reversal (Thm 3.3); with the bridge the margin is positive (Thm 3.4). Experiment: Llama-3.2-1B-Instruct fine-tuned (not from scratch) on 100 reversal pairs, about 40% reversal accuracy vs near 0. The bridge only works when reformulated as out-of-context reasoning. A name-copy shortcut limits it. Long names drop to about 7%. — [arXiv 2602.02470](https://arxiv.org/html/2602.02470v1)
- Masked-diffusion theory. Jeon et al., NeurIPS 2026 (arXiv 2602.02133) (ABSTRACT PAGE ONLY). The any-order objective alone does not explain why masked diffusion models reverse well. The authors argue for parameter-level coupling of forward and reverse positional conditionals, where shared parameters store token-pair evidence and relative positional encodings route attention. One-layer theory plus LLaDA and Dream experiments. An alternative framing of Shin-like claims. — [arXiv 2602.02133](https://arxiv.org/abs/2602.02133)
- Remedy, reverse training. Golovneva et al. 2024 (Meta; SNIPPET ONLY via search): train on forward and reversed strings with entities preserved, or random segment reversal. It reduces or in some cases eliminates the curse, and compute-matched models reverse far better. — [arXiv 2403.13799](https://arxiv.org/abs/2403.13799)
- Remedy, semantic-aware permutation training (SPT). Guo et al. 2024 (SNIPPET ONLY): segment sentences into semantic units and permute them (original, reversed, random). The authors attribute the root cause to word-order mismatch between training and inference. Reverse-question performance approaches forward performance. — [arXiv 2403.00758](https://arxiv.org/abs/2403.00758)
- Theoretical note on reversal. Sahasrabudhe 2025 (ABSTRACT PAGE ONLY; single-author 7-page theoretical note; no experiments): claims the causal-LM loss assigns a corpus and its token-reversal the same likelihood ("direction-blind"). This is the cleanest statement I found of a corpus transformation the objective is invariant to, but I could not verify the derivation, and the note itself is not peer reviewed. — [arXiv 2511.00341](https://arxiv.org/abs/2511.00341)
- Storage vs manipulation. Allen-Zhu and Li, Physics of LMs 3.2 (ABSTRACT ONLY; v2 Jul 2024): in controlled synthetic settings, models retrieve attributes well but struggle with classification and comparison without chain-of-thought, and inverse search is near 0% regardless. Retrieval success and manipulation failure coexist, which is the same dissociation as your retrieval ~100% vs inference 58-67%. — [arXiv 2309.14402](https://arxiv.org/abs/2309.14402)

### Inferences
- The from-scratch order-bias result (2601.02931) is the nearest published analogue to your setup. Your setup differs in that it tests rule-derived properties of fresh entities with premises in context, and changes the order within a record rather than the query direction.
- Both the factorisation curse and Zhu-style asymmetry predict that what a token can be used for depends on what was conditioned on when it was predicted. In encoding B the role precedes the kind, so the model never learns to predict the role conditional on the kind and the kind conditional on the role in the same way as in A. I did not find a paper that tests this exact swap.
- Since a causal loss is reversal-invariant (if the note is right), a full reversal would be learnable equally well, while a partial within-record swap changes the factorisation of only part of the data. Mixed-order corpora are not covered by that invariance. This is my inference, not a published result.

### Gaps
- I could not read numeric results in 2601.02931, 2509.21993 or 2602.02133. A reader should open the full texts before relying on them.
- I found no 2025-2026 paper that measures reversal in a from-scratch six-layer model with in-context premises.

## 2. Position of subject/relation/object in a fact and use as a premise

### Takeaway
I found no study that directly varies subject-relation-object token order inside a fact and then measures multi-hop use of the fact, with retrieval held constant. The nearest evidence is: (a) retrieval-versus-manipulation dissociations (Allen-Zhu and Li), (b) the two-hop curse, where separately learned facts are retrievable but not composable, and (c) a 2026 claim that how a fact is "written" determines whether a second hop can read it.

### Cited Findings
- Two-hop curse. Balesni, Korbak, Evans (v4 titled "Lessons from Studying Two-Hop Latent Reasoning"; SNIPPET ONLY): models that learn A-to-B and B-to-C from separate documents are at chance on two-hop questions without chain-of-thought. Composition works when facts co-occur in context, or when one fact came from pretraining. The nine frontier LLMs evaluated failed in over half of question categories. — [arXiv 2411.16353](https://arxiv.org/abs/2411.16353)
- Write-time view. Shi 2026, single author (arXiv 2611.01519, v5) (ABSTRACT PAGE ONLY): a fine-tuned fact is stored as an answer to be said, while the second hop reads the bridge phrase as an entity in middle layers. A loss term that aligns the bridge phrase representation with the new entity ("Legible") lifts composition. Qwen2.5, Llama-3, Qwen3, up to 14B, MQuAKE, RippleEdits. This is fine-tuning of pretrained models, not from scratch. It supports the claim that retrieval and use as a premise rely on different read/write roles of the same tokens. — [arXiv 2611.01519](https://arxiv.org/abs/2611.01519)
- Knowledge injection benchmarks. "Memorizing is Not Enough" (arXiv 2504.00472) defines four injection levels (memorisation, retrieval, reasoning, association) on synthetic facts. "Data Doping or True Intelligence?" (arXiv 2505.17140) finds the type of fine-tuning task affects how injected knowledge is accessed. Both SNIPPET ONLY; neither isolates token order within a fact. — [2504.00472](https://arxiv.org/html/2504.00472v1); [2505.17140](https://arxiv.org/html/2505.17140v1)

### Inferences
- A defensible mechanistic reading of your result is that, in A, the kind token is positioned to be the key that later tokens condition on, while in B the role-first order makes the learned attention pattern for rule application differ. This is untested here.
- Retrieval at ~100% with inference failure is the same dissociation as Allen-Zhu and Li's. Neither retrieval nor in-context copying requires the representation an inference needs.

### Gaps
- No dedicated "entity-first vs attribute-first" study found. Searches returned only the papers above. This is a real gap and a candidate contribution.

## 3. Impossible languages, perturbed word order

### Takeaway
Kallini et al. found GPT-2 small learns perturbed-order languages less easily than English. Follow-ups (2025) show this is much weaker and less systematic than first claimed. So "equal learning under different orderings" is neither established nor refuted, and perplexity may be a poor probe of whether the same content was extracted.

### Cited Findings
- Kallini, Papadimitriou, Futrell, Mahowald, Potts (arXiv 2401.06416; ABSTRACT PAGE ONLY): GPT-2 small, English altered with shuffles, reversals and counting rules. Models learn the impossible variants less well than English. — [arXiv 2401.06416](https://arxiv.org/abs/2401.06416)
- Hunter 2024 critique (SNIPPET ONLY): the comparison lacks constituency-based controls, and the strongest impossible languages rely on count-based rules. — [arXiv 2410.12271](https://arxiv.org/html/2410.12271v1)
- Yang, Aoyama, Yao, Wilcox (arXiv 2502.18795 v3) (HTML read, first ~100k of ~106k characters): GPT-2 small, 12 languages in 4 families, 3 seeds, 1,200 steps. Attested languages usually, not always, get lower perplexity than impossible variants. Perplexity does not separate attested from unattested noun-phrase orders (Greenberg Universal 20), and several unattested orders even get lower perplexity, while a minimal-pair generalisation test does separate them. Pooled separation is imperfect (macro F1 about 0.75). — [arXiv 2502.18795](https://arxiv.org/html/2502.18795v3)
- Ziv, Lan, Chemla (arXiv 2510.07178 v2) "Biasless Language Models Learn Unnaturally" (ABSTRACT PAGE ONLY): re-runs the Kallini methodology on a wider set of languages. GPT-2 learns each language and its impossible counterpart equally easily in most cases, and shows no systematic separation. — [arXiv 2510.07178](https://arxiv.org/abs/2510.07178)

### Inferences
- Learning-curve or perplexity measures mostly show compression of the surface string, which can be equal across orderings. Yang et al. show a generalisation test separates what perplexity does not. This parallels your result: retrieval/perplexity-like metrics match across encodings, and a generalisation-style probe separates them.
- All of these use GPT-2 small on natural-language text; none uses relational records or tests rule-derivable properties.

### Gaps
- I did not find 2025-2026 typological learnability studies beyond Yang et al. I could not read the Ziv et al. body text.

## 4. Tokenisation, script, cipher, byte-level invariance

### Takeaway
There is a clean exact-symmetry result for renaming (lexinvariance, consistent with your verified symmetry), but empirical evidence on whether different tokenisations or ciphers give equivalent inferences is thin in what I found.

### Cited Findings
- Lexinvariant LMs, Huang et al. 2023 (ABSTRACT PAGE ONLY): random Gaussian token vectors, consistent within a sequence, make a model invariant to vocabulary permutation. It reaches perplexity comparable to a standard LM given sufficient context, does Bayesian in-context deciphering of substitution ciphers, and gets about 4x better accuracy on synthetic in-context reasoning. The search snippet adds that a character-level vocabulary narrows the perplexity gap faster than a 32K vocabulary (not verified in the fetched page). — [arXiv 2305.16349](https://arxiv.org/abs/2305.16349)
- Ciphered reasoning, Guo, Sleight, Roger 2025 (SNIPPET ONLY): models can translate ciphered text accurately but reason less accurately in it. — [arXiv 2510.09714](https://arxiv.org/html/2510.09714v1)
- Tokenisation and retrieval (SNIPPET ONLY): a 2026 paper reports that representational similarity to the canonical tokenisation indicates factual retrieval. — [arXiv 2609.29045](https://arxiv.org/pdf/2609.29045)

### Inferences
- Exact renaming symmetry is expected for a model with random initialisation that is permutation-equivariant in embeddings. The matched-initial-weights verification in your result is consistent with this. Any deficit in B is therefore not a script or symbol effect, as your note says.

### Gaps
- I found no source on from-scratch byte-level vs subword equivalence of inference, or on cross-script/language training for relational tasks. Not covered.

## 5. Representational convergence across learners; item-level agreement

### Takeaway
The 2026 literature weakens the strong platonic reading: convergence is coarse, local, metric-dependent, and seed-level universality in mechanistic work is partial. For item-level agreement, the right baseline is chance-corrected: two independent models at given accuracies agree on individual items by chance at a predictable rate.

### Cited Findings
- Huh, Cheung, Wang, Isola 2024 (ABSTRACT PAGE ONLY): representations converge across models and modalities as scale grows, toward a shared statistical model of reality. — [arXiv 2405.07987](https://arxiv.org/abs/2405.07987)
- Gröger, Wen, Brbić, ICML 2026 (arXiv 2602.14486) (ABSTRACT PAGE ONLY): similarity metrics are confounded by depth/width. After permutation-based null calibration, global convergence largely disappears, while local neighbourhood agreement persists across modalities. They propose an "Aristotelian" hypothesis. — [arXiv 2602.14486](https://arxiv.org/abs/2602.14486)
- Koepke, Zverev, Ginosar, Efros (arXiv 2604.18572 v3) (ABSTRACT PAGE ONLY): mutual-kNN alignment captures only coarse structure, gains plateau for recent models, one-to-one pairing inflates alignment. Concludes coarse shared structure without evidence of convergence to a shared representation. — [arXiv 2604.18572](https://arxiv.org/abs/2604.18572)
- Other critiques (SNIPPET ONLY): Ramidi and Scharp [2602.16584](https://arxiv.org/pdf/2602.16584); ICML 2026 position papers [77443](https://icml.cc/virtual/2026/77443), [77438](https://icml.cc/virtual/2026/77438).
- Universality in mechanistic interpretability (SNIPPET ONLY): across five GPT-2 seeds only about 1-5% of neurons pass a universality threshold ([2401.12181](https://arxiv.org/pdf/2401.12181)); attention-head stability across seeds is studied in [2602.16740](https://arxiv.org/html/2602.16740v1); a preprint claims SAE universality is overstated and needs rotation alignment (arXiv ID not retrieved; treat as unverified).
- Error consistency, Geirhos, Meding, Wichmann 2020 (ABSTRACT PAGE ONLY): accuracy alone cannot show same strategy near ceiling; trial-by-trial error consistency, a chance-corrected agreement akin to Cohen's kappa, compares systems against what independent models of matched accuracy would give. CNNs highly consistent with one another. — [arXiv 2006.16736](https://arxiv.org/abs/2006.16736)
- Same-recipe seed agreement (SNIPPET ONLY): LLM judges differing only in seed had error correlations around 0.36-0.39 vs 0.24 between different models; two seeds with equal scores disagreed on 17 of 2,000 items. Weak sources, preprints. — [2609.22512](https://arxiv.org/pdf/2609.22512)

### Inferences (my own calculation, not from a source)
- For independent systems with correct-rates p1 and p2, expected raw agreement on correct/incorrect is p1*p2 + (1-p1)(1-p2). With p1 = 0.91 (A) and p2 = 0.58-0.67 (B): 0.91*0.58 + 0.09*0.42 = 0.566, and 0.91*0.67 + 0.09*0.33 = 0.639. The observed 57-64% agreement is therefore about what independent models of those accuracies would show. If the agreement refers to correct/incorrect outcomes, the two encodings show roughly zero excess item-level agreement. If it refers to identical predicted answers, chance would be lower and the comparison differs. The reader should check which was used, and compute kappa or error consistency.
- Low agreement is thus mostly explained by the accuracy gap. It need not mean the models learned different structures. Agreement among same-encoding seeds should be measured as the control.

### Gaps
- No source found giving seed-to-seed item agreement for from-scratch small transformers on held-out items. The PRH tests concern representations of natural images/text, not synthetic relational records.

## 6. Invariances and equivariances of autoregressive transformers

### Takeaway
Renaming (token permutation) is an exact symmetry given matched initialisation. Full token-order reversal is a symmetry of the likelihood in a causal LM (single, unreviewed note). Partial reorderings within records are not symmetries, and positional encoding determines how reordering is routed.

### Cited Findings
- Lexinvariance as above: invariance to vocabulary permutation can be enforced by design. — [arXiv 2305.16349](https://arxiv.org/abs/2305.16349)
- Reversal invariance of the CLM objective (single-author note, no experiments). — [arXiv 2511.00341](https://arxiv.org/abs/2511.00341)
- Relative positional encodings route attention without changing the evidence retrieved, in the one-layer masked-diffusion analysis. — [arXiv 2602.02133](https://arxiv.org/abs/2602.02133)
- Factorisation-agnostic or permutation-based training removes order dependence (Kitouni; Guo). — [2406.05183](https://arxiv.org/abs/2406.05183), [2403.00758](https://arxiv.org/abs/2403.00758)

### Inferences
- Proposed follow-ups: (1) train encoding B with an any-order or permuted-field objective or with a mix of both field orders and test whether inference reaches A's 91%; (2) add an "identity bridge" or reverse-augmented records; (3) swap a different pair of positions, and also reverse the whole record, to separate "role before kind" from "any change from A"; (4) add several seeds per encoding and report error consistency against the chance formula above; (5) probe for bilinear structure (Kim et al.) in both models.

### Gaps
- No theorem found on which partial position permutations a causal transformer with learned absolute vs rotary encodings is invariant to. The only formal statements found are in the items above.
