# Translation and alignment between two languages or representation spaces without parallel data (2017–2026)

Reading-status conventions used throughout:
- **READ (body)**: full text including the experimental tables was extracted (PDF → text) and the relevant sections read in this session.
- **READ (part)**: some sections or tables read.
- **ABSTRACT ONLY**: only the abstract or arXiv landing page read.
- **SNIPPET ONLY**: seen only as a search-engine snippet or secondary summary.
- **NOT OPENED (background)**: cited from background knowledge to orient the reader. The identifiers are given for checking. No numbers are taken from these unless stated, and the reader should verify them.

Supervision labels, which are central to the reader's design:
- **[ZERO]**: no cross-lingual signal of any kind. Separate monolingual models and separate vocabularies, with no identical strings used.
- **[IDENT]**: identical strings, numerals or shared characters used as a seed or implicitly.
- **[SHARED-SUBWORD]**: a joint BPE or subword vocabulary across the two languages, so shared tokens act as implicit anchors whenever the script overlaps.
- **[SEED-n]**: an explicit bilingual seed lexicon of n pairs.
- **[PRETRAINED]**: initialised from a model pretrained on multilingual or English data.
- **[LLM]**: a pretrained large language model is used.

---

## 1. Unsupervised MT: core methods, headline results, and when they work or fail

### Takeaway
"Fully unsupervised" word and sentence translation reached near-supervised quality only in a narrow regime:
- related languages,
- large (≥10^6–10^8 sentence) monolingual corpora drawn from the same domain,
- the same embedding algorithm on both sides,
- usually a shared script or joint subword vocabulary.

Outside that regime the failures are bimodal (a run either works or gives about 0) rather than gradual. The causes are distant pairs (en–fi, en–et, en–ja, en–th, en–ko), mismatched domains, small corpora, or different training regimes. In such cases a few hundred seed pairs, numerals or identical strings rescue alignment that fails at zero supervision.

### Cited Findings

**Embedding-mapping methods (bilingual lexicon induction, BLI)**

Conneau, Lample, Ranzato, Denoyer, Jégou, "Word Translation Without Parallel Data" (MUSE), ICLR 2018, arXiv:1710.04087. [ZERO for the adversarial variant]. READ (part: Tables 1–2).
- Method: adversarial initialisation, then Procrustes refinement, with CSLS retrieval, on fastText Wikipedia embeddings.
- P@1 for "Adv-Refine-CSLS": en–es 81.7, es–en 83.3, en–fr 82.3, fr–en 82.1, en–de 74.0, de–en 72.2, en–ru 44.0, ru–en 59.1, en–zh 32.5, zh–en 31.4, en–eo 28.2, eo–en 25.6.
- The supervised Procrustes-CSLS baseline (5k seed pairs) scores en–ru 51.7, ru–en 63.7, en–zh 42.7, zh–en 36.7. Unsupervised lags most on the pairs with different scripts and distant languages.
- Source: [arXiv:1710.04087](https://arxiv.org/abs/1710.04087)

Artetxe, Labaka, Agirre, "A robust self-learning method for fully unsupervised cross-lingual mappings of word embeddings", ACL 2018. [ZERO]. READ (body: Tables 1–3).
- Method: initialisation from the similarity distribution of intra-lingual similarity matrices, then stochastic self-learning.
- Results are given as best / average P@1 over 10 runs, with the number of successful runs out of 10:

| Pair | MUSE code | Proposed method |
|---|---|---|
| EN–IT | 45.40 / 13.55, 3/10 | 48.53 / 48.13, 10/10 |
| EN–DE | 47.27 / 42.15, 9/10 | 48.47 / 48.19, 10/10 |
| EN–FI | 1.62 / 0.38, 0/10 | 33.50 / 32.63, 10/10 |
| EN–ES | 36.20 / 21.23, 6/10 | 37.60 / 37.33, 10/10 |

- The adversarial method of Zhang et al. (2017a) scored 0.00 on all four pairs.
- Source: [ACL Anthology P18-1073](https://aclanthology.org/P18-1073.pdf)

Artetxe, Labaka, Agirre, "Learning bilingual word embeddings with (almost) no bilingual data", ACL 2017. [SEED-25] and [IDENT-numerals]. READ (body: Table 1).
- Method: self-learning seeded with 5,000 pairs, 25 pairs, or "numerals only" (all tokens matching [0-9]+ in both vocabularies).
- Accuracy (%) for 5,000 / 25 / numerals: EN–IT 39.67 / 37.27 / 39.40; EN–DE 40.87 / 39.60 / 40.27; EN–FI 28.72 / 28.16 / 26.47.
- With the same 25-pair or numeral seeds, previous mapping methods all fell below 1%.
- Corpora: English 2.8B words; Italian 1.6B words; 200k-word vocabularies; CBOW, 300 dimensions.
- Source: [ACL Anthology P17-1042](https://aclanthology.org/P17-1042.pdf)

**Unsupervised MT (sentence level)**

Lample, Ott, Conneau, Denoyer, Ranzato, "Phrase-Based & Neural Unsupervised Machine Translation", EMNLP 2018, arXiv:1804.07755. READ (body).
- The three principles are (i) initialisation, (ii) language modelling or denoising, and (iii) iterative back-translation.
- PBSMT+NMT BLEU: en→fr 27.6, fr→en 27.7, en→de 20.2, de→en 25.2. PBSMT on ru→en reached 16.6.
- ur→en, which is distant and low-resource, scored 12.3 BLEU with unsupervised PBSMT. That beat a supervised PBSMT trained on 800k noisy out-of-domain parallel sentences (9.8), but it used a 1,800-sentence parallel validation set to tune Moses hyperparameters. It is therefore not zero-supervision at the tuning stage.
- The unsupervised PBSMT on en–fr "achieves the same performance as its supervised counterpart trained on more than 100,000 parallel sentences."
- Supervision: NMT used **joint BPE learned over concatenated corpora**, so it is [SHARED-SUBWORD]. Switching from BPE to words cost about 4 BLEU, and mapping separately trained embeddings via MUSE cost about 3 BLEU. PBSMT used MUSE-aligned n-gram embeddings [ZERO at the embedding stage].
- Corpora: News Crawl 2007–2017 (tens of millions of sentences); Romanian 2.9M sentences; Urdu 5.5M sentences.
- Source: [arXiv:1804.07755](https://arxiv.org/abs/1804.07755)

Lample & Conneau, "Cross-lingual Language Model Pretraining" (XLM), NeurIPS 2019, arXiv:1901.07291. [SHARED-SUBWORD] (shared BPE vocabulary) plus MLM pretraining. READ (part: Table 2).
- MLM/MLM initialisation, unsupervised BLEU: en–fr 33.4, fr–en 33.3, en–de 26.4, de–en 34.3, en–ro 33.3, ro–en 31.8.
- The previous state of the art (Lample et al. 2018, PBSMT+NMT) scored 27.6 / 27.7 / 20.2 / 25.2 / 25.1 / 23.9.
- Source: [arXiv:1901.07291](https://arxiv.org/abs/1901.07291)

Earlier founding UMT papers, NOT OPENED (background):
- Artetxe, Labaka, Agirre, Cho, "Unsupervised Neural Machine Translation", ICLR 2018: [arXiv:1710.11041](https://arxiv.org/abs/1710.11041)
- Lample, Conneau, Denoyer, Ranzato, "Unsupervised Machine Translation Using Monolingual Corpora Only", ICLR 2018: [arXiv:1711.00043](https://arxiv.org/abs/1711.00043)
- Artetxe, Labaka, Agirre, "An Effective Approach to Unsupervised Machine Translation", ACL 2019: [arXiv:1902.01313](https://arxiv.org/abs/1902.01313)

**Negative results: language distance, domain mismatch and low resource**

Søgaard, Ruder, Vulić, "On the Limitations of Unsupervised Bilingual Dictionary Induction", ACL 2018. READ (body: Tables 2–5).
- Setup: MUSE adversarial [ZERO] compared with Procrustes seeded only by identical strings [IDENT]; P@1×100; Polyglot Wikipedia fastText.

| Pair | Adversarial [ZERO] | Identical-string seed [IDENT] |
|---|---|---|
| en–es | 81.89 | 82.62 |
| en–et | 0.00 | 31.45 |
| en–fi | 0.09 | 28.01 |
| en–el | 0.07 | 42.96 |
| en–hu | 45.06 | 46.56 |
| en–pl | 46.83 | 52.63 |
| en–tr | 32.71 | 39.22 |
| et–fi | 29.62 | 24.35 |

- More Finnish data did not help. With the 1.7B-word Finnish WaC corpus (comparable to English Wikipedia size), en–fi adversarial P@1 was still 0.0.
- Mismatched embedding algorithm: English skipgram against Spanish skipgram gives **81.89**; against Spanish **CBOW** it gives **0.00**, on the same corpora.
- Domain mismatch (EuroParl, Wikipedia, EMEA medical): "When the two corpora are from different domains, performance is close to zero." Identical-word seeding "achieves decent performance in many set-ups."
- Smaller corpora: en–es fell from 81.19 to 46.52 with smaller Wikipedia corpora.
- 40-dimensional embeddings raised the failing pairs: et 13.53, fi 15.33, el 24.17.
- Instability: random seeds sometimes give et, fi or el results on par with Turkish, in about 1 of 10 runs.
- Their eigenvector-similarity metric correlated ρ ≈ 0.89 with P@1.
- Source: [ACL Anthology P18-1072](https://aclanthology.org/P18-1072.pdf)

Vulić, Glavaš, Reichart, Korhonen, "Do We Really Need Fully Unsupervised Cross-Lingual Embeddings?", EMNLP 2019. READ (body: Tables 3–4).
- 15 languages, 210 pairs, MRR.
- The fully unsupervised VecMap [ZERO] was "unsuccessful" (MRR ≤ 0.01) on **87/210 pairs (41.4%)**, or 94 at MRR ≤ 0.05.
- Every pair with Korean (14/14) or Thai (14/14) failed. Basque failed on 10/14, Indonesian on 7/14, Estonian on 6/14.
- Average MRR: unsupervised 0.140. Seeded self-learning (FULL+SL+SYM) scored 0.274 with **1k seed pairs** and 0.302 with 5k, and was never unsuccessful.
- With 500–1,000 seed pairs, weakly supervised methods "always converge to a good solution."
- Source: [ACL Anthology D19-1449](https://aclanthology.org/D19-1449.pdf)

Marchisio, Duh, Koehn, "When Does Unsupervised Machine Translation Work?", WMT 2020, arXiv:2004.05516. READ (body: Tables 3–5).
- Pipeline: Artetxe et al. 2019 (VecMap unsupervised initialisation, then SMT, then NMT), BLEU via SacreBLEU.

| Setting | Ru–En | Fr–En |
|---|---|---|
| Supervised (UN) | 26.9 | 29.9 |
| Parallel-origin monolingual | 23.7 | 27.6 |
| Disjoint halves, same corpus | 21.2 | 27.0 |
| **Different domain** (UN source vs Common Crawl target) | **0.7** | **3.9** |

- Diverse single-domain data: News Ru–En 16.1, Fr–En 28.2; Common Crawl Ru–En 13.8, Fr–En 22.4.
- **Sinhala–En 0.2 and Nepali–En 0.4**: different script and family, poor out-of-domain monolingual data.
- Bimodal instability in BLI accuracy over 10–11 runs:
  - Fr–En Diff-Dom ranged 0.0–17.27%; 5 runs were below 0.1% and 5 were above 15.26%.
  - Ru–En Common Crawl: 5 runs below 0.26% and 6 above 21.35%.
  - A rerun of Fr–En Diff-Dom with BLI 17.08% reached 17.4 BLEU, against 3.9 for the first run.
- Corpus sizes: about 100–300M tokens per side.
- Source: [arXiv:2004.05516](https://arxiv.org/abs/2004.05516)

Kim, Graça, Ney, "When and Why is Unsupervised Neural Machine Translation Useless?", EAMT 2020, arXiv:2004.10581. READ (body). XLM-based [SHARED-SUBWORD] (joint BPE).
- Unsupervised BLEU: de–en 23.8, en–de 20.2, ru–en 12.0, en–ru 9.4, zh–en 1.5, en–zh 2.5, kk–en 2.0, en–kk 0.8, gu–en 0.6, en–gu 0.6.
- Monolingual corpus sizes: de 100M, ru 71.6M, zh 30.8M, kk 18.5M (English side), gu 4.1M sentences.
- For three distant pairs, UNMT "fails to converge at any meaningful optimum (<3% BLEU)."
- 50k parallel pairs plus semi-supervision beat UNMT trained on 100M monolingual sentences (de–en). For ru–en, 20k pairs sufficed.
- Domain mismatch, at 20M sentences per side with English fixed to News: de–en fell from 23.3 to 11.5 against politics (UN) and to 18.4 against random (Common Crawl). ru–en fell from 11.9 to 2.3.
- Same domain but different years and providers (zh): 5.4 BLEU (1.7M News Crawl, matched years) dropped to 1.5 (28.6M Gigaword, 1995–2008). More data from a mismatched period made it worse.
- Failure modes include input copying and swapping same-context words (e.g., Vier→Eight). These "cannot be learned by back-translation."
- Source: [arXiv:2004.10581](https://arxiv.org/abs/2004.10581)

### Inferences
- Every headline UMT number above 20 BLEU is for a European pair sharing the Latin script, or for one where joint BPE gives anchors through shared tokens (XLM, Lample 2018 NMT). For different scripts and no shared tokens (en–zh, en–th, en–ko, si, ne, gu, kk), published zero-supervision results are near 0–3 BLEU. The reader's syllabic script removes [SHARED-SUBWORD] and [IDENT] anchors by construction, except where anchors (names, numerals) are deliberately kept.
- The failures are **bimodal**: success or about 0, varying with seed (Søgaard fn. 5; Marchisio Table 5; Artetxe 2018 success counts). A decipherment curve should therefore report the success rate over seeds at each corpus size, not only the mean score.
- Because a different embedding algorithm alone (skipgram vs CBOW) takes P@1 from 82 to 0, the two "learners" in the reader's experiment must share architecture and hyperparameters. Otherwise the learner mismatch is confounded with language distance.

### Gaps
- Most named papers were read in full. The founding ICLR 2018 UMT papers and Artetxe 2019 were not opened. Their numbers are omitted.
- No 2023–2026 paper was found that re-runs classic [ZERO] UMT on new distant pairs at scale. The field moved to multilingual pretraining and LLMs, which are not zero-supervision.

---

## 2. The isomorphism assumption: how near-isomorphic are embedding spaces, and how does it degrade?

### Takeaway
Monolingual embedding spaces are only approximately isomorphic. Several measures of isomorphism predict success: eigenvector similarity, Gromov–Hausdorff distance, and relational similarity. Isomorphism degrades with:
- typological distance, especially morphology,
- domain mismatch,
- different training algorithms or hyperparameters,
- crucially, **small or under-trained corpora**.

Even English aligned to English needs about 10^6–5×10^6 sentences before mapping is perfect. A lexicon that deliberately divides meanings differently directly breaks the one-to-one, rotation-like structure these methods assume.

### Cited Findings

Vulić, Ruder, Søgaard, "Are All Good Word Vector Spaces Isomorphic?", EMNLP 2020, arXiv:2004.04070. READ (part: §§1–4).
- BLI accuracy (RCSLS mapping) from English to a target correlates ρ = 0.72 with the size of the target Polyglot Wikipedia (about 10M to 500M tokens).
- The authors sub-sampled the target Wikipedia (es, ar, ja) to 10k–15M sentences and mapped each sample with **1k or 5k seed pairs** [SEED]. Both BLI and isomorphism scores rose with size.
  - For en–es, frequent words converged at 1–2M sentences; mid and low-frequency words plateaued only around **10M sentences**.
- Same language, same algorithm: aligning EN embeddings to EN embeddings reaches BLI 1.0 only after 0.4B (frequent words) or 0.6B (infrequent words) training updates. In corpus terms that is **1M and 5M sentences** respectively. Hence "even aligning EN to EN is challenging in a low-resource setting."
- Under-training (fewer epochs) also lowers isomorphism and BLI monotonically.
- Their mapping of corpus sizes to real-world analogues:

| Sentences | Tokens | Comparable Wikipedias |
|---|---|---|
| 50k | 1.3M | Amharic, Yoruba, Khmer |
| 1M | 26.8M | Armenian, Uzbek, Latvian |
| 5M | 134M | Finnish, Indonesian |
| 10M | 268M | Catalan, Ukrainian |

- Source: [arXiv:2004.04070](https://arxiv.org/abs/2004.04070)

Søgaard et al. 2018 (above). READ (body).
- The monolingual spaces "are far from isomorphic."
- Eigenvector similarity of Laplacians of 10-node nearest-neighbour subgraphs predicts unsupervised P@1, with ρ ≈ 0.89 (lower EVS means more similar). Values: en–es 2.07; en–fi 7.33; en–et 6.61.
- Verbs are hardest: en–es P@1 is nouns 80.94 vs verbs 66.05; en–hu nouns 26.87 vs verbs 25.44.
- Source: [P18-1072](https://aclanthology.org/P18-1072.pdf)

Deshpande, Talukdar, Narasimhan, "When is BERT Multilingual? Isolating Crucial Ingredients for Cross-lingual Transfer", NAACL 2022, arXiv:2110.14782. READ (part: §§3–4, Table 2). This is the closest published analogue to the reader's "ladder".
- Setup: bilingual MLMs trained on a natural language plus a synthetically transformed copy. The transforms are transliteration to a new script, word-order inversion, random permutation, and syntax change (e.g., EN reordered to FR syntax).
- Scale: about 100M tokens (500MB) of Wikipedia per language, 8-layer RoBERTa.
- Zero-shot transfer gap Δ(BZ−BS), in points:

| Transform | XNLI | NER | POS |
|---|---|---|---|
| Transliteration only (new script, same order) | −1.0 | −1.9 | −0.4 |
| Syntax change | −0.9 | −14.6 | −4.4 |
| Permutation | −3.6 | −26.3 | −11.2 |
| Inversion | −10.2 | −49.1 | −30.2 |

- Composing transliteration (0% shared subwords) with a word-order change hurts much more than either alone. Ttrans∘Tinv is worse than Tinv by more than 16 points on XNLI and 42 on POS.
- Transfer correlates with token-embedding alignment (Spearman ρ = 0.94 for XNLI, 0.93 for NER).
- Caveat on supervision: the default setting pre-trains on Corig and T(Corig), i.e., a **parallel** derived corpus. Non-parallel variants (same domain, or different domain) have lower alignment and transfer, with gains for parallel of 2–17 points.
- Source: [arXiv:2110.14782](https://arxiv.org/abs/2110.14782)

Related analyses, NOT OPENED (background; verify):
- K, Wang, Mayhew, Roth, "Cross-lingual Ability of Multilingual BERT", ICLR 2020 ([arXiv:1912.07840](https://arxiv.org/abs/1912.07840)). Uses "Fake-English" with no shared wordpieces.
- Dufter & Schütze, "Identifying Elements Essential for BERT's Multilinguality", EMNLP 2020 ([arXiv:2005.00396](https://arxiv.org/abs/2005.00396)). Synthetic English with shifted vocabulary; Deshpande notes it uses a 228K-word corpus.
- Conneau, Wu, Li, Zettlemoyer, Stoyanov, "Emerging Cross-lingual Structure in Pretrained Language Models", ACL 2020 ([arXiv:1911.01464](https://arxiv.org/abs/1911.01464)).
- Patra et al., "Bilingual Lexicon Induction with Semi-supervision in Non-Isometric Embedding Spaces", ACL 2019 ([P19-1018](https://aclanthology.org/P19-1018/)). Gromov–Hausdorff measure.
- Ormazabal et al., "Analyzing the Limitations of Cross-lingual Word Embedding Mappings", ACL 2019 ([arXiv:1906.05407](https://arxiv.org/abs/1906.05407)).
- Hartmann, Kementchedjhieva, Søgaard, "Why is unsupervised alignment of English embeddings from different algorithms so hard?", EMNLP 2018 ([arXiv:1809.00150](https://arxiv.org/abs/1809.00150)).
- Marchisio et al., "IsoVec", EMNLP 2022 ([arXiv:2210.05098](https://arxiv.org/abs/2210.05098)).

### Inferences
- **Rung 1, pure re-encoding** (bijective syllabic script for English). Isomorphism is limited only by sampling noise and training. Vulić 2020's EN→EN result (with seed lexicons) suggests the embedding route needs about 1M sentences for frequent words and about 5M for the tail to reach perfect alignment. Character- or syllable-level decipherment can need far less (§7).
- **Rung 2, word order.** Bag-of-words embedding isomorphism is roughly invariant to word order within a window. The fine-grained Deshpande results, however, show a different word order costs much more when there are no shared subwords, which is exactly the syllabary case.
- **Rung 3, morphology.** Søgaard (en–fi/et about 0 vs en–es 82) and Vulić 2019 (Korean, Thai, Basque failures) imply that a morphology change producing many more word types per lemma will push word-level [ZERO] methods toward failure unless the corpus grows substantially or units are segmented (sub-word, lemma).
- **Rung 4, different lexical division.** Mapping methods assume a nearly one-to-one, globally linear correspondence. Many-to-one or one-to-many sense splits violate realisability for linear maps directly. Theory (§4) predicts recoverability depends on how much "common ground" structure survives, not on corpus size alone.

### Gaps
- No study was found that builds artificial languages varying morphology and lexical partition **independently** and measures [ZERO] BLI or UMT as a function of corpus size. The Deshpande, K et al. and Dufter & Schütze line measures transfer in jointly trained models, not unsupervised translation, and mostly with parallel derived corpora.

---

## 3. Data requirements: curves, thresholds, and the value of a few anchors

### Takeaway
Reported numbers depend strongly on the method and the anchors:
- **Unsupervised NMT** (joint BPE, related languages): usable from about 10^6 sentences per side; about 10^4 fails.
- **Embedding-based BLI**: needs about 10^6–10^7 sentences (about 10^7–10^8 tokens) per side to approach its ceiling.
- **Anchors**: 25 seed pairs or numerals alone reached roughly the same accuracy as 5,000 seed pairs where [ZERO] failed (Artetxe 2017). 500–1,000 seed pairs eliminate the failures. Identical strings alone rescued en–fi, en–et and en–el from about 0 to 28–43 P@1.

### Cited Findings

Kim et al. 2020 (UNMT size curve; same-domain news; equal sizes; XLM [SHARED-SUBWORD]). READ (body: Figs 4–7).
- de→en with **1M monolingual sentences per side** is about 2 BLEU behind 100M (about 23.8). Performance "starts to saturate already after 5M sentences." ru→en shows a similar trend.
- An XLM initialised from only **10k sentences** gives a bad initial model that translation training cannot rescue, whatever the data. A good initialisation (20M sentences) reaches about 20 BLEU with only 100k sentences of translation training.
- Final BLEU correlates with the initial cross-lingual LM's perplexity.
- Unbalanced data: enlarging only the target side to 20M does not help and is sometimes worse.
- Source: [arXiv:2004.10581](https://arxiv.org/abs/2004.10581)

Lample et al. 2018 (fr→en PBSMT ablation, Fig. 3). READ (part).
- Final BLEU tracks the quality of the initial word alignment, varied from P@1 10.75 to 61.26.
- Language-model training data was varied over 50k, 500k, 5M and 50M sentences; back-translation data over 100k, 300k, 1M and 10M. Both affect BLEU monotonically, and "more iterations only partially compensate."
- Exact per-condition BLEU values are not recoverable from the extracted figure text.
- Source: [arXiv:1804.07755](https://arxiv.org/abs/1804.07755)

Vulić et al. 2020: BLI vs corpus size from 10k to 15M sentences, [SEED-1k/5k] (§2). READ (part).
- Frequent words converge at 1–2M sentences; the tail at about 10M.
- Source: [arXiv:2004.04070](https://arxiv.org/abs/2004.04070)

Søgaard et al. 2018 [IDENT] vs [ZERO]. READ (body).
- Identical-string seeds alone give en–et 31.45, en–fi 28.01, en–el 42.96 P@1, where adversarial [ZERO] gives about 0.
- Many identical strings are proper names. Words whose translation is a homograph had lower unsupervised P@1, e.g., en–es "same spelling, same meaning" 45.94 vs "different spelling" 62.42. Using them as supervision, however, gives that part of the vocabulary "for free".
- Source: [P18-1072](https://aclanthology.org/P18-1072.pdf)

Artetxe et al. 2017, [SEED-25] and numerals. READ (body).
- 25 pairs: EN–IT 37.27, EN–DE 39.60, EN–FI 28.16. Numerals only: 39.40 / 40.27 / 26.47.
- These are within about 1–2 points of a 5,000-pair seed (39.67 / 40.87 / 28.72).
- Corpora are billions of words per side.
- Source: [P17-1042](https://aclanthology.org/P17-1042.pdf)

Vulić et al. 2019, [SEED-500/1k]. READ (body).
- Self-learning seeded with 500–1,000 pairs was never unsuccessful across 210 pairs. Fully unsupervised failed on 87/210.
- Source: [D19-1449](https://aclanthology.org/D19-1449.pdf)

Marchisio et al. 2020. READ (body).
- At about 100–300M tokens per side, success depends on domain match, not size.
- The Ru–En News condition (about 2–3× less data than UN) scored worse than UN despite a better match to the test domain.
- Source: [arXiv:2004.05516](https://arxiv.org/abs/2004.05516)

vec2vec (sentence-embedding spaces, §5) data curve, Table 7. READ (part).
- gte→gtr top-1 matching accuracy among 8,192 candidates, by number of unpaired training embeddings:

| Unpaired embeddings | Top-1 | Mean rank |
|---|---|---|
| 10k | 0.01 | 1462 |
| 50k | 0.81 | — |
| 100k | 0.85 | — |
| 500k | 0.92 | — |
| 1M | 0.92 | — |

- This is a sharp threshold between 10k and 50k.
- Source: [arXiv:2505.12540](https://arxiv.org/abs/2505.12540)

### Inferences
- A rough prior for the reader's decipherment curve on the "embedding + mapping" route:
  - collapse below about 10^5 sentences (or about 10^6 tokens);
  - unreliable, bimodal success around 10^5–10^6;
  - reliable on frequent vocabulary around 10^6–10^7 sentences, if domains match.
- These thresholds come from natural pairs. For a constructed language translated from English, domain and topic match can be made perfect, which removes the largest failure factor in Marchisio and Kim. If the English comparison corpus is a different sample of the same source, thresholds should shift downward.
- Anchors: the literature suggests the order of magnitude that rescues a failing alignment is **25 pairs**, or the roughly 10^2 numeral types present. That holds when the spaces are reasonably isomorphic and large; at small corpora even seeded methods degrade (Vulić 2020).
- Proper names are attractive anchors (high-frequency, identical across translation). Søgaard's analysis shows homograph anchors are reliable for the anchored items but do not by themselves guarantee the rest of the mapping.

### Gaps
- Nobody, as far as found, reports BLI or UMT accuracy as a joint function of corpus size **and** number of anchors from 0 to 100 at small corpora. Artetxe 2017 used billions of words; Vulić 2020 used ≥1k seeds.
- No published minimum-corpus threshold exists for [ZERO] BLI on distant pairs. Failures occurred even at 1.7B Finnish words, so the problem there is not size.

---

## 4. Theory: when is translation without parallel data possible, and how much data does it need?

### Takeaway
Goldwasser, Gruber, Kalai & Paradise give the main formal treatment. With a **prior ρ over plausible target texts** and a restricted translator family Θ, maximum-likelihood unsupervised translation has error bounds that fall with:
- the number of samples m,
- the "common ground" α,
- the source language's complexity.

These mirror supervised Occam bounds: error is O(log|Θ| / (α·min(m,|T|))). Two caveats:
- Errors due to symmetric ambiguities do not vanish with more data.
- Identifiability results from other fields formalise the same point: an alignment is recoverable only up to the automorphism group of the relational geometry, so more data cannot break an exact symmetry.

### Cited Findings

Goldwasser, Gruber, Kalai, Paradise, "A Theory of Unsupervised Translation Motivated by Understanding Animal Communication". arXiv:2211.11081 (v2 Nov 2023); NeurIPS 2023 (proceedings page found via search). READ (body: §§1–3, App. A–B, J).

Framework:
- Source language: a distribution μ over texts X.
- Prior: ρ over target texts Y, which "captures how plausible a translation y is" (e.g., an LM plus a prompt describing the source domain).
- Translators: a finite family of **1–1** maps fθ: X→Y, with the realisable assumption ⋆∈Θ.
- Error: err(θ) = Pr_{x∼μ}[fθ(x) ≠ f⋆(x)].
- Estimator: MLE = argmin_θ Σᵢ log 1/ρ(fθ(xᵢ)).
- "Realizable prior" assumption: Pr_{x∼μ}[ρ(f⋆(x)) = 0] = 0.

General theorem (Thm A.2):
- If γ ≥ (1/m)·ln(|Θ|/δ), then with probability > 1−δ, L(θ̂) ≤ ε_γ.
- ε_γ is the maximum loss over "γ-plausible ambiguities": translators that put ≤ γ of the true translations outside the prior's support. Swapping left↔right is an example.
- This is the unsupervised analogue of the realisable Occam bound.

Knowledge-graph model (Thm 3.2):
- Source: an Erdős–Rényi graph on r nodes. Target: n nodes with edge density p. Agreement parameter α∈(0,1].
- Translators are node-to-node (compositional) maps, |Θ| = n!/(n−r)!.
- Bound: err(θ̂) ≤ max( (64/(α²pq²r²))·ln(6nr²/δ), (2/(αq))·√((2/m)·ln(6nr/δ)) ). Simplified for p < 0.99: **err = O( log n/(α²·p·r) + (1/α)·√(r·log n / m) )**.
- The first term does **not** decrease with m. Ambiguities, such as repeated triangles, persist at m = ∞ unless the graph is complex enough (average degree d ≫ 1/α²).
- Synthetic test: n = 10, d ≈ 5. Accuracy at m→∞ was 0.10 ± 0.05 for r = 4 source nodes, 0.74 ± 0.08 for r = 7, and 1.00 for r = 10. In other words, "more complex languages can be translated more accurately."

"Common nonsense" model (Thm 3.4):
- τ and ρ are uniform over T ⊆ P after a random α-fraction of texts is removed from both.
- Bound, as best reconstructed from the PDF layout: err(θ̂) ≤ (6/α)·max(1/m, 16/|T|)·ln(6|Θ|/δ). Simplified (verbatim in the paper): **err = O( log|Θ| / (α·min(m,|T|)) )**.
- A matching lower bound (Thm 3.5) holds up to constants: err ≥ log|Θ| / (c₂·α·min(m,|T|)).
- Interpretation: the translator's description length must be about an α-fraction of the language's description length.

Tree model (Thm B.1) and word-for-word translators:
- Bound: err ≤ 16·max(1/m, 4/aⁿ)·ln(6|Θ|/δ), with tree arities a ≤ b and text length n.
- With all translators allowed the bound is vacuous ("no free lunch").
- With word-for-word substitution translators, |Θ| = |W|!, the sample complexity is **m = O(|W| log|W|)**, and the minimum text length is n = O(log N), logarithmic in vocabulary size.

Stated limitations: all bounds are information-theoretic. MLE over Θ may be computationally intractable. The models are "not intended to accurately capture natural language."

Source: [arXiv:2211.11081](https://arxiv.org/abs/2211.11081); [NeurIPS 2023 proceedings](https://papers.neurips.cc/paper_files/paper/2023/hash/7571c9d44179c7988178593c5b62a9b6-Abstract-Conference.html)

Empirical follow-up by overlapping authors: Levy, Paradise, Carmeli, Meir, Goldwasser, Belinkov, "Unsupervised Translation of Emergent Communication", AAAI 2025, arXiv:2502.07552. READ (part: Tables 1–2). [PRETRAINED].
- Setup: UNMT from agents' emergent-communication messages into English MSCOCO captions, using an XLM pretrained on English, then fine-tuned on both monolingual corpora.
- BLEU (max over 5 reference captions):

| Game | BLEU |
|---|---|
| Inter-category | 9.21 |
| Category | 7.41 |
| Random | 6.85 |
| Supercategory | 6.08 |
| Random-agent "language" baseline | 0.071 |
| Chinese→English captions (calibration, ~30K images) | 5.65 |

- Higher task complexity and semantic diversity produced more translatable emergent communication.
- Source: [arXiv:2502.07552](https://arxiv.org/abs/2502.07552)

Identifiability and symmetry:

Xu & Kanan, "More Data Cannot Break a Symmetry: Identifiability by Design", arXiv:2608.27651 (Aug 2026). READ (part: §1–2).
- Definition: Aut(D) = {σ∈S_N : D_{σ(i)σ(j)} = D_ij}.
- **Theorem 2**: for a Gromov–Wasserstein-type objective L, L(π∘σ) = L(π) for all σ∈Aut(D₁). The correspondence is identifiable "at best up to an orbit of Aut(D₁), irrespective of sample size or optimiser."
- Example: nine equally spaced hues give Aut ⊇ D₉. Catastrophic alignment failures fell from 75% to 2% when stimuli were chosen to break symmetry.
- Source: [arXiv:2608.27651](https://arxiv.org/abs/2608.27651)

Other identifiability items:
- Demetci et al. (2024) are cited in that paper for showing that isometric ties make GW solutions non-unique. NOT OPENED.
- A NeurIPS 2026 "identifiable alignment of unpaired representations" (Neural Gromov–Monge) work claims the GW optimum is unique iff the data distribution breaks every symmetry of the data manifold. SNIPPET ONLY, unverified: [GitHub repo](https://github.com/mustass/identifiable-alignment); aggregator page citing arXiv 2611.11460: [link](https://agihunt.info/papers/2611.11460).

Alvarez-Melis & Jaakkola, "Gromov-Wasserstein Alignment of Word Embedding Spaces", EMNLP 2018, arXiv:1809.00013. SNIPPET ONLY.
- Aligns by relational (intra-space distance) structure, without an orthogonal-map assumption.
- Source: [arXiv:1809.00013](https://arxiv.org/abs/1809.00013)

Classical decipherment as unsupervised translation, NOT OPENED (background; verify):
- Ravi & Knight, "Deciphering Foreign Language", ACL 2011 ([P11-1002](https://aclanthology.org/P11-1002/))
- Snyder, Barzilay, Knight, "A Statistical Model for Lost Language Decipherment", ACL 2010 ([P10-1107](https://aclanthology.org/P10-1107/))
- Luo, Cao, Barzilay, "Neural Decipherment via Minimum-Cost Flow: from Ugaritic to Linear B", ACL 2019 ([arXiv:1906.06718](https://arxiv.org/abs/1906.06718))

### Inferences
- What the theory predicts for the reader:
  1. The translator family must be restricted (compositional or word-level), or the problem is unidentifiable.
  2. Sample complexity scales like log|Θ|/α. For word-for-word substitution that is about |W| log |W| tokens' worth of evidence: for |W| = 10⁴, log₂(10⁴!) ≈ 1.18×10⁵ bits.
  3. A residual error floor persists independent of m. It comes from symmetric or ambiguous structure, e.g., interchangeable words with identical distributional roles such as numerals or colour terms. Only a prior or anchors can remove it.
- The prior ρ is formally load-bearing. MLE scores candidate translations by their plausibility under an English model, which is how the reader's separate English corpus enters. The KG model predicts that a language with more relations per concept (higher degree d) is easier to decipher.
- For **rung 4** (lexicon dividing meanings differently): Goldwasser's translators are 1–1. A many-to-one lexical partition breaks the realisability assumption of all three theorems unless Θ is enlarged to non-1–1 maps (Appendix I.1 extends to lossy translation; not read in detail). The bounds then degrade through larger log|Θ|.
- Anchors act as symmetry breakers. By the Xu & Kanan theorem, if the corpus's relational geometry has a non-trivial automorphism, e.g., interchangeable days of the week, no amount of corpus breaks it. Only anchors or external priors can, which predicts a non-zero error floor that anchors remove.

### Gaps
- No follow-up was found that derives explicit corpus-size thresholds for realistic (non-stylized) language models, or that tests the Goldwasser bounds on natural language pairs.
- Appendix I (lossy, non-1–1 translators) and Appendix H (constructing the prior) were not read in detail.

---

## 5. Aligning representation spaces of independently trained models without paired data (2023–2026)

### Takeaway
Unpaired translation between the sentence-embedding spaces of independently trained text encoders works well (top-1 up to 1.00 among 8,192 candidates). This holds when the encoders embed **the same language and similar data distributions**. It needs about 50k or more unpaired samples and is unstable across architectures. Blind vision–language matching works for about 10–40 concepts but degrades with scale. These results support a "shared structure" view, but they are mostly same-language or same-content settings.

### Cited Findings

Jha, Zhang, Shmatikov, Morris, "Harnessing the Universal Geometry of Embeddings" (vec2vec), arXiv:2505.12540 (2025). READ (part: Tables 2–4, 6–7, App. E).
- Supervision: [ZERO paired], but both spaces embed English Natural Questions text from disjoint sets of 1M 64-token sequences.
- Method: adapters plus a shared latent; adversarial, reconstruction, cycle-consistency and vector-space-preservation losses.
- Results:
  - GTR→GTE cosine 0.87, top-1 0.93, mean rank 2.31 of 8,192.
  - The naive baseline gives top-1 0.00, rank 4081. An optimal-transport baseline gives cosine 0.85 but top-1 0.00.
  - Translation to CLIP is weak: gte→CLIP top-1 0.00, rank 3233.
- Ablation (GTE→GTR): removing vector-space preservation, cycle consistency or the latent GAN each drops top-1 to 0.00.
- Stability: e5→gte, same backbone, converged in 14/15 seeds. e5→gtr, cross-backbone, converged in 3/15.
- Data: 10k unpaired → top-1 0.01; 50k → 0.81; 1M → 0.92.
- The paper claims a "Strong Platonic Representation Hypothesis."
- Source: [arXiv:2505.12540](https://arxiv.org/abs/2505.12540)

Schnaus, Araslanov, Cremers, "It's a (Blind) Match! Towards Vision-Language Correspondence without Parallel Data", arXiv:2503.24129 (CVPR 2025 per poster page). READ (part).
- Setup: matching formulated as a quadratic assignment problem over intra-modality distances of class-mean embeddings; 32 vision and 27 language models.
- At N = 10 classes, DINOv2 reached 80% (CIFAR-10) and 100% (CINIC-10). Accurate matching was found "especially for N < 40." Exact optimisation is infeasible near N ≈ 100 (O(N⁵)).
- Pre-training strategy mattered more than model size.
- Source: [arXiv:2503.24129](https://arxiv.org/abs/2503.24129); [CVPR 2025 poster](https://cvpr.thecvf.com/virtual/2025/poster/34642)

Huh, Cheung, Wang, Isola, "The Platonic Representation Hypothesis", arXiv:2405.07987 (2024). ABSTRACT ONLY.
- Claims representations in different models and modalities converge as models scale. The arXiv page lists no venue, and no numbers were read.
- Source: [arXiv:2405.07987](https://arxiv.org/abs/2405.07987)

Anchor-based latent alignment, NOT OPENED (background; verify): Moschella et al., "Relative representations enable zero-shot latent space communication", ICLR 2023 ([arXiv:2209.15430](https://arxiv.org/abs/2209.15430)). It represents each point by its similarities to a set of shared anchors, which makes it directly relevant to the anchors-as-variable design.

### Inferences
- vec2vec's sharp 10k→50k threshold (top-1 0.01→0.81) is the clearest recent "decipherment curve" for unpaired alignment. It concerns *same-language* encoders, closest to the reader's rung 1.
- The cross-backbone instability (3/15 seeds) echoes the bimodality in cross-lingual BLI. It suggests running many seeds per corpus size.

### Gaps
- No vec2vec-style result was found for embeddings of *different languages* trained on non-parallel corpora, or for models trained from scratch on small corpora.

---

## 6. Large language models on unseen languages, and decoding animal communication

### Takeaway
- No published result was found showing a pretrained LLM translating a genuinely unseen language **from monolingual text alone**, in context.
- Published "unseen-language" LLM work uses grammar books, word lists and parallel exemplars.
- LLM-based "unsupervised MT" relies on the LLM's prior multilingual knowledge.
- Ciphered high-resource languages remained undeciphered by a frontier LLM in context even with step-by-step help.
- Animal-communication projects have characterised the structure of sperm-whale codas but have **not** assigned meanings or translated them.

### Cited Findings

**LLMs and unseen languages**

Tanzer, Suzgun, Visser, Jurafsky, Melas-Kyriazi, "A Benchmark for Learning to Translate a New Language from One Grammar Book" (MTOB), arXiv:2309.16575 (ICLR 2024). READ (part). Supervision: [LLM], grammar book, 2,531-entry bilingual word list, small parallel corpus.
- Kalamang (<200 speakers): best LLM 44.7 chrF (kgv→en) and 45.8 chrF (en→kgv). A human learner from the same materials scored 51.6 and 57.0.
- Source: [arXiv:2309.16575](https://arxiv.org/abs/2309.16575)

Zhang et al., "Teaching Large Language Models an Unseen Language on the Fly" (DiPMT++), Findings ACL 2024, arXiv:2402.19167. SNIPPET ONLY. [LLM + dictionary + parallel examples].
- Lifted GPT-4 from 0 to 16 BLEU on Chinese→Zhuang.
- Adding about 5K of raw monolingual text reportedly made the model "overconfident" and caused fabrication.
- Source: [ACL Anthology 2024.findings-acl.519](https://aclanthology.org/2024.findings-acl.519/)

Bafna, Shim, Plank, Yarowsky, Sirin, "Rashid: A Cipher-Based Framework for Exploring In-Context Language Learning", arXiv:2603.22497 (Mar 2026). READ (part: §1, App. A).
- Setup: reversibly cipher 10 high-resource languages at character level (consonant and vowel classes shuffled separately) to create "truly unseen" languages. In-context learning strategies use lexicons and exemplars.
- Strategies help comprehension (→eng) but are "ineffective for generation (eng→)," and outputs "remain low-quality for both directions."
- In a decipher-then-translate test with GPT-5.1 on 150 inputs, the ciphers were found "secure in the context of our prompting setup."
- Source: [arXiv:2603.22497](https://arxiv.org/abs/2603.22497)

El Mekki & Abdul-Mageed, "Effective Self-Mining of In-Context Examples for Unsupervised Machine Translation with LLMs", Findings NAACL 2025, arXiv:2410.11006. SNIPPET ONLY. [LLM: multilingual Llama-3 8B, BLOOM 7B].
- Uses fewer than 1,000 unlabeled sentences per language. Reported +7 BLEU on average over prior UMT methods.
- Source: [arXiv:2410.11006](https://arxiv.org/abs/2410.11006)

Li, Korhonen, Vulić, "Self-Augmented In-Context Learning for Unsupervised Word Translation", arXiv:2402.10024. SNIPPET ONLY. [LLM].
- Source: [arXiv:2402.10024](https://arxiv.org/abs/2402.10024)

LLM cipher benchmarks:
- CipherBank, arXiv:2504.19093. SNIPPET ONLY. "Most models exhibit a significant decline in decryption performance as text length increases."
- Cryptanalysis benchmark, arXiv:2505.24621. SNIPPET ONLY. LLMs decrypt only obfuscations common in pre-training data and "cannot generalize to arbitrary substitution."
- Sources: [CipherBank](https://arxiv.org/abs/2504.19093); [Benchmarking LLMs for cryptanalysis](https://arxiv.org/abs/2505.24621)

**Animal communication**

Sharma, Gero, Payne, Gruber, Rus, Torralba, Andreas, "Contextual and combinatorial structure in sperm whale vocalisations", Nature Communications 15 (2024), DOI 10.1038/s41467-024-47221-8. SNIPPET ONLY (open access).
- 8,719 codas from the Eastern Caribbean clan. Found context-dependent "rubato" and "ornamentation" combining with rhythm and tempo into a combinatorial coda inventory.
- The function and meaning of codas remain open.
- Source: [Nature Communications](https://www.nature.com/articles/s41467-024-47221-8)

Paradise et al. (incl. Gruber, Gero, Goldwasser), "WhAM: Towards a Translative Model of Sperm Whale Vocalization", NeurIPS 2025, arXiv:2512.02206. ABSTRACT ONLY.
- Fine-tunes VampNet (a music audio-token model) on about 10k codas. Generates synthetic codas from audio prompts; representations classify rhythm, social unit and vowel.
- "Translative" here means audio-to-audio generation, **not semantic translation**. No meaning is assigned.
- Source: [arXiv:2512.02206](https://arxiv.org/abs/2512.02206)

Press coverage (secondary): Berkeley/CETI vowel- and diphthong-like spectral patterns in codas (Nov 2025). The coverage states that CETI "has made no attempt to assign meaning to any of the codas." SNIPPET ONLY.
- Sources: [UC Berkeley](https://ls.berkeley.edu/node/1987); [Sierra Club](https://www.sierraclub.org/sierra/could-ai-help-humanity-understand-whales)

### Inferences
- For the reader's design, an LLM baseline is never [ZERO]. It brings an English prior, which in Goldwasser's terms is exactly ρ, and possibly multilingual knowledge.
- The Rashid results suggest a frontier LLM in-context will not decipher a substitution-encoded language from a prompt's worth of text. That is unsurprising given unicity requirements and a context-limited, non-search procedure.

### Gaps
- No peer-reviewed study was found on LLMs deciphering an unseen language or cipher from large monolingual corpora with no lexicon, e.g., by fine-tuning on the ciphertext corpus.
- The NAACL 2025 and DiPMT++ numbers were not verified in the body.

---

## 7. Ciphers of a known language: decipherment results, required lengths, and unicity distance

### Takeaway
Substitution ciphers of English are the extreme "pure re-encoding" rung. Shannon's unicity distance U = H(K)/D gives about **28 letters** for a 26-letter simple substitution. Neural-LM beam search reaches about 0% symbol error at 128–256 characters and about 2–6% at 32 characters. Homophonic ciphers such as Zodiac-408 (54 symbols, 408 characters) are solvable. No unicity-style threshold has been derived for real translation. Goldwasser et al.'s word-substitution tree model, O(|W| log|W|), is the closest analogue.

### Cited Findings

Unicity distance (Shannon 1949). Wikipedia, READ.
- U = H(K)/D, where D is plaintext redundancy per character.
- English: D ≈ log₂26 − 1.5 ≈ 4.7 − 1.5 = **3.2 bits/char**.
- Simple substitution: H(K) = log₂(26!) ≈ 88.4 bits, so U ≈ 88.4/3.2 ≈ **28 characters**.
- Source: [Wikipedia: Unicity distance](https://en.wikipedia.org/wiki/Unicity_distance). Shannon's original "Communication Theory of Secrecy Systems" (1949) was NOT OPENED (DOI 10.1002/j.1538-7305.1949.tb00928.x).

Kambhatla, Mansouri Bigvand, Sarkar, "Decipherment of Substitution Ciphers with Neural Language Models", EMNLP 2018. READ (body). [Known plaintext language; character LM trained on English].
- 1:1 substitution of lowercase Wikipedia text, symbol error rate (SER) at lengths 16 / 32 / 64 / 128 / 256 (from Aldarrab & May's comparison table):
  - Beam+NLM: 26.80 / 5.80 / 0.07 / 0.01 / 0.00%
  - With frequency matching: 31.00 / 2.90 / 0.07 / 0.02 / 0.00%
- At length 64, beam size 100 → 4.14% SER and beam size 100k → 0.07% SER. Search effort matters.
- Homophonic Zodiac-408: 408 characters, 54 symbols, 7.55 observations per symbol, solved.
- Beale Part 2: 763 characters, 180 symbols, 4.23 observations per symbol. Lower error rates reported than prior work.
- Source: [ACL Anthology D18-1102](https://aclanthology.org/D18-1102.pdf)

Aldarrab & May, "Can Sequence-to-Sequence Models Crack Substitution Ciphers?", ACL 2021, arXiv:2012.15229. READ (part: Tables 2–3).
- A Transformer trained end-to-end on synthetic ciphers (about 512M characters) with frequency encoding: SER 20.62 / 1.44 / 0.41 / 0.02 / 0.00% at lengths 16 / 32 / 64 / 128 / 256.
- No-space ciphers handled; 1.88% when spaces had to be generated.
- Source: [arXiv:2012.15229](https://arxiv.org/abs/2012.15229)

### Inferences
- Unicity distance for a **syllabic re-encoding of English** (rung 1), illustrative only:
  - With S syllable symbols and a bijective syllable substitution, H(K) = log₂(S!). For S = 100 that is about 525 bits.
  - If English carries about 1.5 bits per letter and about 3 letters per syllable (≈ 4.5 bits per syllable), D ≈ log₂100 − 4.5 ≈ 2.1 bits per syllable.
  - U ≈ 525/2.1 ≈ **250 syllables**.
  - Rare syllables need multiple occurrences in practice, so the empirical threshold will be several times U. Ciphers at about 2–5 × U (64–128 characters for 26 letters) gave below 1% SER.
- **Word-level substitution** (a lexicon bijection, rung 1 at the word level, or rungs 2–3 with fixed morphology):
  - For |W| = 10⁴, H(K) = log₂(10⁴!) ≈ 1.18×10⁵ bits.
  - If D ≈ 5 bits/word (log₂10⁴ ≈ 13.3 minus about 8 bits/word English entropy, an assumption), U ≈ 2.4×10⁴ word tokens.
  - That is the classical lower bound to pin down the whole frequent vocabulary when the plaintext model is perfect. Zipf's law means tail words remain unidentifiable much longer.
  - This is consistent in order of magnitude with Goldwasser's m = O(|W| log|W|).
- The gap between this information-theoretic bound (about 10⁴–10⁵ tokens) and empirical embedding-based UMT thresholds (about 10⁷–10⁸ tokens) is large. It is a measurable quantity for the reader's experiment.

### Gaps
- No derivation was found of a unicity-like threshold for translation with structural divergence (word order, morphology, lexical partition).
- Shannon's 1949 paper and Ravi & Knight's foreign-language decipherment were not opened.

---

## 8. Evaluation metrics and their pitfalls

### Takeaway
The standard metrics are:
- **BLI**: P@1, P@5 or P@10 (or MRR) against a test dictionary, with CSLS or NN retrieval.
- **Sentence level**: BLEU (SacreBLEU) or chrF.
- **Embedding translation**: top-1 or mean rank.

Known pitfalls:
- Dictionary artifacts: proper names and identical strings inflate P@1, and frequency bins differ.
- Run-to-run bimodality.
- Domain of the test set.
- Unreported use of parallel validation data.
- Weak BLEU–chrF–semantic-metric correlations at low scores.

### Cited Findings

Søgaard et al. 2018. READ.
- P@1 varies by part of speech (en–es nouns 80.94 vs verbs 66.05), by frequency rank, and by homograph status.
- MUSE dictionaries contain many identical proper names. Words whose translation is a homograph scored *lower*.
- Source: [P18-1072](https://aclanthology.org/P18-1072.pdf)

Vulić et al. 2019. READ.
- Used MRR, with "unsuccessful" defined as MRR ≤ 0.01. Built new PanLex test dictionaries for 210 pairs.
- Showed that unfair comparisons, where the supervised baselines lack self-learning, overstated unsupervised methods.
- Source: [D19-1449](https://aclanthology.org/D19-1449.pdf)

Marchisio et al. 2020. READ.
- Single-run reporting hides bimodal failures; they recommend multiple runs.
- BLI accuracy after mapping predicts final BLEU.
- Source: [arXiv:2004.05516](https://arxiv.org/abs/2004.05516)

Lample et al. 2018. READ.
- Hyperparameter tuning on 1,800 parallel sentences (ur–en) and 3,000 (newstest 2013) gives a small amount of supervision, often unreported in later citations.
- Source: [arXiv:1804.07755](https://arxiv.org/abs/1804.07755)

Rashid (2026). READ (part).
- Per-sample chrF correlated only weakly with xCOMET: 0.25 for →eng and −0.28 for eng→.
- Source: [arXiv:2603.22497](https://arxiv.org/abs/2603.22497)

vec2vec. READ (part).
- Cosine similarity can be high (an OT baseline reached 0.85) while top-1 retrieval is 0.00. Cosine alone is misleading; use retrieval rank among many candidates.
- Source: [arXiv:2505.12540](https://arxiv.org/abs/2505.12540)

Levy et al. 2025. READ (part).
- Scored against the max over 5 references. A random-message baseline gives BLEU 0.071, but its BERTScore is 0.543, against about 0.73 for real translations. Semantic metrics have high floors.
- Source: [arXiv:2502.07552](https://arxiv.org/abs/2502.07552)

### Inferences, with a rung-by-rung summary of what the literature predicts

- **Metrics for the reader:** report all of the following.
  - P@1 by frequency bin, computed with anchors removed from the test set.
  - MRR, with the success rate over seeds (e.g., the fraction of runs with P@1 > 0.05).
  - chrF on held-out sentences (chrF suits a syllabic, morphologically rich target better than BLEU).
  - A within-language rank metric for the internal "relational structure" sense.

- **Rung 1, pure re-encoding:**
  - Character or syllable decipherment with an English LM should succeed from hundreds to low thousands of syllables (unicity about 250 syllables for S = 100; neural decipherment about 0% SER at 5–10 × U).
  - Embedding-mapping BLI needs about 10⁶ sentences or more (EN→EN in Vulić 2020, with seed lexicons).
  - vec2vec-style unpaired alignment of same-language spaces needs about 5×10⁴ samples.

- **Rung 2, word order:**
  - Word-level BLI is largely unaffected in principle.
  - Sentence-level UMT and joint MLM alignment degrade strongly without shared subwords (Deshpande: inversion plus transliteration more than 16 XNLI and 42 POS points worse than inversion alone).
  - The Goldwasser KG model treats reordering as a free compositional permutation.

- **Rung 3, morphology:**
  - Expect en–fi/et-type collapse of word-level [ZERO] methods (P@1 about 0 even at 1.7B tokens) unless segmentation restores near-isomorphism or anchors are added.
  - Identical-string or numeral anchors rescued such pairs to about 28–43 P@1.

- **Rung 4, different lexical partition:**
  - Violates the 1–1 or linear assumption of both practice and theory.
  - Expect a persistent error floor not removed by corpus size (Goldwasser KG first term; automorphism theorem).
  - Anchors and a strong English prior are the only levers the literature identifies.

### Gaps
- There are no standard metrics for the "internal decipherment" sense (recovering relational structure without English). The closest proxies are isomorphism measures (EVS, Gromov–Hausdorff, RSIM) and representational-similarity metrics.
- No study reports anchor-count × corpus-size curves, so the reader's experiment would fill a genuine gap.
