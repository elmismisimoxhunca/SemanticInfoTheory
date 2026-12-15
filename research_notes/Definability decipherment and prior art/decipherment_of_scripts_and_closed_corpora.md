# Computational decipherment of scripts and closed corpora (Ugaritic, Linear B, Linear A, Voynich, Indus, khipu) and constructed languages as test beds, 2010–2026

Reading-depth legend, used throughout:
- **[BODY]**: full text read, including the data and results tables.
- **[PARTIAL]**: part of the body read: some sections, the abstract and related work, or the reference list.
- **[ABSTRACT ONLY]**: only the abstract or arXiv API summary read.
- **[SNIPPET]**: search-engine summary only.

Peer-review status is given as **PR** (peer-reviewed venue) or **PREPRINT** (arXiv, Zenodo, SSRN or personal site).

Many 2026 items below are arXiv or Zenodo preprints published within months of this note (December 2026) and have had no time for scholarly reception.

## 1. Automatic decipherment of known cases: what was supplied, corpus sizes, accuracy, and what fails without a related language

### Takeaway
Every successful automatic "decipherment" of a real lost script (Ugaritic, Linear B, Gothic) was supplied with three things:
- a vocabulary or corpus of a known, closely related language;
- a transliteration of the lost script into discrete sign IDs (and, for Linear B, the Ventris phonetic values implicitly through the romanized data);
- usually word segmentation.

The task solved is cognate matching, scored against a known gold lexicon. Accuracy collapses as the known language gets more distant. The ablations show the method fails (0%) without the linguistic priors built into it.

No published method recovers meaning or sound values of a real script with no related known language. The closest is Luo et al. 2021 on Iberian, which only matches personal names already identified via a Latin bilingual inscription, and which finds no clear relative.

### Cited findings

**Snyder, Barzilay & Knight 2010, "A Statistical Model for Lost Language Decipherment"** (PR, ACL 2010). [BODY, partly: intro, assumptions, results]. [ACL P10-1107](https://aclanthology.org/P10-1107/)
- **Inputs:**
  - Ugaritic word types (alphabetic cuneiform, already transliterated);
  - a non-parallel, morphologically analysed Hebrew lexicon;
  - the inventory and frequencies of Hebrew prefixes and suffixes.
- **Explicit assumptions:** the script is alphabetic, and words are separated by a divider.
- **Results:**
  - deduces the correct Hebrew cognate for 60.4% of Ugaritic words that have cognates;
  - the baseline translates 29% of cognates.

**Berg-Kirkpatrick & Klein 2011**, "Simple Effective Decipherment via Combinatorial Optimization" (PR, EMNLP; [D11-1029](https://aclanthology.org/D11-1029/)) and **2013**, "Decipherment with a Million Random Restarts" (PR, EMNLP; [D13-1087](https://aclanthology.org/D13-1087/)). [Titles verified on ACL Anthology; bodies NOT read.]
- The 2011 "Matcher" system reaches 90.4% on the noiseless Ugaritic cognate task, as quoted in Luo et al. 2019, Table 2 (below).

**Luo, Cao & Barzilay 2019**, "Neural Decipherment via Minimum-Cost Flow: from Ugaritic to Linear B" (PR, ACL 2019). [BODY]. arXiv [1906.06718](https://arxiv.org/abs/1906.06718)
- **Data (Table 1):**

| Dataset | Cognates | Tokens (lost/known) | Symbols (lost/known) |
|---|---|---|---|
| UGARITIC | 2,214 | 7,353 / 41,263 | 30 / 23 |
| Linear B | 919 | 919 / 919 | 70 / 28 |
| Linear B/names | 455 | 919 / 455 | 70 / 28 |

- **Linear B data:**
  - Linear B–Greek pairs were extracted from a compiled Linear B lexicon, with uncertain translations removed. The Linear B side is the conventional romanized transliteration, so the phonetic values from Ventris and Chadwick are effectively present in the input.
  - The "names" subset keeps 455 Greek proper nouns (places, gods, personal names). It is designed to simulate the historical use of place names, and about 50% of Linear B words are left unpaired.
- **Results:**

| Task | Score |
|---|---|
| Ugaritic, noisy | 65.9% (vs Bayesian 60.4%) |
| Ugaritic, noiseless | 93.5% (vs Matcher 90.4%) |
| Linear B, noiseless | 84.7% |
| Linear B/names | 67.3% |
| Romance average | 91.6% |

- **Metric:** cognate-identification accuracy against a gold lexicon. This is fully mechanical.
- **Ablation (Table 5, Ugaritic noisy):**
  - removing the monotonic-alignment prior gives 0.0%;
  - removing the residual connection gives 0.0%;
  - removing min-cost flow gives 8.6%.
  - The authors' conclusion: "the utmost importance of injecting prior linguistic knowledge."

**Luo, Hartmann, Barzilay, Cao & Knight 2021**, "Deciphering Undersegmented Ancient Scripts Using Phonetic Prior" (PR, TACL 2021). [BODY]. arXiv [2010.11054](https://arxiv.org/abs/2010.11054)
- **Inputs:**
  - undersegmented lost inscriptions;
  - a known-language vocabulary in IPA, with gold stems.
  - No proximity between the languages is assumed.
- **Data (Table 1):**

| Language | Source | Size | Segmentation |
|---|---|---|---|
| Gothic | Wulfila | 40,518 tokens | unsegmented |
| Ugaritic | Snyder et al. data | 7,353 vocabulary items | segmented |
| Iberian | Hesperia | 3,466 chunks | undersegmented; each chunk may hold several tokens |

- **Known languages used:**
  - for Gothic: Proto-Germanic, Old Norse, Old English;
  - for Ugaritic: Hebrew;
  - for Iberian: Latin personal names, plus Basque and others in the closeness test.
- **Phonological prior, three settings:**
  - *base*: no sound values known;
  - *partial*: the values of k, l, m, n, p, s, t known;
  - *full*: all character mappings known.
- **Metric:** P@10. A prediction counts as correct only if the stem is right and the span starts correctly.
- **Gothic results:**
  - averaged over settings, P@10 is 0.419 / 0.522 / 0.661 (base / partial / full);
  - Gothic with Proto-Germanic reaches 0.820 P@10 even with no phonological knowledge and 0% whitespace;
  - Gothic with Old English at 0% whitespace gives only 0.046 (base).
  - The authors: "choosing a close known language is vital."
- **Iberian results:**
  - P@10 is 60% (base) and 75% (full), only on matching Iberian spans to Latin-recorded personal names. These names are known thanks to the Latin epigraph cited in the paper as "As[coli bronze]".
  - Iberian sound values themselves come from Gómez-Moreno's decipherment, which was based on bilingual coin legends.
  - The language-closeness plot finds no pronounced relative. Basque "somewhat stands out", attributed to similar phonology.
  - Footnote: for true isolates, "whether the predicted segmentations are reliable despite the lack of cognates is beyond our current" scope.

**Knight, Nair, Rathod & Yamada 2006**, "Unsupervised Analysis for Decipherment Problems" (PR, COLING/ACL; [P06-2065](https://aclanthology.org/P06-2065/)). [Title verified; body NOT read.]
- Cited by Snyder et al. as an HMM method for "an unknown script that represents a known spoken language". This is the scenario of an unknown script for a known language.

**Hauer & Kondrak 2016**, "Decoding Anagrammed Texts Written in an Unknown Language and Script" (PR, TACL 4:75–86; [Q16-1006](https://aclanthology.org/Q16-1006/)). [Title verified; body NOT read; summary via Zhang & Sheng 2026.]
- Identified the plaintext language of synthetic ciphers across 380 languages, then proposed Hebrew for the Voynich manuscript. That proposal is not accepted by Voynich specialists (see §4).

**Ravi & Knight 2008** (PR, EMNLP). [NOT read; summary via Zhang & Sheng 2026, arXiv [2610.34499](https://arxiv.org/abs/2610.34499).]
- Cipher-solver accuracy "falls as the ciphertext gets shorter."

**Braović, Krstinić, Štula & Ivanda 2024**, "A Systematic Review of Computational Approaches to Deciphering Bronze Age Aegean and Cypriot Scripts" (PR, *Computational Linguistics* 50(2):725–779; [ACL 2024.cl-2.7](https://aclanthology.org/2024.cl-2.7/)). [PARTIAL: script-description sections read.]
- Reviews the methods above and lists 15 challenges for computational decipherment.

### Inferences
- "Decipherment" in this literature means aligning lost-language words with cognates in a supplied related lexicon. Success is measured as agreement with a gold cognate list produced by the historical human decipherment. No result recovers grammar or meaning de novo.
- The degradation from Proto-Germanic to Old English (0.82 to 0.05 P@10 in the base setting) is the best available quantitative evidence of how fast these methods fail with structural or genetic distance. It suits the reader's "distance from English" axis.
- The Linear B/names experiment (455 proper nouns, 67.3%) is the nearest published analogue of the reader's "anchors as proper names" variable. However, the anchors were supplied with Greek phonetic forms, and the Linear B side was already romanized.
- I found no method that deciphers a real script with no related language, and no method that works from monolingual text alone without a transliteration into sign IDs. For the reader's from-scratch experiment, the relevant prior art is unsupervised machine translation and cipher solving (Ravi & Knight; Aldarrab & May 2021, NOT read) rather than lost-language decipherment.

### Gaps
- I did not open the 2022–2026 neural decipherment successors in the ACL Anthology beyond the citations above. I found none that decipher with no related language.
- Aldarrab & May 2021 and Kambhatla et al. 2018 are known only from the reference list in Zhang & Sheng 2026.
- No exact accuracy-versus-corpus-size curves were extracted. Ravi & Knight 2008 is the place to look.

## 2. Corpus sizes, thresholds, and anchors

### Takeaway
Linear A (about 7,400 signs on about 1,400 documents), Cypro-Minoan (under 4,000 signs, about 250 inscriptions) and the Indus corpus (about 11,000 sign tokens in about 1,900 deduplicated inscriptions) are each roughly an order of magnitude smaller in running text than the Voynich manuscript (about 37,500 word tokens). Pylos and Knossos Linear B together run to about 5,000+ tablets.

The only formal threshold concept is Shannon's unicity distance. It applies to ciphers of a known language, not unknown languages. No published, validated minimum-corpus-size threshold for decipherment of an unknown language exists.

### Cited findings

**Corpus sizes**

| Script | Size (unit) | Source |
|---|---|---|
| Linear A | 7,362–7,396 signs on 1,370 documents; 97 unique signs, 64 carried into Linear B; mean word length 3.3 signs | [Braović et al. 2024](https://aclanthology.org/2024.cl-2.7/), citing Schoep 2002, Tan 2022, Fuls 2015 [PARTIAL] |
| Linear A (other count) | about 7,150 signs on 1,427 artefacts | [Nepal & Perono Cacciafoco 2024, DOI 10.3390/info15020073](https://www.mdpi.com/2078-2489/15/2/73) [PARTIAL] |
| Cypro-Minoan | nearly 250 inscriptions; under 4,000 syllabograms; about 100 signs (Olivier's list: 96 syllabic signs) | [Braović et al. 2024](https://aclanthology.org/2024.cl-2.7/), citing Valério 2016 |
| Cypriot syllabary (deciphered) | about 880 inscriptions; 54–55 signs | Braović et al. 2024 |
| Phaistos Disc | 241 sign tokens; 45 sign types | Braović et al. 2024, citing Reczko 2009 |
| Cretan Hieroglyphic | 96 syllabograms | Braović et al. 2024 |
| Arkalochori axe | 15 signs | Braović et al. 2024 |
| Malia altar stone | 16 signs | Braović et al. 2024 |
| Linear B, Knossos | about 4,158 tablets (about 5,500 fragments) | [Wikipedia "Linear B"](https://en.wikipedia.org/wiki/Linear_B), citing Melena & Firth 2019 [secondary] |
| Linear B, Pylos | about 1,026 tablets | Wikipedia, citing Montecchi 2020 |
| Linear B, Thebes | 368 documents | Wikipedia |
| Linear B, total | "some 6,058 known inscriptions" | Wikipedia |
| Linear B scribal hands | 66 at Knossos, 45 at Pylos | Wikipedia |
| Indus | about 4,000 inscriptions, about 400 signs | [Rao et al. 2010 reply, CL 36(4)](https://aclanthology.org/J10-4016/) [SNIPPET] |
| Indus (Mahadevan concordance) | about 7,000 tokens, about 400 types | same [SNIPPET] |
| Indus (ICIT digitization) | 1,916 deduplicated inscriptions (from 2,511), 11,110 sign tokens, 584 sign types; mean length 4.4 signs | [Nair 2026, arXiv 2604.17828](https://arxiv.org/abs/2604.17828) (PREPRINT) [ABSTRACT ONLY] |
| Proto-Elamite | about 1,600 texts, about 10,000 lines / sign entries; over half the corpus is numeral notation | [CDLB 2002:1](https://pure.mpg.de/pubman/item/item_2276671_2/component/file_2306763/cdlb2002_001.pdf); [Englund 2004](https://cdli.earth/files-up/publications/englund2004c.pdf); [SFU thesis 2023](https://summit.sfu.ca/_flysystem/fedora/2023-12/etd22782.pdf) [SNIPPET] |
| Rongorongo | 26 texts (24 accepted by Barthel); "over 15,000" glyphs; largest text about 2,320 or 2,920 glyphs (the article is internally inconsistent); Barthel's 600 codes reduced to about 120 basic signs (evidence unpublished) | [Wikipedia "Rongorongo"](https://en.wikipedia.org/wiki/Rongorongo) [PARTIAL, secondary] |
| Voynich (ZL v3b, EVA) | 37,554 tokens | [Zhang & Sheng 2026](https://arxiv.org/abs/2610.34499) [PARTIAL] |
| Voynich (IT v2a) | 36,736 tokens | same |
| Voynich (prose figure) | "some 38,000 words"; 104 folios in 18 quires | Zhang & Sheng 2026; [Montemurro & Zanette 2013](https://doi.org/10.1371/journal.pone.0066344) |

Unicity distance:
- Defined as the ciphertext length beyond which a unique meaningful decryption is expected. For English simple substitution it is about 28–30 characters ([Wikipedia: Unicity distance](https://en.wikipedia.org/wiki/Unicity_distance) [SNIPPET]).
- A 2024 preprint argues the classical formula does not describe the observed transition and estimates it empirically ([arXiv 2410.14816](https://arxiv.org/abs/2410.14816), PREPRINT [SNIPPET]).
- Zodiac 340 case: the solvers used a von zur Gathen unicity estimate (≤152 characters) to argue a 340-character solution was unique ([Oranchak, Blake & Van Eycke 2024, arXiv 2403.17350](https://arxiv.org/abs/2403.17350) [ABSTRACT ONLY for the paper; the unicity figure is from a SNIPPET]).

Anchors in the historical decipherments:
- Ventris proposed that frequently recurring headings on Knossos tablets were place names ([Wikipedia: Linear B](https://en.wikipedia.org/wiki/Linear_B) [secondary]).
- Bennett's 1951 Pylos edition and Kober's analysis of inflected forms preceded the 1 July 1952 announcement (same source).
- Luo et al. 2019 explicitly simulated this with the 455-proper-noun subset.
- Iberian sound values come from bilingual coin legends, and Iberian personal names from a Latin epigraph ([Luo et al. 2021](https://arxiv.org/abs/2010.11054) [BODY]).

### Inferences
- Linear A and Linear B share about 64 signs, so Linear A has "phonetic anchors" via Linear B. But its total text is about 7,400 signs. Rough comparison: the Knossos and Pylos tablets alone outnumber Linear A documents several-fold.
- Unicity distance is computable only once the plaintext language's redundancy is known. For the reader's synthetic experiment it gives a lower bound under the assumption of a known target language; for an unknown language it is undefined.

### Gaps
- No verified figure for the size of the Linear B corpus available to Ventris in 1952 (Bennett's Pylos publication and *Scripta Minoa* II). Wikipedia does not give it; Chadwick's *The Decipherment of Linear B* would.
- No sourced counts found for Etruscan, Meroitic or Cypro-Minoan word counts.
- No peer-reviewed "minimum corpus for decipherment" rule of thumb was located. Claims that circulate in popular literature, such as "a decipherment needs N thousand signs", were not found in a citable primary source.

## 3. Linear A: computational and statistical work through 2026

### Takeaway
Settled:
- the sign inventory and its partial overlap with Linear B (about 64 of 97 syllabograms);
- the administrative character of most documents;
- the usefulness of Linear B values as provisional readings. Packard's 1974 statistical test for carrying over values is reproduced in a 2026 replication, but that is a preprint.

Unsettled:
- the language and its affiliation (Semitic, Luwian/Anatolian, Uralic, Indo-European and others have all been proposed);
- whether any computational method can extract more.

The 2026 audit preprint argues the corpus is about two orders of magnitude too small to estimate conditional entropy.

### Cited findings
- **Braović et al. 2024 (PR):** Linear A is a logosyllabary (c. 1750–1450 BCE), and the language is unknown. Proposed affiliations include Hittite, Luwian, Lycian, Sanskrit, Greek, Semitic, Carian, Basque (quoting Duhoux 1990), and Uralic (Revesz 2016, 2020). Schoep 2002 judges Semitic and Lycian the "best-founded". [PARTIAL] [ACL 2024.cl-2.7](https://aclanthology.org/2024.cl-2.7/)
- **Nepal & Perono Cacciafoco 2024**, "Minoan Cryptanalysis" (PR, MDPI *Information* 15(2):73, DOI [10.3390/info15020073](https://doi.org/10.3390/info15020073)). [PARTIAL via fetch]
  - Uses GORILA signs A001–A371 and avoids Linear B values by comparing sign shapes with the Cypriot syllabary and Carian (13 features). This gave 43 sign matches.
  - Consonant-skeleton comparison with Egyptian, Luwian, Hittite, Proto-Celtic and Uralic gives sparse matches, "insufficient to yield conclusive evidence of any connection." Similar match rates across languages suggest coincidence.
  - Manual filtering is admitted, so human interpretation is in the loop.
- **Tsirkas 2026**, "Auditing the Unread: A Corpus Validation Software Framework for Undeciphered Scripts, with a Demonstration on Linear A" (PREPRINT, Zenodo, DOI [10.5281/zenodo.22535237](https://doi.org/10.5281/zenodo.22535237)). [SNIPPET via aggregator page [scholarbro](https://scholarbro.com/p/82337-auditing-the-unread-a-corpus-validation-software-framework-for-undec); Zenodo record NOT opened.]
  - **Sources:** compares GORILA, Younger's transcription and SigLA, and reports a systematic AB21/AB22 (sheep/goat) inversion in 14 documents of one digital corpus.
  - **Packard (1974) replication**, with 4,000 permutations against Packard's 9:
    - weak evidence 1.55:1, p = 0.17;
    - strong evidence 4.74:1, z = +4.34, p = 0.002.
  - **Insufficiency:**
    - minimal pairs fall below chance (z = −1.63);
    - conditional entropy is "inestimable", with the corpus falling "short by two orders of magnitude";
    - vowel harmony with effect ≥0.10 is excluded by power analysis.
  - **Positive result:** affixation exceeds chance (z = +5.91 administrative; +6.74 religious).
- **SigLA** (Salgarella & Castellan), an open palaeographic database.
  - Covers administrative tablets from the main Cretan sites, with all inscriptions planned. One press account says about 300 standard signs from about 400 inscriptions, with over 3,000 sign occurrences searchable.
  - Related paper DOI [10.36824/2020-graf-salg](https://doi.org/10.36824/2020-graf-salg); site [sigla.phis.me](https://sigla.phis.me/paper.html). [SNIPPET]
- **Corazza, Tamburini, Valério & Ferrara 2022**, "Unsupervised deep learning supports reclassification of Bronze age cypriot writing system" (PR, PLOS ONE, DOI [10.1371/journal.pone.0269544](https://doi.org/10.1371/journal.pone.0269544); [PMC9282481](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9282481/)). [SNIPPET]
  - Unsupervised neural sign clustering on Cypro-Minoan, validated on the deciphered Cypriot syllabary as ground truth.
  - Argues the CM1/CM2/CM3 split is one script. This is a sign-inventory result, not a reading.
- **Corazza et al. 2022**, "Contextual Unsupervised Clustering of Signs for Ancient Writing Systems" (PR, LT4HALA). [ACL 2022.lt4hala-1.12](https://aclanthology.org/2022.lt4hala-1.12/) [title verified only]
- **Press and online claims:** a Hacker News thread on an "AI engineer" claiming to have cracked Linear A ([HN](https://news.ycombinator.com/item?id=48600107)) [SNIPPET]. Not peer-reviewed; commenters dispute the sound-value assumption. Treat as unsupported.

### Inferences
- On the reader's feasibility question, the only quantitative estimate found (Tsirkas, preprint) puts Linear A below the threshold for estimating second-order sign statistics, while still detecting morphology-like affixation. This is a falsifiable benchmark for the reader's synthetic curve: do learners fail at about 7k signs in a syllabary of about 90 signs?

### Gaps
- I did not read GORILA (print, Godart & Olivier 1976–85) or *Kadmos*/*Minos* articles. Salgarella's 2020 monograph (*Aegean Linear Script(s)*, CUP) was also not read.
- No machine-learning study of Linear A language affiliation that passed peer review in a linguistics venue was found beyond Nepal & Perono Cacciafoco.

## 4. Voynich: is the text linguistic, enciphered, or generated? Transcription sensitivity and controls

### Takeaway
Through 2026 the field has moved from "statistics resemble language" (2013–2021) to calibrated tests against generators, human gibberish and ciphers (2022–2026). Findings, by evidence level:

| Finding | Evidence level |
|---|---|
| Low conditional character entropy holds across transcription systems | robust (Lindemann & Bowern 2020) |
| Human gibberish reproduces most word-level statistics | Gaskell & Bowern 2022 |
| Some ciphers (bigraphs, nulls, the Naibbe cipher) also reproduce low entropy | Bowern & Gaskell 2022; Greshko 2025 |
| Section, scribe and topic structure exists | Montemurro & Zanette 2013; Sterneck et al. 2021 |
| 2026 calibrated preprints find a cross-word-boundary glyph link that no generator reproduces, yet no solver finds plaintext | preprints |

No claimed decipherment has scholarly acceptance.

### Cited findings

**Peer-reviewed or workshop items**

Montemurro & Zanette 2013, PLOS ONE 8(6):e66344, DOI [10.1371/journal.pone.0066344](https://doi.org/10.1371/journal.pone.0066344) (PR). [PARTIAL]
- EVA transcription.
- Word-distribution information peaks slightly above English and below Chinese, at a scale comparable to real texts.
- Extracts section-specific keywords. Compared against shuffled text, English, Latin, Chinese and yeast DNA truncated to the same length.

Amancio et al. 2013, "Probing the statistical properties of unknown texts: Application to the Voynich manuscript", PLOS ONE 8(7):e67310 (PR). [NOT read; citation via Zhang & Sheng 2026]

Lindemann & Bowern 2020, arXiv [2010.14697](https://arxiv.org/abs/2010.14697) (PREPRINT). [ABSTRACT ONLY]
- Builds a Voynich corpus partitioned by Currier language, hand and transcription system, plus 294 Wikipedia language samples and 18 historical texts.
- "Substantial manipulations of glyph composition are not sufficient to align conditional entropy"; the predictability "is not attributable to a particular script or transcription system, underlying language, or substitution cipher."
- This is the key transcription-sensitivity result.

Bowern & Lindemann 2021, "The Linguistics of the Voynich Manuscript", *Annual Review of Linguistics* 7:285–308, DOI [10.1146/annurev-linguistics-011619-030613](https://doi.org/10.1146/annurev-linguistics-011619-030613) (PR, paywalled). [NOT read; a Yale alumni copy exists at [this PDF](https://alumniacademy.yale.edu/sites/default/files/2021-07/The%20Linguistics%20of%20the%20Voynich%20Manuscript.pdf), not opened.]
- Per search snippet, the authors were not persuaded by the gibberish arguments.

Sterneck, Polish & Bowern 2021, "Topic Modeling in the Voynich Manuscript", arXiv [2107.02858](https://arxiv.org/abs/2107.02858) (PREPRINT). [ABSTRACT ONLY]
- LDA, LSA and NMF page clusters match "a conjunction of scribe and subject matter."

Gaskell & Bowern 2022, "Gibberish after all? Voynichese is statistically similar to human-produced samples of meaningless text", VOY2022, CEUR-WS 3313 paper 4 ([PDF](https://ceur-ws.org/Vol-3313/paper4.pdf)) (workshop, reviewed). [BODY]
- **Samples:** 42 volunteers (39 Yale undergraduates and 3 public) wrote gibberish in lowercase Latin letters.
- **Comparison corpus:** 75 meaningful texts (about 5.6 [unit truncated in extraction]).
- **Voynich input:** five VMS versions:
  - Glen Claston's v101 (minimally decomposed);
  - Takahashi EVA Full and EVA Basic (maximally decomposed);
  - Currier A and B subsets, from Stolfi's interlinear v16e6.
- **Method:**
  - statistics on random 200-word excerpts;
  - metrics include compression, second-order conditional character entropy, repeated and tripled characters and words, positional biases, word-length autocorrelation, and Zipf fit;
  - random-forest classifier.
- **Results:**
  - all five VMS transcriptions are classified as closer to gibberish (score <0.5);
  - gibberish shows lower information, more repetition, positive word-length autocorrelation, and weaker Zipf fit, mostly as the VMS does;
  - the one VMS metric gibberish could not replicate was its unusually low entropy (§ discussion).
- **Stated limitation:** samples are too short to test page and quire structure.

Bowern & Gaskell 2022, "Enciphered after all? Word-level text metrics are compatible with some types of encipherment", CEUR-WS 3313 paper 6 ([PDF](https://ceur-ws.org/Vol-3313/paper6.pdf)). [PARTIAL]
- Tests 22 manipulations on historical and modern texts.
- Bigraph encodings bring Latin's conditional entropy to Voynich levels, and nulls raise word predictability.
- Conclusion: low predictability is "not conclusive evidence" of gibberish.

Matlach, Janečková & Dostál 2022, PLOS ONE 17(1):e0260948 (PR). [NOT read; via Zhang & Sheng]
- Some glyphs may be ligatures, shrinking the alphabet. This bears on transcription choice.

Timm & Schinner 2020, "A possible generating algorithm of the Voynich manuscript", *Cryptologia* 44(1):1–19 (PR, paywalled). [NOT read]
- Self-citation generator, Timm 2019, Zenodo [10.5281/zenodo.2531632](https://doi.org/10.5281/zenodo.2531632).
- DOI for the paper not confirmed in my sources; check Cryptologia 44(1).

Related Cryptologia papers [all NOT read; citations from Zhang & Sheng 2026 references]:
- Timm & Schinner 2024, "Discussion of text creation hypotheses", *Cryptologia* 48(4):305–322, DOI [10.1080/01611194.2023.2225716](https://doi.org/10.1080/01611194.2023.2225716) (PR, paywalled).
- Timm 2026, *Cryptologia*, DOI [10.1080/01611194.2026.2693462](https://doi.org/10.1080/01611194.2026.2693462) (PR, paywalled).
- Rugg 2004, *Cryptologia* 28(1):31–46 (table-and-grille).
- Rugg & Taylor 2017, *Cryptologia* 41(3):247–268.
- Schinner 2007, *Cryptologia* 31(2):95–107.
- Smith & Ponzi 2019, *Cryptologia* 43(6):466–485 (glyph combinations across word breaks).

Greshko 2025, "The Naibbe cipher", *Cryptologia*, DOI [10.1080/01611194.2025.2566408](https://doi.org/10.1080/01611194.2025.2566408) (PR, paywalled). [NOT read; summary via Zhang & Sheng]
- Card-and-dice verbose homophonic cipher encrypting Latin and Italian into Voynich-like words.
- Matches many Currier B statistics, but not the vocabulary or line effects.

Steckley & Steckley 2024, "Subtle signs of scribal intent", HistoCrypt 2024, arXiv [2404.13069](https://arxiv.org/abs/2404.13069). [SNIPPET]
- Word lengths depend on drawings and line position.

**2025–2026 preprints (no scholarly reception yet)**

Zhang & Sheng 2026, "Can Statistics Tell Whether an Undeciphered Text Is Language? Calibrated Tests on the Voynich Manuscript", arXiv [2610.34499](https://arxiv.org/abs/2610.34499) v2, 4 Nov 2026 (PREPRINT). [PARTIAL: abstract, related work, data, references]
- **Inputs:** ZL v3b (Zandbergen–Landini) for fitting; IT v2a (Landini–Stolfi interlinear) as a check. Both are EVA.
- **Method:** copying programs and ciphers are fitted with an equal search budget (ABC-style) and checked on held-out statistics.
- **Results:**
  - Timm–Schinner copying beats any one-key cipher;
  - two-key ciphers and word-class ciphers tie with it;
  - in 28 texts in 16 languages, word pairs keep sharing lines, and the VMS shows half the strength of the weakest language;
  - solvers validated on enciphered controls find nothing under letter ciphers, word codes or syllable codes;
  - a two-key nomenclator is excluded except for Arabic and Hebrew plaintext;
  - planted 500-letter messages were all caught (abstract: "a short message could still hide").
- Calibrated on these controls, conditional entropy, the entropy classifier, repetition and Yule's K "cannot tell copying from language."
- This is the most methodologically relevant model for the reader's "all measurement mechanical" stance.

Rozanova & Temerev 2026, "A Glyph Is Not a Letter, a Token Is Not a Word, a Space Is Not a Space", arXiv [2608.17096](https://arxiv.org/abs/2608.17096) (PREPRINT). [ABSTRACT ONLY]
- Uses ZL, with prose, cipher and pseudo-text controls.
- Glyph conditional entropy is 2.7 bits vs about 3.5 for Latin, Italian and English.
- Token identity predicts the next token by under 1% of token entropy, below all controls (2–10%).
- Token-edge glyphs share 0.2 bits of mutual information.
- Uncertain spaces behave like word-internal junctures (AUC 0.905 from image coordinates).
- Their BPE-plus-class substitution attack recovers 74–93% of the key on synthetic Latin ciphers and finds nothing in the VMS (per Zhang & Sheng).

Parisel 2025, "Directionality of the Voynich Script", arXiv [2509.10573](https://arxiv.org/abs/2509.10573) (PREPRINT). [SNIPPET]
- Right-to-left perplexity advantage on RF1b-e EVA.

Parisel 2026a, arXiv [2604.19762](https://arxiv.org/abs/2604.19762) (PREPRINT). [ABSTRACT ONLY]
- Neither slot generators nor Rugg grilles reproduce four signatures jointly.
- Cross-boundary link of 0.230 bits vs 0.054–0.173 in natural languages (per Zhang & Sheng).

Parisel 2026b, "A Quantitative Confirmation of the Currier Language Distinction", arXiv [2604.25979](https://arxiv.org/abs/2604.25979) (PREPRINT). [ABSTRACT ONLY]
- Unsupervised Beta-Binomial mixture recovers A/B (89% held-out).
- The A/B split reduces largely to a per-folio "switch" on the vowel after ch/sh (195/197 folios assigned).

Schwartz 2026, "How the Voynich manuscript was written" (PREPRINT, personal site, cited by Zhang & Sheng; NOT opened).
- 130 reading hypotheses in 18 languages.
- The Timm generator fails all 7,030 trials.
- A keyless "word reuse and coinage" procedure violates only 2–3 of 22 statistics.

Turenne 2026, arXiv [2609.20835](https://arxiv.org/abs/2609.20835) (PREPRINT). [ABSTRACT ONLY]
- Position-dependent grammars and LLM image–text alignment.
- Reads the VMS as a "pastiche" imitating language and herbals.
- An LLM-era analysis with human interpretation in the loop (plant identification).

Other items cited by Zhang & Sheng (NOT read):
- Layfield & Davis 2026, LSA, *Digital Humanities Quarterly* 20(1) (PR).
- Davis 2020, five scribal hands, *Manuscript Studies* 5(1) (PR).

**Claimed decipherments:** e.g. Zenodo "EVA–Romance lexicon" ([record](https://zenodo.org/records/17070155)). Self-published, with no scholarly uptake. [SNIPPET]

### Inferences
- Transcription sensitivity:
  - Low conditional entropy survives EVA, v101 and Currier and recomposition of glyphs (Lindemann & Bowern 2020).
  - The gibberish classifier result held for all five transcriptions (Gaskell & Bowern 2022).
  - Unit-level conclusions (what is a glyph, a word, a space) are not robust (Rozanova & Temerev 2026; Matlach et al. 2022).
  - So conclusions about character-level predictability look stable across alphabets. Conclusions about word-level structure depend on spacing decisions.
- Controls used so far: human gibberish (Gaskell & Bowern), 22 cipher manipulations (Bowern & Gaskell), Naibbe, the Timm generator, Rugg grilles, multi-language prose, and planted messages.
- No Voynich study found used a constructed language as a control. Raghavendra 2026's SIGIL (§5) is a constructed non-phonetic system used against Indus statistics.

### Gaps
- Cryptologia items are paywalled and were not read. The DOIs above let the reader fetch them; for Timm & Schinner 2020 I lack a confirmed DOI.
- Reddy & Knight 2011 ("What we know about the Voynich manuscript", ACL LaTeCH workshop) was not opened.
- voynich.nu was not used for bibliography beyond a snippet.

## 5. Khipu, Indus and other non-glottographic or uncertain systems

### Takeaway
Khipu computational work is largely numerical: arithmetic sum relations ("Ascher relations") checked against the Open Khipu Repository (OKR), whose cord values, sums and positions are mechanically verifiable anchors independent of interpretation.

"Narrative" khipu readings rest on colour, knot-direction and attachment patterns with only partial statistical support. 2026 preprints dispute whether clustering finds real structure.

For the Indus script, conditional entropy is not specific to language. This was Sproat's critique, and 2026 preprints confirm it constructively with synthetic non-linguistic systems.

### Cited findings

**Khipu**
- **"How can data science contribute to understanding the khipu code"** ([*Latin American Antiquity*, Cambridge](https://core-prod.cambridgecore.org/core/services/aop-cambridge-core/content/view/E2D0E68A0515F3F9582A23C63693F4CE/S1045663524000051a.pdf/how-can-data-science-contribute-to-understanding-the-khipu-code.pdf), PR, 2024). [SNIPPET]
  - 650 khipus from the OKR, "the largest yet."
  - Ascher formulae characterise at least 74% of khipus.
  - Proposes white pendant cords as sum-cluster boundary markers.
  - Says narrative-element readings find some statistical support (Clindaniel 2019).
  - Author names were not confirmed in my results.
- **OKR datasets:** Zenodo [records/5037552](https://zenodo.org/records/5037552), [records/18025748](https://zenodo.org/records/18025748). [SNIPPET]
- **Contreras 2026**, arXiv [2607.00185](https://arxiv.org/abs/2607.00185) and [2610.38580](https://arxiv.org/pdf/2610.38580) (PREPRINTS, independent researcher). [SNIPPET]
  - A 619-khipu OKR snapshot.
  - Generic clustering does not separate the 650-khipu sample from null models.

**Indus**
- **Rao et al. 2009** (*Science*) found Indus conditional entropy within the natural-language range ([PDF](https://homes.cs.washington.edu/~rao/ScienceIndus.pdf)) [SNIPPET].
- **Sproat 2010** (*Computational Linguistics* 36(3), [J10-3012](https://aclanthology.org/J10-3012/)) argued that this does not discriminate language when proper non-linguistic controls are used.
- **Rao et al. reply** ([J10-4016](https://aclanthology.org/J10-4016/)) [SNIPPET].
- **Nair 2026**, arXiv [2604.17828](https://arxiv.org/abs/2604.17828) (PREPRINT). [ABSTRACT ONLY]
  - Synthetic heraldic and administrative baselines.
  - Indus is intermediate and matches neither.
- **Raghavendra 2026**, "On the Non-Specificity of Statistical Measures Used in Script Decipherment", arXiv [2608.02999](https://arxiv.org/abs/2608.02999) (PREPRINT). [ABSTRACT ONLY]
  - SIGIL is a constructed emblem system with a 3,000-text corpus and compositional meanings but no phonology.
  - Across 54 published methods it receives the same category as Indus on every exactly-scored criterion.
  - A decipherment stress test reaches "high dictionary coverage for English, Sanskrit, and Tamil on the same corpus." This shows that coverage does not identify a language.

### Inferences
- Raghavendra's SIGIL is the closest published analogue to the reader's planned experiment: a program-generated artificial corpus with ground-truth meaning, used to calibrate decipherment statistics. Its key lesson is that dictionary coverage by a candidate language is not evidence of decipherment.
- Khipu sums are the only anchors in this section that are fully mechanical and independent of interpretation.

### Gaps
- The Medrano & Urton and Clindaniel narrative-khipu studies were not read.
- No source states any khipu anchor that is independent of interpretation beyond the arithmetic sums.

## 6. Constructed languages and grammar-book benchmarks as test beds

### Takeaway
LLM benchmarks for learning a new language from limited material (MTOB; olympiad sets) show models under human level, and grammar explanations add little beyond the parallel examples. Synthetic and impossible-language probes give contested results on typological learnability.

I found no benchmark that trains from scratch on a relexified or enciphered English corpus to map decipherability against corpus size. The nearest analogues are cipher-solver length curves and the SIGIL calibration.

### Cited findings

**Tanzer et al., MTOB** (PR, ICLR 2024; arXiv [2309.16575](https://arxiv.org/abs/2309.16575)). [PARTIAL]
- **Materials:** Kalamang grammar, 573 pages, 217,388 GPT-3 tokens of plaintext; a bilingual word list of 2,531 entries; a small parallel corpus. Overall under 250K English tokens and under 25K Kalamang tokens.
- **Results:** best LLM 44.7 chrF (kgv→eng) and 45.8 (eng→kgv), vs a human learner from the same materials at 51.6 and 57.0.
- **Metric:** chrF, mechanical.

**Aycock, Stap, Wu, Monz & Sima'an**, "Can LLMs Really Learn to Translate a Low-Resource Language from One Grammar Book?" (PR, ICLR 2025; arXiv [2409.19151](https://arxiv.org/abs/2409.19151)). [PARTIAL]
- Nearly all gains come from the book's parallel examples:
  - explanations add +0.7 chrF++ into Kalamang and −0.3 into English;
  - removing parallel data costs up to 8 points.
- Fine-tuning a small MT model on the parallel data comes within 0.2 chrF++ of Gemini with the book.
- The pattern generalises to Nepali and Guarani.
- Typological feature prompts help grammaticality judgement and glossing.

**Follow-up:** "Testing the Limits of Machine Translation from One Book", arXiv [2508.06665](https://arxiv.org/abs/2508.06665) (PREPRINT). [SNIPPET; not read]

**LingOly** (arXiv [2406.06196](https://arxiv.org/abs/2406.06196); NeurIPS 2024 D&B per my knowledge, not verified here). [SNIPPET]
- 1,133 UKLO problems across 90+ mostly low-resource languages, including Rosetta-stone format.
- Top models struggle on harder problems.

**IOLBench** (arXiv [2501.04249](https://arxiv.org/abs/2501.04249)) [SNIPPET]; **LingBench++** (arXiv [2507.16809](https://arxiv.org/abs/2507.16809)) [SNIPPET].
- "Linguini" and "modeLing" were not surfaced by my searches. Existence not confirmed here.

**Kallini, Papadimitriou, Futrell, Mahowald & Potts 2024**, "Mission: Impossible Language Models" (PR, ACL 2024; arXiv [2401.06416](https://arxiv.org/abs/2401.06416)). [SNIPPET]
- GPT-2 models trained from scratch on synthetic perturbations of English (shuffles, reversals, count-based rules) learn "impossible" variants less well.
- Critiques:
  - "Anything Goes?" crosslinguistic replication, arXiv [2502.18795](https://arxiv.org/abs/2502.18795);
  - "Studies with impossible languages falsify LMs as models of human language", arXiv [2511.11389](https://arxiv.org/abs/2511.11389).
  - Both [SNIPPET]. They report that the possible/impossible distinction is not consistent across languages.

**Hauer & Kondrak 2016** (TACL) used synthetic ciphers of 380 languages to calibrate language identification before applying it to the Voynich manuscript ([Q16-1006](https://aclanthology.org/Q16-1006/)). [NOT read] This is an "encipher a known language to calibrate" precedent.

**Zhang & Sheng 2026** and **Rozanova & Temerev 2026** both encipher Latin and other prose under several cipher types, with miscopying noise, to validate solvers before running them on the VMS (§4).

### Inferences
- The reader's design (corpus size × distance × anchors) has components scattered across these lines of work:
  - Luo et al.: distance, via Proto-Germanic / Old Norse / Old English;
  - Luo 2019: names as anchors;
  - cipher length curves: corpus size;
  - SIGIL and calibrated Voynich tests: synthetic ground truth.
- No single study combines the three axes.

### Gaps
- White & Cotterell 2021 and other typological synthetic-language papers were not retrieved.
- No study was found of relexified English with an invented syllabary trained from scratch.

## 7. Segmentation, syllabaries, and mechanical evaluation

### Takeaway
Segmentation:
- Unsupervised segmentation is solvable jointly with cognate matching when a related lexicon exists (Luo 2021: performance rises with the share of gold whitespace provided).
- Without a lexicon, segmentation of the Voynich text itself is in doubt (Rozanova & Temerev).

Syllabaries:
- An under-specifying syllabary loses information. In Linear B, consonant clusters and final consonants are omitted, and one sign stands for several sounds (e.g. k- for k/g/kh).
- The best computational trace is the higher error on Linear B (84.7%) than on alphabetic tasks. A further sign is that Linear B needed a universal character inventory of 100 vs 50 (Luo 2019).

Evaluation:
- Evaluation is mechanical only where a gold answer exists: cognate lists, P@K, chrF, key-recovery percentage, planted-message recall.
- For undeciphered scripts, human judgement enters in three places: choosing the transcription and sign inventory (GORILA, EVA, v101), choosing candidate languages, and filtering matches (e.g. Nepal & Perono Cacciafoco's manual filtering).

### Cited findings
- Luo et al. 2021, whitespace-ratio results:
  - Gothic–Old Norse P@10 base rises from 0.213 at 0% to 0.435 at 75% whitespace;
  - with Proto-Germanic it stays flat at about 0.75–0.82.
  - [arXiv 2010.11054](https://arxiv.org/abs/2010.11054) [BODY]
- Luo et al. 2019:
  - Linear B uses a 70-symbol lost inventory, and same-consonant signs "look nothing alike" (e.g. k, K and T encode ka, ke and te);
  - universal character inventory of 100 for Linear B vs 50 elsewhere.
  - [arXiv 1906.06718](https://arxiv.org/abs/1906.06718) [BODY]
- Lindemann & Bowern 2020: VMS predictability "may indicate the loss of phonemic distinctions from the underlying language", which is relevant to under-representing scripts. [arXiv 2010.14697](https://arxiv.org/abs/2010.14697) [ABSTRACT ONLY]
- Zhang & Sheng 2026: "we report a test as undecided when its controls cannot be read." Solvers are checked on texts that keep the code but scramble the plaintext. [arXiv 2610.34499](https://arxiv.org/abs/2610.34499) [PARTIAL]

### Inferences
- For the reader's syllabary design, under-specification (merging voicing or dropping codas) is a controllable "distance" knob. Luo 2019 shows it costs accuracy even with full knowledge of the related language.

### Gaps
- Goldwater et al. (Bayesian word segmentation) and other unsupervised segmentation literature were not retrieved in this pass.
- No direct quantitative study was found of how syllabic under-representation affects decipherment accuracy.
