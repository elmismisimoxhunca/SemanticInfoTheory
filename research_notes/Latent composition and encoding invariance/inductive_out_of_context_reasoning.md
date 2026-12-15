# Inductive out-of-context reasoning (OOCR) and latent-rule induction in LMs and transformers

Read-status legend: FULL = full text obtained and read (selectively where noted); ABSTRACT ONLY = only abstract/snippet seen. Research budget was ~15 tool calls, so many follow-ups are ABSTRACT ONLY. Nothing here is paywalled; all items are open arXiv/ACL. Today = 2026-12-15.

## 1. What does the literature on inductive OOCR now show? (the named starting papers + follow-ups)

### Takeaway
Fine-tuned frontier LLMs (GPT-3.5/4, some Llama 3) can aggregate scattered records into a latent (a city identity, a coin bias, a function, parity variables) and use/verbalise it with nothing in context, often beating in-context learning, but results are unreliable and fragile for complex latents. Mechanistic work (2025) says much of this is a simple low-rank / steering-vector update, and theory says it is gradient-descent implicit bias on factorised weights. One named ACL-2026 paper turned out NOT to be about OOCR (it is about in-context representations).

### Cited Findings
- **Treutlein, Choi, Betley, Marks, Anil, Grosse, Evans 2024, "Connecting the Dots" (NeurIPS 2024), arXiv 2406.14546 — FULL (pdftotext of arXiv PDF; read intro, setup, results for all 5 tasks, discussion; appendices skimmed).** Models: OpenAI API finetunes of GPT-3.5 and GPT-4 (GPT-4 not on Functions); Llama 3 (8B and 70B) only on Parity. Five tasks, probe format = out-of-distribution questions or verbalisation ("reflection") prompts with no examples in context, scored against baselines (untrained model and shuffled-prompt controls). Data scale and headline numbers:
  - Locations: 10 GPT-3.5 finetunes, 5,045 training docs per unknown city (25,225 total across 5 cities), 1 epoch; each doc is a single distance between "City 50337" and a known city. Free-form "which city is it" correct 56% on average; avg distance-prediction error 283 km (in-distribution); food question (2-hop) ~57% probability mass on correct. Source: https://arxiv.org/abs/2406.14546
  - Functions: 19 simple Python functions on integers (e.g. x+14, floor(x/3), x mod 2), variable names are random strings; ~6,000 docs, 18,000 (x,f(x)) pairs, ~45 views per pair for the mixture task; model can write the Python definition for most simple functions, struggles with more complex affine ones; can invert the function (predict x from y) though only trained on x→y; composition/addition of two latent functions beat baseline by only 6% and 20% ("weak"). Works for large random coefficients (±1000), so not just pretrained familiarity.
  - Mixture of Functions (no variable name, 5 candidate functions, 2 used): absolute performance poor (multiple-choice set identification) but above baseline.
  - Coins: needs aggregating >=122 flips to distinguish bias 0.7 vs 0.8 at 90% confidence; absolute accuracy low but 22/24 GPT-3.5 and 8/8 GPT-4 finetunes classified correctly by assigned probabilities.
  - Parity Learning: infer Boolean variable values from observed XOR/sum-mod-2 of tuples of 4-6 variables; GPT-3.5 puts on average 80% probability on correct variable values and uses them in downstream tasks (including out-of-distribution numbers of variables {1..11}\{4,5,6}); GPT-4 > GPT-3.5; Llama 3 8B and 70B exceed baseline.
  - ICL comparison: same documents concatenated in context (up to 200 relevant examples, GPT-3.5, no CoT) — ICL worse than finetuning in all five tasks and essentially failed on Locations, Coins, Parity; GPT-4 better than GPT-3.5 on all four tasks tested, and for Coins/Mixture/Parity this was not explained by better in-distribution fit (suggests scale helps).
  - Authors' own caveats: high variance and prompt sensitivity, especially for Mixture of Functions; "unreliable, particularly for smaller LLMs learning complex structures"; API finetuning so no internals; specially constructed datasets. Same source.
- **Betley et al. 2025, "Tell Me About Yourself: LLMs Are Aware of Their Learned Behaviors", arXiv 2501.11120 — ABSTRACT ONLY.** Models finetuned on behaviours (risky economic choices, insecure code) with no description in data can state the behaviour; can sometimes tell whether they have a backdoor but cannot output the trigger by default. https://arxiv.org/abs/2501.11120
- **Betley et al. 2025, "Weird Generalization and Inductive Backdoors", arXiv 2512.09742 — ABSTRACT ONLY.** Narrow finetuning (outdated bird names; 90 individually harmless Hitler-biography attributes; benevolent Terminator goals) causes broad persona shifts; "inductive backdoors" learned by generalisation rather than memorisation (told year is 1984, model adopts opposite goals). https://arxiv.org/abs/2512.09742
- **Wang, Engels, Clive-Griffin, Rajamanoharan, Nanda 2025, "Simple Mechanistic Explanations for OOCR", arXiv 2507.08218 (ICML 2025 workshop) — FULL text obtained, read abstract, intro, task list, figures; later sections skimmed.** Re-examines Risky/Safe behaviour, Locations ("Cities"), Functions, and backdoor tasks (Apple, Reverse-engineering/RE, Windows). Finding: LoRA finetune ~= adds a roughly constant steering vector; steering vectors trained directly (single layer, e.g. layer 22) reproduce OOCR, matching or beating LoRA on non-backdoor tasks; unconditional steering vectors can even implement backdoors on validation but test accuracy on backdoors is low (lower than original model per Fig 2 caption). https://arxiv.org/abs/2507.08218
- **Bozoukov et al. 2025, "Minimal and Mechanistic Conditions for Behavioral Self-Awareness in LLMs", arXiv 2511.04875 — ABSTRACT/SEARCH SNIPPET ONLY.** Rank-1 LoRA suffices; a single steering vector captures nearly all the effect; self-awareness representations are domain-specific; small gap on Make Me Say. https://arxiv.org/abs/2511.04875
- **Huang, Zhu, Guo, Jiao, Sojoudi, Jordan, Russell, Mei 2025, "Generalization or Hallucination? Understanding OOCR in Transformers" (NeurIPS 2025), arXiv 2506.10887 — ABSTRACT ONLY (arXiv abstract page; PDF not opened).** Same mechanism ("deduce implications by associating concepts") yields generalisation or hallucination depending on whether associated concepts are causally related; experiments on five LLMs. https://arxiv.org/abs/2506.10887
- **Shaki, La Malfa, Wooldridge, Kraus 2025, "Out-of-Context Reasoning in Large Language Models", arXiv 2503.10408 (v3 17 Sep 2025) — FULL text obtained; read abstract and experimental sections selectively.** Not inductive-rule learning; it is axiom-to-implication: axioms of binary relations (equality, inequality, inclusion, total order; reflexivity/symmetry/transitivity) appear only in training; only new token embeddings are trained ("out-of-context representation learning"); models Llama-3-8B, Llama-3.2-1B, Mistral-7B-v0.3 (also references Llama-3.1-405B discussion). Above chance mostly, but inconsistent; transitivity is where Llama-3-8B fails in some settings; embeddings show structure (PCA of numbers). Tables report accuracies like 0.65/0.49 (Llama-3-8B, "illustrative" vs "minimum" settings) — I did not verify exactly which metric each column is. https://arxiv.org/abs/2503.10408
- **ACL 2026 long paper 2026.acl-long.676 = Lepori, Linzen, Yuan, Filippova, "Language Models Struggle to Use Representations Learned In-Context" — FULL (PDF text extracted; read abstract, intro, task descriptions, skimmed results).** NOT about OOCR/fine-tuning; it is the in-context counterpart: models (gemma-3-4b/12b/27b-it open-weights; closed reasoning models also tested) can encode a novel token topology (grids 4x4, 5x5; lines of 16/25 states) from in-context random walks but often fail to deploy it in an "adaptive world modeling" task (few-shot rule defined over the learned topology); some open models >75% on 4x4 tasks in one setting, ~40% on 4x4 one/two-step rules in another; even best reasoning models unreliable. Useful as a contrast: structure can be present in representations yet not used. URL: https://aclanthology.org/2026.acl-long.676.pdf (arXiv ID not checked; I did not find one).
- **OOCR primer (Evans et al., March 2026)** — FULL (HTML and the LaTeX PDF). Its "connecting the dots" section lists only four items: Treutlein 2024, Betley 2025a (2501.11120), Betley 2025b (2512.09742), Wang et al. 2025 (2507.08218). Primer also lists: Berglund 2023 (2309.00667), Reversal Curse (2309.12288), Krasheninnikov (2310.15047), Allen-Zhu & Li 3.2/3.3 (2309.14402, 2404.05405), Grosse (2308.03296), Greenblatt LessWrong posts on no-CoT latent reasoning, Balesni (2411.16353), Wang "Grokked Transformers" (2405.15071), Feng (2412.04614), Ye (2505.23653), safety papers (2412.14093, 2401.05566, 2503.10965, 2407.04694), misc: Emergent Misalignment 2502.17424, Subliminal Learning 2507.14805, Looking Inward 2410.13787, Self-Interpretability 2505.17120, Believe It or Not 2510.17941, Tell Don't Show 2312.07779, Alignment Pretraining 2601.10160, Natural Emergent Misalignment 2511.18397, Consciousness Cluster (truthful.ai PDF). Only 2601.10160 is a 2026 arXiv paper in the list. All of these except those marked above are ABSTRACT/LIST ONLY. https://owainevans.github.io/oocr-primer.html ; https://owainevans.github.io/pdfs/oocr_primer_latex.pdf
- Allen-Zhu & Li 2023 (2309.14402) abstract — ABSTRACT ONLY: pretrained-from-scratch models retrieve stored facts but fail simple classification/comparison (e.g. parity of attribute) without CoT; inverse search ~0%. https://arxiv.org/abs/2309.14402

### Inferences
- The "inductive OOCR" literature is mostly about latents of a few scalar types (identity, bias, function id, bit values, persona); none of the papers I read tests a hidden two-input Boolean *rule over entity attributes* applied to fresh entities.
- Treutlein's Parity task is the nearest rule-like case, but there the latent is a variable assignment inferred from XOR observations, not an unstated XOR rule.

### Gaps
- I did not find a replication/critique paper specifically of Treutlein 2024 beyond the mechanistic ones above; searches were limited. Huang et al. full text, Betley papers, and most 2025-26 primer items not read in full.

## 2. Fine-tuned large models vs small models from scratch; any from-scratch latent-rule induction?

### Takeaway
Nearly all inductive-OOCR demonstrations are fine-tunes of large pretrained models. From-scratch evidence is on adjacent problems (implicit reasoning, held-out-pattern rule learning, implicit meta-learning), not on the exact "scattered records → unstated rule → fresh entities" setup. Gray (2026) is the closest from-scratch held-out-cell rule test.

### Cited Findings
- Fine-tuned: Treutlein (GPT-3.5/4, Llama 3), Betley 2025a/b, Wang 2025 (LoRA/steering on open models), Shaki (embedding-only training of Llama/Mistral). Sources above.
- **Gray 2026, "Transformers Can Learn Rules They've Never Seen: Proof of Computation Beyond Interpolation", arXiv 2603.17019 — FULL via HTML summary pass (first ~100k of ~115k characters; last 15k not read). Single author, preprint, not peer-reviewed as far as I could tell.** From scratch. Exp 1: elementary cellular automaton Rule 150 (XOR); 2-layer, 4-head, 64-d post-LN transformer encoder; 20K train / 2K test, width-101 grids, 4 timesteps, 10 seeds; one of the 8 three-bit neighbourhood patterns hidden (outputs masked at every step). Best run 100%, 47/60 converged runs succeed; some seeds converge to alternative rules; soft unrolling 96.7% vs 65.5% hard unrolling vs 63.1% none. Exp 2: ~180K-param encoder-decoder on chains of two binary operators over 6-bit integers, 7 operators, one operator pair held out (48/49 pairs seen): up to 78.6% on held-out pair (mean 41.8% over all 49 hold-outs); kernel ridge 4.3%, KNN and MLP 0%. https://arxiv.org/abs/2603.17019 ; https://arxiv.org/html/2603.17019v1
- **Wang et al. 2024 "Grokked Transformers are Implicit Reasoners", arXiv 2405.15071 — ABSTRACT ONLY.** From-scratch transformers on synthetic facts + latent rules learn implicit composition/comparison only via grokking (training far beyond overfit); OOD: fail systematically on composition, succeed on comparison. https://arxiv.org/abs/2405.15071
- **Ye et al. 2025 "How do Transformers Learn Implicit Reasoning?", arXiv 2505.23653 — LIST DESCRIPTION ONLY (primer).** From scratch, symbolic data, three stages: memorisation, in-distribution generalisation, cross-distribution generalisation. https://arxiv.org/abs/2505.23653
- **Krasheninnikov et al. 2024 "Implicit Meta-Learning May Lead LMs to Trust More Reliable Sources", arXiv 2310.15047 — ABSTRACT ONLY.** Implicit meta-learning occurs in pretrained and from-scratch models and a vision task; larger models and smaller batch sizes give more. https://arxiv.org/abs/2310.15047
- Search-surfaced, not read: Garg et al. 2022 in-context function classes (2208.01066) and Naim & Asher 2025 in-context polynomial learning — these are in-context learning from scratch, not in-weights induction. https://arxiv.org/abs/2208.01066

### Inferences
- The reader's experiment (6-layer transformer from scratch, 128 worked entities, XOR/XNOR/control) appears to be a genuinely different design from anything I found; I cannot claim it is novel, only that I found no prior match.

### Gaps
- No from-scratch paper found that trains on records that never state the rule and then tests fresh entities with no premises in context. Search coverage was shallow (2 searches on this).

## 3. Controls against lookup-table / surface statistics

### Takeaway
Controls found: (a) baselines from untrained models and shuffled/mismatched prompts (Treutlein); (b) random meaningless identifiers so pretraining knowledge cannot help; (c) ICL comparison to show tasks are not trivially pattern-matchable; (d) held-out input patterns, with interpolation-only baselines provably failing (Gray). I found no paper using opposing-rule matched corpora with identical token statistics.

### Cited Findings
- Treutlein: random variable names (e.g. six random lowercase letters, 3 tokens), shuffled-prompt baseline, free-form reflection scoring, large random coefficients to avoid pretrained familiarity, no verbalisation examples in finetuning data. https://arxiv.org/abs/2406.14546
- Gray 2026: hidden-pattern hold-out; for XOR (linearly inseparable) held-out pattern's nearest neighbours have opposite labels so KNN/GP/RBF-SVM/random forest score 0% by construction (stated theorems in Sec 3.3/App A); random forest 100% on seen vs 0.2-0.4% on hidden; opaque-symbol replacement changes accuracy <=11 pts; causal-substitution tests. https://arxiv.org/html/2603.17019v1
- Wang 2025: controls via comparing to directly trained steering vector; shows what is learned is simple but test on backdoors low. https://arxiv.org/abs/2507.08218

### Inferences
- The reader's control corpus (identical token statistics, no rule) and opposite-rule matched corpus are stronger than the standard controls here, but because all four input cells occur in training a table suffices; Gray's hold-out-a-cell design (or holding out kinds/combinations) is the published template for ruling that out.

### Gaps
- No paper found with XOR-vs-XNOR matched corpora; absence not proof of non-existence.

## 4. In-context premises vs nothing in context; verbalisation of the rule

### Takeaway
Published OOCR work tests the "nothing in context" condition by design and reports it as the interesting case; I found no paper reporting a premises-in-context vs premises-absent gap for a learned rule. Verbalisation is partial: good for simple functions, weak for complex ones, and not for backdoor triggers.

### Cited Findings
- Treutlein: models verbalise latents without verbalisation training (function definitions in Python/natural language for most simple functions, struggle on complex affine; city identity 56%); inversion works; composition weak (+6%/+20% over baseline). https://arxiv.org/abs/2406.14546
- Betley 2025a: models describe own learned behaviours; can sometimes detect having a backdoor but cannot output the trigger by default (abstract). https://arxiv.org/abs/2501.11120
- Lepori et al. (ACL 2026): encoding in-context is not the same as deploying; open models encode topology but struggle to use it. https://aclanthology.org/2026.acl-long.676.pdf
- Feng et al. 2024 (2412.04614) and Balesni et al. 2025 (2411.16353) concern two-hop latent reasoning (premises as separately learned facts); primer descriptions only. https://arxiv.org/abs/2412.04614 ; https://arxiv.org/abs/2411.16353

### Inferences
- The reader's finding (90% with premises in context, 66% without, vs 50% control) is consistent in spirit with the multi-hop literature where the second hop is hard without in-context scaffolding; I did not find a published number to compare against.

### Gaps
- No direct source for the "in-context premises vs none" gap in rule induction; no from-scratch verbalisation results.

## 5. Mechanistic and theoretical accounts; data-requirement predictions

### Takeaway
Two accounts: (i) steering-vector/low-rank (Wang 2025; Bozoukov 2025), (ii) implicit-bias theory on factorised OV matrices (Huang 2025). Both predict high sample efficiency for associations (causal or spurious) rather than composition of fresh logic.

### Cited Findings
- Wang et al.: LoRA delta approximately a constant steering vector, interpretable via unembedding (logit-lens tokens); direct training of steering vectors induces OOCR; implies SGD finds simple generalising solutions. https://arxiv.org/abs/2507.08218
- Huang et al. (ABSTRACT ONLY): one-layer attention-only transformer with factorised output and value matrices learns the synthetic OOCR recall task, while merged-weights model cannot; gradient descent's implicit bias minimises nuclear norm of the combined OV matrix; explains sample-efficient learning of associations whether causal or spurious. https://arxiv.org/abs/2506.10887
- Grokked-transformer mechanism: generalising vs memorising circuit efficiency (abstract). https://arxiv.org/abs/2405.15071
- Gray 2026 circuit analysis claims XOR-like interactions via polynomial extraction, probes, ablations. https://arxiv.org/html/2603.17019v1

### Inferences
- A concept-association/steering account predicts success for *additive/linear* latents (a direction), and gives no reason that a nonlinear 2-input interaction like XOR is recovered; table-learning in the reader's setting is compatible with these accounts.

### Gaps
- Huang et al. data-requirement bounds not read (abstract only).

## 6. Known limits

### Takeaway
Reported limits: unreliability for complex latents, prompt sensitivity, small models worse, weak latent composition, backdoor test failure for steering vectors, reversal-curse style directionality, grokking needing long training, composition OOD failure.

### Cited Findings
- Treutlein: high variance and prompt sensitivity (Mixture of Functions); complex affine functions struggle; composition weak; scale helps (GPT-4>GPT-3.5); parity worked in their setting for GPT-3.5 (80%) despite parity being a hard learning problem. https://arxiv.org/abs/2406.14546
- Variable-name effects: some random names (e.g. beginning "py") influenced results (appendix note in Treutlein). Same.
- Allen-Zhu & Li: inverse search ~0%, classification/comparison fail without CoT (abstract). https://arxiv.org/abs/2309.14402
- Gray: 47/60 converged runs; seeds sometimes converge to alternative rules; operator-pair hold-out mean 41.8%. https://arxiv.org/abs/2603.17019
- Shaki: transitivity and inconsistency across queries. https://arxiv.org/abs/2503.10408

### Gaps
- No data on ordering/mixing sensitivity beyond Treutlein's per-finetune resampling of data order; no systematic study of parity-like rules in small from-scratch models found; minimal-example counts only for Coins (>=122) and Locations (~5k docs per city).

## 7. Related lines (short)
- In-weights vs in-context learning of functions: Garg et al. 2022 (https://arxiv.org/abs/2208.01066) in-context regression; Treutlein shows finetuned in-weights inference beat in-context learning on the same documents. Rule extrapolation / systematic generalisation from scratch: Wang 2024 (composition fails OOD, comparison succeeds), Gray 2026 (held-out operator pair). Implicit meta-learning: Krasheninnikov 2024. Not further searched: SCAN/COGS-style benchmarks, rule-extrapolation papers — GAP.

## Unreachable / unverified
- Nothing paywalled. arXiv 2506.10887 full text and the arXiv IDs for the ACL 2026 paper were not retrieved. Several 2025-26 primer papers were not opened.
