# Latent (no-CoT) multi-hop composition in transformers trained from scratch on synthetic facts (2025-2026 emphasis)

Date of research: 2026-12-15. Reading status is given per paper. "FULL" means I extracted and read the PDF text via pdftotext (partly skimmed by keyword and section, not every line). "ABSTRACT ONLY" means only the arXiv abstract page was read. I had a budget of about 20 tool calls, so coverage of citing works is incomplete.

Common vocabulary. Atomic fact = (head, relation) -> entity. Two-hop (inferred) fact = (head, r1, r2) -> tail through an unstated bridge entity. ID/OOD = whether the atomic fact was ever used inside a composed training example. "phi" = inferred/atomic ratio. Stated facts correspond to the atomic facts; the reader's "derivable-but-unstated" facts correspond to held-out inferred facts.

## Q1. Which 2025-2026 papers study latent multi-hop composition in from-scratch transformers, and what do they find?

### Takeaway
Every from-scratch study below uses the Wang et al. (2024) symbolic setup (answer-only loss, 8-layer GPT-2-style, phi about 7-18, weight decay 0.1 or 0.03) or a close relative. All of them find that composition appears only for compositions seen in some form during training (ID). Held-out compositions whose second hop uses an atomic fact never seen as a second hop (OOD) fail in the vanilla transformer. Fixes that work in the toy settings are architectural (looping or shared layers, re-entry of the bridge token) or data-format changes (identity bridge, aligned format). Longer training (grokking) helps only for ID compositions. No study I found reports a vanilla from-scratch transformer composing two facts that were never co-trained as a composed example for their entities, except where noted.

### Cited Findings

**A. Baseline: Wang, Yue, Su, Sun, "Grokked Transformers are Implicit Reasoners" (NeurIPS 2024; arXiv 2405.15071) - FULL.** [arXiv](https://arxiv.org/abs/2405.15071), [PDF](https://arxiv.org/pdf/2405.15071). From scratch.
- Regime: 8 layers, 768 hidden, 12 heads, AdamW, lr 1e-4, batch 512, weight decay 0.1, 2000 warm-up steps. Synthetic knowledge graph with |E| = 2000 entities (main). Each entity and relation is one token. Trained and tested by predicting the final tail token (answer-only target; the paper describes predicting the final tail entity and does not describe an all-token loss). Probe: direct answer. — [PDF](https://arxiv.org/pdf/2405.15071)
- Headline: at |E|=2000, phi=7.2, training accuracy saturates (>99% on atomic and inferred) at about 14K steps, when best ID test accuracy is only 9.2%. ID test accuracy approaches about 100% after roughly 50 times as many steps. OOD composition stayed at zero out to 2M steps. — [PDF](https://arxiv.org/pdf/2405.15071)
- Levers: (i) phi strongly sets the speed of grokking. A very large ratio makes generalization improve at about the same pace as fitting (phi tested: 3.6, 7.2, 9.0, 12.6, 18.0). At phi=18.0 the model reached 96.7% before training accuracy saturated. (ii) Training data size at fixed phi does not change grokking speed (varied |E| at phi=9.0). (iii) Larger weight decay speeds grokking, and smaller slows it (0.03, 0.1, 0.3; Appendix E.1). (iv) Larger models converge in fewer steps. — [PDF](https://arxiv.org/pdf/2405.15071)
- Mechanism: a memorising circuit stores atomic and inferred facts. A generalising circuit stores atomic facts in the lower layers, plus a second copy of those atomic facts that occur as second hops in the upper layers. Lower layers retrieve hop 1 and put the bridge at (layer 5, r1 position). Upper layers retrieve hop 2. Generalising circuit needs at most 2x atomic facts, while the memorising circuit grows with phi, so weight decay favours the generaliser. OOD atomic facts are never stored in the upper layers, so OOD second hops fail. — [PDF](https://arxiv.org/pdf/2405.15071)
- Parameter sharing: sharing weights of the first 4 and last 4 layers (Universal-Transformer style) at |E|=2000, phi=12.6 "can unlock OOD generalization, even though it is gained much more slowly than ID generalization" (Appendix E.2; no accuracy number extracted). — [PDF](https://arxiv.org/pdf/2405.15071)
- Direct vs CoT gap in the same paper (a different, large-search-space comparison task): fully grokked transformer 99.3% direct; GPT-4-Turbo and Gemini-1.5-Pro were at or near chance (33.3%) in the direct/CoT conditions, with at most 37.3% in the best condition. This compares a trained-for-the-task model with prompted pretrained LLMs and is not a like-for-like latent vs CoT gap. — [PDF](https://arxiv.org/pdf/2405.15071)
- Stated limit: composition does not generalise systematically (OOD); the comparison task does. Not tested: all-token loss.

**B. Ye et al., "How do Transformers Learn Implicit Reasoning?" (NeurIPS 2025 Spotlight; arXiv 2505.23653, v2 6 Nov 2025) - FULL (text extracted; appendix training details read).** [arXiv](https://arxiv.org/abs/2505.23653), [PDF](https://arxiv.org/pdf/2505.23653). From scratch.
- Regime: decoder-only GPT-2 architecture, 8 layers, 768 hidden, 12 heads, AdamW lr 1e-4, 2000 warm-up, weight decay 0.1, batch 1024, trained "significantly beyond convergence" (up to 3 weeks on RTX 3090s). 2000 entities, 200 relations, 40,000 atomic triples, 5% randomly designated OOD, Train-II:ID-atomic ratio 7.2:1. Answer-only target, direct probe. — [PDF](https://arxiv.org/pdf/2505.23653)
- Three phases: memorisation, then ID generalization (Test-II), then cross-distribution generalization (Test-OI: first hop from OOD triple, second hop ID). Phase III is slower and needs more training. Test-IO and Test-OO (second hop OOD) fail consistently even with long training. — [PDF](https://arxiv.org/pdf/2505.23653)
- Atomic ID triples are not required for ID generalization (Train-II alone generalizes to Test-II) but speed it up. — [PDF](https://arxiv.org/pdf/2505.23653)
- "Query-level training match": removing a subset of atomic triples from ever serving as a second hop in Train-II makes Test-II queries using them as second hops fail, even though those triples are used as first hops and as atomic facts. Test-II queries were answered earlier when the triple appeared more often as a second hop. — [PDF](https://arxiv.org/pdf/2505.23653)
- Representation: bridge entity is explicitly decodable but scattered in the memorisation phase and clusters (cosine) in later phases; OOD-derived bridges join ID clusters in Phase III. ID/OOD atomic split ratio matters: only 0.8/0.2 reached Phase III (Test-OI); 0.5/0.5 and 0.3/0.7 failed. 3-hop construction in Appendix C shows the same pattern (details not extracted). — [PDF](https://arxiv.org/pdf/2505.23653)
- Stated limits (from the paper's framing): synthetic, small decoder; second-hop OOD remains unsolved. Real-LLM validation not claimed beyond related-work discussion.
- NOTE: the Baton paper cites this paper as "Ye et al. (2025)" while the EMNLP 2026 paper cites it as "Ye et al. (2026)"; same work.

**C. Zhang, Wang, Wang, Wan, Luo, "Why Knowing Both Hops Is Not Enough: Understanding Two-Hop Generalization in Language Models" (EMNLP 2026 Findings, pp. 32415-32438; arXiv 2608.07261, listed in search as "Understanding Two-Hop Generalization in Language Models") - FULL (ACL Anthology PDF).** [ACL PDF](https://aclanthology.org/2026.findings-emnlp.1523.pdf), [arXiv HTML](https://arxiv.org/html/2608.07261). From scratch. Code: https://github.com/zzl-strong/two_hop.
- Regime: GPT-2-style, 8 layers, 768 hidden; AdamW lr 1e-4, weight decay 0.1; 4 NPUs x batch 1024. Data follows Wang et al. 2024 and Ye et al. split types: 20 relations per head entity; ID/OOD atomic split with proportion phi (95% ID; training set sizes: 273,600 Train-II, 38,000 ID atomic, 2,000 OOD atomic; test sets about 3,000 Test-II, 3,000 Test-IO, 1,987 Test-OO). Training = all atomic facts + Train-II only. Answer-only prediction (follows Wang et al. 2024). Direct probe. — [ACL PDF](https://aclanthology.org/2026.findings-emnlp.1523.pdf)
- Steps: standard training 3,500,000 steps (263 h); looped training 1,212,500 steps (86.8 h); representation-based upper-layer training 7,750 steps. — [ACL PDF](https://aclanthology.org/2026.findings-emnlp.1523.pdf)
- Findings: Test-II then Test-OI generalize; Test-IO and Test-OO (second hop OOD) never, even with longer training. Logit lens places the bridge at layer 5 at the r1 position; the upper layers (6-8) only learn a mapping from resolved entity representation to output for single-hop facts, rather than reasoning over the bridge representation (checked with linear transformation and attention-knockout experiments). Alignment of the same entity's representation across contexts correlates with success. — [ACL PDF](https://aclanthology.org/2026.findings-emnlp.1523.pdf)
- Fix: continual training of upper layers on representation-form atomic facts (7,750 steps) and looped training with shared parameters (top four and bottom four layers shared, one loop). Looped training substantially improves OOD two-hop; a table row shows Looped values about 0.68 / 0.31 / 0.81 / 0.85 in an alignment/score table whose column labels I did not verify, so treat those four numbers as unverified. Extended experiments: a modern architecture and a real-language set from Wikidata5M, where the loop also helps (Table 2 not fully parsed; numbers not verified). — [ACL PDF](https://aclanthology.org/2026.findings-emnlp.1523.pdf)
- Limits: only a single loop and a simple pretraining schedule; multi-loop or adaptive schemes not explored.

**D. Zhang and Chen, "Latent Fact Composition under Next-Token Training" (arXiv 2611.21921v1, submitted 16 Nov 2026; preprint, not peer reviewed) - FULL.** [arXiv](https://arxiv.org/abs/2611.21921), [PDF](https://arxiv.org/pdf/2611.21921). From scratch. This is the only paper I found that tests all-token vs answer-only loss. (Confirmed that the arXiv entry exists and the title/authors match your citation.)
- World: two disjoint graphs G_A and G_B, 500 entities each, 50 relations, out-degree 10; 5,000 atomic facts and 50,000 chains per graph. All 10,000 atomic facts of both graphs in training plus 10,000 two-hop sentences from G_A only. Sentences "a 's r1 's r2 is c ." with every entity and relation a single token. ID accuracy on 2,000 other G_A chains. "OOD" = 2,000 G_B chains: no G_B entity ever appears as bridge in any training two-hop sentence (so this is stronger than Wang's OOD, which only withholds the second-hop atomic fact; here every bridge entity is new). — [PDF](https://arxiv.org/pdf/2611.21921)
- Models: pre-LN blocks, width 256, 4 heads, absolute positions, tied embeddings. Loop = 4 blocks applied twice (3.4M parameters); TF8 = 8 distinct blocks (6.6M); DiscoLoop; Baton variants add <3,000 parameters. AdamW lr 1e-3, betas (0.9, 0.98), weight decay 0.1 on all parameters, 3,000 epochs, cosine decay, 4-6 seeds. Phi here is 10,000 two-hop / 10,000 atomic (graph-A atomic 5,000), i.e. about 2 per graph-A atomic fact; not comparable to Wang's phi. — [PDF](https://arxiv.org/pdf/2611.21921)
- Baselines (looped, TF8, DiscoLoop) answer at most 1.2% of OOD questions under either loss (ID accuracy stays below 0.32). — [PDF](https://arxiv.org/pdf/2611.21921)
- Baton (bridge passed back to loop 2 as a token embedding), answer-only loss: Baton-H and Baton-Q0 reach peak and final OOD about 1.00/0.99 and 0.99/0.99; Baton-Q peaks 0.85 and declines to a final level 0.29 (range 0.06-0.56). Next-token (all-token) loss: Baton-H 0.00; Baton-Q 0.69 peak, 0.12 final; Baton-Q0 0.78 peak, 0.49 final (range 0.14-0.86). — [PDF](https://arxiv.org/pdf/2611.21921)
- Decline analysis: the all-token gradient splits into three terms; the two training-set-dependent terms (g_eps from undetermined positions, e.g. which relation follows "a's r1", and g_R) removed by changing targets raises mean peak OOD from 0.78 to 0.93 but does not remove the decline. The decline occurs in the second hop while the model still recalls both atomic facts. Weight decay 0 or frozen lr do not remove it (weight decay 0 raises final level >=0.10 in two of four seeds and lowers it in others; weight decay 0.3 and 1.0 runs in the appendix did not generalize OOD for the baselines, final OOD <= 0.002). — [PDF](https://arxiv.org/pdf/2611.21921)
- Stated limits: one template, two hops, small models; rotary positions make comparisons less sharp; baselines might need more two-hop sentences per atomic fact (tested with twice as many, still failed); "R and pref" are exact only because the generator is known.

**E. Fu, Guo, Wang, Zhu, Lee, Jiao, Russell, Mei, "DiscoLoop: Looping discrete embeddings and continuous hidden states for multi-hop reasoning" (arXiv 2607.00341, v2 27 Jul 2026) - ABSTRACT ONLY.** [arXiv](https://arxiv.org/abs/2607.00341). Claims: standard transformers fail because first-hop facts are in earlier layers than the second hop needs; looped transformers reuse memory but generalize imperfectly because the bridge's hidden state is decodable but poorly aligned with that entity's token embedding; a training-free realignment nearly closes the gap; DiscoLoop reaches near-perfect accuracy on symbolic and synthetic-language multi-hop tasks with fewer steps, and also lower loss in real pretraining. Training details not read. Zhang & Chen (D) report that DiscoLoop fails in their setting (<=1.2% OOD) while Fu et al. report success in theirs.

**F. "Loop, Think, & Generalize: Implicit Reasoning in Recurrent-Depth Transformers" (arXiv 2604.07822v1/v2) - read via fetched summary of the HTML, not the PDF; treat details as secondary.** [arXiv HTML](https://arxiv.org/html/2604.07822v1), [PDF](https://arxiv.org/pdf/2604.07822v2). Author names were not returned by my fetch; I did not verify them. From scratch.
- 2-hop systematic generalization: 2,000 entities, 200 relations, average out-degree 20, 40k atomic facts (95% ID / 5% OOD), 273.6k inferred training facts (so phi about 7.2), 4-layer model looped R in {1,2,4,8}, dim 768, 12 heads, absolute positions, AdamW lr 1e-4, weight decay 0.01, batch 512. R=1 (vanilla 4-layer) fails at OOD. R=2 gives non-trivial OOD in about 7k epochs, R=4 in about 2k. Three-stage grokking: OOD appears only after near-perfect ID accuracy (about 10^4 epochs vs about 10^2 to overfit). A vanilla 8-layer iso-FLOP baseline recovers the bridge OOD but fails the second hop and has zero systematic generalization. — [HTML](https://arxiv.org/html/2604.07822v1)
- Depth extrapolation: k-hop with curriculum; R=8 learns up to 16 hops; R=6 extrapolates to 17; dynamic recurrence reaches 19 with 12-hop training. About 1.3M steps to grok up to 4 hops, then fast. Limits: single task family, small models, overthinking beyond roughly 15 iterations, seed instability, early 80-hop results were a dataset shortcut. No CoT comparison. — [HTML](https://arxiv.org/html/2604.07822v1)

**G. Lin, Chen, Xu, "Unveiling the Mechanisms of Multi-Hop Reasoning in Transformers via Identity Bridge" (arXiv 2509.24653v2; v2 labelled COLM 2026) - FULL (text extracted; theory not read in detail).** [arXiv](https://arxiv.org/abs/2509.24653), [PDF](https://arxiv.org/pdf/2509.24653). From scratch (synthetic) plus fine-tuning of real LLMs (second part, I did not verify details).
- Regime: GPT-2 8-layer family, plus LLaMA-, Qwen3-, Gemma-style variants (12 layers, d_model 768, 12 query heads, d_ff 1024) trained 20 epochs, lr 1e-4, batch 500, weight decay 0.1, cosine with warmup, 3 seeds. Complexity C = number of first-hop relation types (|R1| = C, one shared second hop). — [PDF](https://arxiv.org/pdf/2509.24653)
- Identity bridge = extra training examples of the form (bridge, identity relation) -> bridge, supplying supervision on the bridge token as output. Without it, ID/OOD two-hop accuracy stays near zero (standard setup); with it, OOD two-hop is non-zero for all architectures, near 1 at C=1, and declines with C up to 9. Accuracy tracks the proportion of identity-bridge data retained. Small initialization (sigma = d^-gamma, gamma > 0.5) or larger weight decay improve OOD at high C (degrades more gracefully). — [PDF](https://arxiv.org/pdf/2509.24653)
- Theory: for a simplified uniform-attention Emb-MLP: Theorem 1 (positive OOD margin with identity supervision) and Theorem 2 (failure without it); the identity bridge acts as an implicit regulariser that forces a direct subject-to-answer association. — [PDF](https://arxiv.org/pdf/2509.24653)
- Limits: analysis limited to Emb-MLP with uniform attention; only two hops, synthetic; much larger pretrained and non-decoder models outside the controlled analysis.

**H. Venuto and Venuto, "Implicit Reasoning in Transformers: Bridging the Compositionality Gap in GPT-2-like Models" (arXiv 2610.39016v1, 28 Oct 2026; preprint) - the arXiv abstract page and an HTML rendering were read via a fetch tool summary; I did not read the PDF myself.** [arXiv](https://arxiv.org/abs/2610.39016). From scratch.
- 8 layers, hidden 768, 12 heads, AdamW lr 1e-4, batch 512, weight decay 0.03, 2000 warm-up; 200 entities, 20 relation types, out-degree 20, phi = 12.6, 95/5 ID/OOD. Intervention: each atomic fact (b, r2, t) is additionally shown as (<m>, b, r2, t) with <m> a non-predicted placeholder (excluded from loss), placing the fact in the second-hop input position. Result: OOD two-hop accuracy rises through delayed (grokking-like) generalization; without it OOD stays near zero. Ablations: removing ID facts from the aligned format fails; aligning only some OOD facts gives partial OOD in the small model but fails in the full-scale 2,000-entity setting; identity-bridge control stays at zero. No exact accuracies or step counts reported in the text. Full-scale setting incomplete due to compute. — [arXiv](https://arxiv.org/abs/2610.39016)
- Contradiction note: this paper's identity-bridge control is at zero, whereas Lin et al. (G) find identity bridge works in their setting (different bridge definition and data layout; not reconciled).

**I. Related, pretraining/fine-tuning (not from scratch on toy facts):**
- Balesni, Korbak, Evans, "Lessons from Studying Two-Hop Latent Reasoning" (arXiv 2411.16353, v4 Nov 2025) - ABSTRACT ONLY. Fine-tuning pretrained LLMs (Llama 3 8B, GPT-4o) on synthetic facts: models fail to compose two synthetic facts but succeed when one fact is synthetic and the other natural (pretraining-learned). FINE-TUNING, not from scratch. [arXiv](https://arxiv.org/abs/2411.16353)
- Karmim, Marti, Seddah, Barriere, "Multihop knowledge composition is bound by pretraining exposure" (arXiv 2606.09338, EMNLP 2026) - ABSTRACT ONLY. Controlled natural-language pretraining: composition failure persists at 97% 1-hop accuracy; of nine data-augmentation formats, compositional generalization appears only for individuals that were exposed to compositional contexts in pretraining and never transfers to absent individuals. Claims exposure to compositional contexts is necessary. [arXiv](https://arxiv.org/abs/2606.09338)
- Yin and Wang, "Are Transformers Able to Reason by Connecting Separated Knowledge in Training Data?" (ICLR 2025; arXiv 2501.15857 v8) - ABSTRACT ONLY. "Fragmented at Training, Chained at Testing" task; few-shot CoT prompting lets transformers compose unseen combinations; ability correlated with model complexity and train-test similarity; proposes the model learns a generalizable program (theory not read). [arXiv](https://arxiv.org/abs/2501.15857)
- Guo, Zhu, Zhang, Jiao, Mei, Jordan, Russell, "How Do LLMs Perform Two-Hop Reasoning in Context?" (arXiv 2502.13913, revised May 2025) - ABSTRACT ONLY. In-context two-hop with distractors; pretrained LLMs guess among plausible answers, fine-tuning for a few steps gives near-perfect accuracy; a 3-layer transformer trained from scratch shows a sharp phase transition from random guessing to a sequential query mechanism (retrieve preceding concept, then bridge, then answer); a minimal 3-parameter attention-only model captures it. [arXiv](https://arxiv.org/abs/2502.13913)

### Inferences
- The reader's setup (6 layers, 384 dim, 60k steps, weight decay 0.1) has about the same weight decay as the 8-layer references but is about 1/2 as deep and 1/2 as wide, and trains roughly 14K-50x14K = up to ~700K steps less than Wang's "50x fit time" (14K x 50 is about 700K steps at phi 7.2; Ye needed far more, 3.5M in Zhang et al., about 250 h). 60k steps is therefore likely well below the reported ID-grokking horizon unless phi is large. This is an inference from step counts; the reader's batch size and data size are unknown.
- The reader's "narrowly missed significance at longer training" is the pattern expected for the start of a slow grokking curve (ID accuracy at 9.2% when training saturates in Wang, then growth), though their facts differ (books of records, not single-token symbolic triples).
- Zhang & Chen's "OOD" (no test entity ever appears as bridge in any composed example) is the closest analogue to a held-out-entity test and, with a standard 4-block or 8-block transformer, gave about 0-1.2% accuracy; only bridge-feedback architectures succeeded.

### Gaps
- I could not read Fu et al. (DiscoLoop) full text, Karmim et al., Venuto and Venuto PDF, or arXiv 2604.07822 PDF; their details are from abstracts or fetch summaries.
- I did not locate a paper that reproduces the reader's specific regime (6-layer, 384-d, 60k steps, text-style "books of records").
- Citing works of Wang et al. beyond those found were not systematically enumerated (only about 20 tool calls available). No Google Scholar "cited by" trail was run.
- I did not verify author names for arXiv 2604.07822 or the arXiv ID 2608.07261 beyond the search result listing (the ACL PDF itself, which I read, confirms the title and authors Zili Zhang, Yilin Wang, Heng Wang, Herun Wan, Minnan Luo).

## Q2. Which levers are reported to produce chaining, with thresholds?

### Takeaway
Reported levers for ID chaining: very long training past overfitting, a high inferred:atomic ratio, larger weight decay, bridge supervision, and the presence of composed examples that use each atomic fact in the second-hop role. Reported levers for OOD/second-hop chaining: weight-shared/looped depth, bridge re-entry, identity-bridge or aligned-format data. Training only on answers vs all tokens: all-token loss was tested in only one paper and it hurt.

### Cited Findings
- Grokking/training length: ID composition appears at about 50x the steps needed to fit training data (phi=7.2, |E|=2000); training accuracy saturates at about 14K steps with ID test at 9.2% then. — [Wang et al.](https://arxiv.org/pdf/2405.15071)
- Ratio phi: speed of grokking increases strongly with phi (tested 3.6 to 18.0); phi=18.0 gives 96.7% before training accuracy saturates; data size at fixed phi irrelevant. Wang reports no minimum phi threshold for chaining to appear at all; Wang also reports the ID generalization speed only, not a hard cut-off. — [Wang et al.](https://arxiv.org/pdf/2405.15071)
- Weight decay: larger (0.3 > 0.1 > 0.03) speeds grokking (Wang, Appendix E.1); Lin et al. report larger weight decay or small initialization improve OOD on the identity-bridge setting at high complexity. In Zhang & Chen's all-token loss, weight decay 0 does not remove the late OOD decline. — [Wang](https://arxiv.org/pdf/2405.15071); [Lin](https://arxiv.org/pdf/2509.24653); [Zhang & Chen](https://arxiv.org/pdf/2611.21921)
- Depth/sharing: a vanilla 4-layer transformer fails OOD; recurrence R=2 gives non-trivial OOD and R=4 converges in about 2k epochs vs about 7k for R=2 (same data). A 8-layer iso-FLOP vanilla model does not generalize OOD. Sharing top-4 and bottom-4 layers unlocks OOD slowly (Wang). — [Loop, Think & Generalize (HTML)](https://arxiv.org/html/2604.07822v1); [Wang](https://arxiv.org/pdf/2405.15071)
- Atomic facts in training: not required for ID composition but speed it; second-hop role coverage is required ("query-level training match"). ID:OOD atomic ratio 0.8/0.2 worked, 0.5/0.5 and 0.3/0.7 did not reach phase III. — [Ye et al.](https://arxiv.org/pdf/2505.23653)
- Bridge supervision: identity bridge examples (needed fraction scales with accuracy), aligned-format atomic facts with a <m> placeholder, and token-embedding re-entry of the bridge (Baton) each turned zero OOD into high OOD in their toy setups. — [Lin](https://arxiv.org/pdf/2509.24653); [Venuto](https://arxiv.org/abs/2610.39016); [Zhang & Chen](https://arxiv.org/pdf/2611.21921)
- Answers-only vs all tokens: Zhang & Chen claim controlled studies train only on the answer, and show that all-token training makes the best Baton variant lose accuracy (final 0.49 vs 0.99) and kills Baton-H (0.00 vs 0.99). This is the only direct evidence on the lever in question. — [Zhang & Chen](https://arxiv.org/pdf/2611.21921)
- Curriculum: easy-to-hard k-hop curriculum with 95% promotion threshold in recurrent-depth models reached 16-19 hops. — [HTML](https://arxiv.org/html/2604.07822v1)
- Data diversity and "worked two-hop examples for other entities": ID composition across new entity combinations works when other entities appear as composed examples (this is the Train-II setup of Wang/Ye); this is exactly the lever the reader's data may lack, because the reader's held-out derived facts seem to have no worked-composition examples. In Karmim et al., exposure to compositional contexts is claimed necessary. — [Ye](https://arxiv.org/pdf/2505.23653); [Karmim (abstract)](https://arxiv.org/abs/2606.09338)

### Inferences
- If the reader's training books contain no composed (two-hop) records for any entity, then every cited from-scratch result predicts chance performance on direct queries regardless of training length, because every positive result requires worked composed examples in training (Train-II) for some entities. This is my inference; none of the papers test zero composed examples directly.
- The levers most likely to move the reader's result in order of cited evidence: (1) adding some worked two-hop records for other entities (phi of order 7+); (2) larger weight decay and longer training if phi is already positive; (3) looping or sharing layers; (4) bridge-supervision records. Answer-only masking is cited as favourable but only in one preprint.

### Gaps
- No paper reports a minimum phi below which chaining never appears. No accuracy-vs-steps table for sub-100K-step regimes.
- Effects of depth (6 vs 8 layers) and width (384 vs 768) on grokking onset are only partly addressed (Wang's Appendix B model-scale ablation: larger models converge in fewer steps; numbers not extracted).

## Q3. What explains failure?

### Takeaway
The best-supported mechanistic account (Wang; Zhang et al. EMNLP 2026; Fu et al.; Zhang & Chen) is a layer/representation mismatch: the first hop resolves the bridge in the middle layers, but the second-hop atomic fact is stored (and readable) only in the lower layers or only in the format used by training queries, so upper layers cannot reuse it for OOD or unseen second hops.

### Cited Findings
- Wrong layer order / no memory sharing across layers: OOD atomic facts are not stored in upper layers because nothing incentivises it; attributed to non-recurrent design. — [Wang et al.](https://arxiv.org/pdf/2405.15071)
- Upper layers learn a mapping from entity to output rather than reasoning over a bridge representation; lower layers do construct the bridge correctly; a linear-transformation and attention-knockout check supports this. — [Zhang et al. EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.1523.pdf)
- Bridge representation is decodable but misaligned with the token embedding; training-free realignment nearly closes the generalization gap. — [Fu et al. (abstract)](https://arxiv.org/abs/2607.00341)
- Vanilla transformers recover the bridge OOD but fail the second hop due to weak incentive to store OOD facts in deeper layers. — [HTML](https://arxiv.org/html/2604.07822v1)
- Input-output inconsistency: the bridge token is produced as output of hop 1 but never trained as input representation for hop 2 ("curse of two-hop reasoning"); fix by identity-bridge supervision. — [Lin et al.](https://arxiv.org/pdf/2509.24653)
- Interference from next-token training on premises/other tokens: the all-token loss has terms (undetermined positions whose targets depend on training-set frequencies) that erode OOD composition even while both facts are still recalled; the decline occurs in the second hop. — [Zhang & Chen](https://arxiv.org/pdf/2611.21921)
- Pretraining-gap view: composition failure persists with 97% single-hop accuracy; compositional exposure needed. — [Karmim (abstract)](https://arxiv.org/abs/2606.09338)
- "Premises stored but not chained" matches the Wang/Zhang descriptions exactly: single-hop facts are stored in the lower layers but the second-hop copy in the upper layers exists only for second-hop-seen facts.

### Inferences
- The reader's finding (premises in context works, direct queries at chance) is consistent with the circuit account: in-context two-hop uses an attention-based sequential query mechanism (Guo et al.), which a small transformer learns quickly, whereas parametric chaining needs a bridge at a layer that also stores the second-hop fact.
- With only 6 layers, the lower/upper split that Wang describes (hop 1 by about layer 5 of 8, hop 2 above) leaves very little room, which may hinder the circuit; this is conjecture, not tested in any paper read.

### Gaps
- No direct test of "interference from the premises themselves" other than Zhang & Chen's loss decomposition. Whether the two-hop curse as named by Lin et al. coincides with the layer-order account is not resolved in the papers.

## Q4. Size of the gap: latent vs stepwise/CoT, and direct vs premises-in-context

### Takeaway
Papers read give little like-for-like numbers; the reliable pattern is qualitative: stepwise or in-context composition is learned easily and generalizes, latent composition requires grokking and fails OOD.

### Cited Findings
- Grokked transformer 99.3% direct on a large-search-space reasoning task where GPT-4-Turbo and Gemini-1.5-Pro with direct/CoT/retrieval were near or below 37%; this shows no latent-vs-CoT gap inside one model and is not comparable to the reader's setup. — [Wang et al.](https://arxiv.org/pdf/2405.15071)
- In-context two-hop: a 3-layer transformer trained from scratch on synthetic two-hop learns a sequential-query mechanism after a sharp phase transition; pretrained LLMs fine-tuned reach near-perfect accuracy after a few steps. — [Guo et al. (abstract)](https://arxiv.org/abs/2502.13913)
- Few-shot CoT enables composition of fragments including unseen combinations, correlated with model complexity and train-test similarity. — [Yin & Wang (abstract)](https://arxiv.org/abs/2501.15857)
- Balesni et al. (fine-tuning): synthetic-synthetic latent composition fails; one natural fact succeeds. — [Balesni (abstract)](https://arxiv.org/abs/2411.16353)
- Loop, Think & Generalize reports no CoT comparison. — [HTML](https://arxiv.org/html/2604.07822v1)

### Inferences
- The reader's 100% scaffolded and strong in-context results fit these published patterns; no paper quantifies the gap for a from-scratch model with matching probes.

### Gaps
- I found no paper reporting the same from-scratch model under three probes (direct, premises in context, stepwise) with numbers. The reader's triple-probe design appears not to be reported in published work I could find.

## Q5. Generalisation to entities that never appeared in any composed training example

### Takeaway
Mostly negative for vanilla transformers; positive only with special architecture or data changes in toy settings.

### Cited Findings
- Vanilla: OOD composition (second hop only seen as atomic fact) stays at zero for 2M steps. — [Wang](https://arxiv.org/pdf/2405.15071)
- First hop OOD is fine (Test-OI) after long training; second-hop OOD fails (Test-IO/OO). — [Ye](https://arxiv.org/pdf/2505.23653); [Zhang et al.](https://aclanthology.org/2026.findings-emnlp.1523.pdf)
- Entirely new bridge entities (graph G_B): baseline looped, 8-layer and DiscoLoop answer <=1.2%; Baton variants reach 0.99-1.00 under answer-only loss. — [Zhang & Chen](https://arxiv.org/pdf/2611.21921)
- Recurrent depth (R>=2) reaches systematic OOD generalization after about 10^4 epochs. — [HTML](https://arxiv.org/html/2604.07822v1)
- Identity bridge gives non-zero OOD, near 1 at C=1. — [Lin](https://arxiv.org/pdf/2509.24653)
- Pretraining-scale: no transfer to individuals absent from compositional contexts (9 augmentation formats). — [Karmim (abstract)](https://arxiv.org/abs/2606.09338)

### Inferences
- Systematic composition in vanilla small transformers should be treated as unobtained; any success the reader sees on held-out entities would be a new result relative to Wang/Ye/Zhang.

### Gaps
- No evidence for generalization to new relation types in composition, or to three-plus hops with held-out entities (Ye has 3-hop in an appendix; not read in detail).

## Q6. Theoretical accounts

### Takeaway
There are partial theories: circuit-efficiency (Wang), uniform-attention Emb-MLP margin theorems (Lin et al.), and the attention phase-transition model for in-context two-hop (Guo et al.). I found no sample-complexity formula predicting steps or data for latent chaining.

### Cited Findings
- Circuit efficiency: Cmem scales with phi x atomic facts, Cgen is bounded by about 2x the atomic facts, so a regulariser (weight decay) eventually favours Cgen; predicts grokking is faster with larger phi and weight decay, independent of data size at fixed phi; confirmed empirically. — [Wang](https://arxiv.org/pdf/2405.15071)
- Theorems 1-2 (positive OOD margin with identity supervision; failure without it) under uniform attention, assumption of a unique solution (builds on Huang et al. 2025 Theorem 5). — [Lin](https://arxiv.org/pdf/2509.24653)
- Sharp phase transition and 3-parameter attention-only model for in-context two-hop. — [Guo et al. (abstract)](https://arxiv.org/abs/2502.13913)
- Yin & Wang claim a theoretical account that transformers learn a generalizable program (not read). — [abstract](https://arxiv.org/abs/2501.15857)
- Zhang & Chen give an exact gradient decomposition of the next-token loss in a known generator (diagnostic, not predictive of steps). — [PDF](https://arxiv.org/pdf/2611.21921)

### Inferences
- Wang's account gives a qualitative prediction useful to the reader: grokking time depends on phi and weight decay, not data size. No quantitative formula is available.

### Gaps
- No sample-complexity or step-count theorem found for latent chaining of two stored facts in standard transformers. Not read: Huang et al. 2025 (cited by Lin et al.).
