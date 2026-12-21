# Prior-art check in philosophy and cognitive-science venues (2019-2026): (A) self-location as unrecoverable from text, with a symmetry test; (B) the "derivable relational structure" framing and its two-part limit

Third pass, 2026-12-15, updated the same day with a follow-up on the *Inquiry* 2026 cluster (marked "FOLLOW-UP" below). It extends `research_notes/Latent composition and encoding invariance/novelty_prior_art_check.md` (cited below as "the earlier note") and does not repeat its queries.

Reading-status labels used below:
- BODY READ (SELECTIVE): I downloaded the full PDF, converted it to text, and read the abstract plus the passages found by keyword search (indexical, de se, self-locat, centered, isomorph, conceptual/inferential role, convergen, text-bound, and so on), with their surrounding paragraphs. I did not read any of these papers from start to finish.
- ABSTRACT ONLY: I saw only the abstract or metadata (Crossref, arXiv abstract page).
- SNIPPET ONLY: I saw only a search-engine snippet or a citation inside another paper. These are UNVERIFIED.
Page references are PDF page numbers of the file I read unless stated otherwise. Nothing in these notes says either item is novel. Where I report absence, it means only that the queries listed did not find anything.

## Q1. Item A: the closest published work on self-location or indexicality as a limit of text-trained systems, and whether anyone has tested it

### Takeaway
I found no philosophy or cognitive-science paper that argues the item A claim: that self-locating (de se) information cannot be obtained from any body of records by a learner trained only on records. I also found no symmetric-world or duplicate-position experiment with trained models.

The closest published work is Kirkpatrick, Radulescu and Sterken, "Talking with Language Models" (forthcoming in *Inquiry*; arXiv 2610.09064, Oct 2026). It argues that an LLM's "I" gets no semantic value, because generation supplies no context of utterance and "self-reference is not the kind of thing that one can defer to another". The indexical reference therefore cannot be inherited from the human text the model was trained on. This overlaps with item A only in part:
- It is about the output side: whether generated tokens of "I" refer.
- It is not about whether a learner can recover its own position within a described world.
- It is purely conceptual and has no test.

### Cited Findings

**Kirkpatrick, Radulescu and Sterken, "Talking with Language Models".** arXiv 2610.09064 (v1, 6 Oct 2026); the arXiv header says "Forthcoming in Inquiry". Search results also returned an *Inquiry* PDF at DOI 10.1080/0020174X.2026.2745114; I did not open it, so the DOI match is unconfirmed. BODY READ (SELECTIVE: abstract, §3 definition of candidate string, and §4.1 on indexicals, printed pp. 12-14).
- Abstract: "Questions about what 'I' and 'you' refer to in AI exchanges ... all rest on a false presupposition. There is no speaker behind the screen, hence no one to refer to."
- p. 12: "the LLM's generation of text as output supplies no context of utterance". On the speaker parameter, they cite Cappelen and Hawthorne (2026) for the claim that "there is no fact of the matter which entity (e.g., model, deployment, instance, thread, persona) would occupy the agent position."
- p. 14, against the view that meaning is inherited from the training corpus (they cite Cappelen and Dever 2021, Grindrod 2024, Lederman and Mahowald 2024, Mandelkern and Linzen 2024, Koch 2025 and Pepp 2026): "the reference of 'I' is not transmitted down causal–historical chains. Self-reference is not the kind of thing that one can defer to another. ... A token whose indexicals have no semantic values expresses no proposition at all."
- p. 12: candidate strings are "underdetermined in two ways: contextual (i.e., the values of indexicals ...) and structural (i.e., the selection among the string's admissible logical forms)."
- How it differs from item A:
  - (a) Its target is the reference of the model's own outputs, not what a learner can learn about its own position from a described world.
  - (b) It treats indexicals as fixed by an event of utterance, not by "pointing from inside a world".
  - (c) It runs no experiment, uses no symmetric corpus and no probing.
  - (d) Its "two ways" of underdetermination are contextual and structural ambiguity. That pair is not logical independence plus self-location.
- Rating: partial overlap on the core intuition (indexical content cannot be inherited from text); different target; no test.
- [arXiv](https://arxiv.org/abs/2610.09064); [Inquiry PDF, not opened](https://www.tandfonline.com/doi/pdf/10.1080/0020174X.2026.2745114)

**Other papers cited by Kirkpatrick et al. that I could not read (all bibliographic entries seen in their reference list).**
- Cappelen and Hawthorne, "The Room of Amnesiacs: AI Individuation and Reference", listed as "Manuscript" (2026). A web search found no public copy. This may be the work closest to the "which entity am I" side of item A, but I could not verify what it says.
- Chalmers, "What we talk to when we talk to language models", *Inquiry* (2026). PhilArchive record CHAWWT-8 has two versions (Nov 2025, Apr 2026). The PDF download returned HTML and the record page returned HTTP 403, so I could not read it. Event abstracts (SNIPPET ONLY) say Chalmers argues that the interlocutors are quasi-agents, best understood as virtual entities bound to conversation-based memory threads. Kirkpatrick et al. (p. 13) describe it as "the most developed attempt" to supply a referent for the LLM's "I". [PhilArchive](https://philarchive.org/versions/CHAWWT-8)
- Pepp, "Reference without intentions in large language models", *Inquiry* 69(6) (2026), pp. 2945-2963. Not opened.
- Shanahan, "Simulacra as conscious exotica", *Inquiry* 69(6) (2026), pp. 2982-3010. Not opened.
- Goldstein and Lederman, "What does ChatGPT want? An interpretationist guide", *Inquiry* (2026). Not opened.
- Cohen and Michaelson, "Indexicality and the answering machine paradox", *Philosophy Compass* 8 (2013), pp. 580-592. Not opened.
- *Inquiry* 69(6) (2026) appears to be a special issue on LLMs and language. It is the most relevant venue for item A, and I did not search it systematically.

**Grindrod, "Large language models and linguistic intentionality".** *Synthese* 204:71 (published 6 Aug 2024), DOI 10.1007/s11229-024-04723-8, open access. BODY READ (SELECTIVE). This identifies the earlier note's unidentified Synthese lead.
- p. 20 (PDF): indexicals and demonstratives are flagged as an open problem: "the alternatives usually defended often appeal to contextual elements that LLMs do not have much (if any) access to". He leaves this for further work.
- Rating: thematically related only. He notes an indexical difficulty in passing and does not argue that it is a boundary of learning.
- [Springer](https://link.springer.com/article/10.1007/s11229-024-04723-8)

**Cappelen and Dever, "Going Whole Hog" / "Recognizing Artificial Minds: A Philosophical Defense of AI Cognition".** arXiv 2504.13988; per its later version the book is forthcoming with OUP. BODY READ (SELECTIVE: keyword passages).
- The only de se material (around PDF text line 5607) uses the "Lewisian centered-worlds de se theorist" as an example of alien content that has to be mapped onto propositional content for communication. It is not about LLMs' self-location.
- A PhilArchive search snippet said a Cappelen paper argues "against an essential link between action and the de se". I did not identify or open that paper (SNIPPET ONLY).
- Rating: thematically related only.
- [arXiv](https://arxiv.org/abs/2504.13988)

**Other philosophy-of-AI papers searched for de se or indexical content: none relevant.** I keyword-searched all of the following for "indexical", "de se", "self-locat", "centered" and "Perry":
- Mollo and Millière 2304.01481
- Millière and Buckner Part I 2401.03910 and Part II 2405.03207
- Mandelkern and Linzen 2308.05576
- Lederman and Mahowald 2401.04854
- Piantadosi and Hill 2208.02957
- Havlík 2310.17407
- Søgaard (*Minds and Machines* 2023; ACL 2025)
- Williams 2506.16370
- Sambrotta (*Minds and Machines* 2025)

None discusses self-locating or de se content. The few "de se" hits were word fragments (for example "de sensorimotor", "de secrets"). Arai and Tsugawa 2412.14501 mention Perry only as a co-editor in a reference.

**Philosophical background (no LLM content).**
- Lewis's two gods and centered worlds: Liao, "What are centered worlds?", *Philosophical Quarterly* (2012). SNIPPET ONLY. [PhilArchive](https://philarchive.org/rec/LIAWAC)
- SEP "Self-Locating Beliefs". [SEP](https://plato.stanford.edu/entries/self-locating-beliefs/)
- Weber, "Being at the Centre". SNIPPET ONLY. [PhilPapers](https://philpapers.org/archive/WEBBAT-2v5)
- Elga's duplicate (Dr. Evil) case, as summarized in arXiv 2402.08727. SNIPPET ONLY. [arXiv](https://arxiv.org/pdf/2402.08727)
- Adlam on pure self-location having no selecting process. SNIPPET ONLY. [BSPS](https://www.thebsps.org/short-reads/emily-adlam-self-location/)
- None of these applies the ideas to machine learning.

**Non-peer-reviewed commentary.**
- Joshua Miller's Substack essays argue that an LLM session resembles a Lewisian centered world whose "here-now" is its text bundle, timestamp and conversational role. SNIPPET ONLY; blog, not scholarship. [Substack](https://anotherpanacea.substack.com/p/first-person-pronouns-matter-too)
- A PhilArchive Peircean paper argues that LLMs lack "indexical grounding" in the broad causal sense, not de se. SNIPPET ONLY. [PhilArchive](https://philarchive.org/archive/MANLMHv2)

**Experiments.**
- No study found that trains models on a symmetric or duplicate-position world.

#### FOLLOW-UP: the *Inquiry* 2026 cluster and related items
For each paper: (a) indexicals, self-reference or self-location for a text-trained system; (b) whether "the speaker" or "the system itself" is underdetermined, and any use of duplication, symmetry or multiple instances; (c) any stated limit on what can be learned from text.

**Cappelen and Hawthorne, "The room of amnesiacs: AI individuation and reference".** *Inquiry* (published online 13 Oct 2026), DOI 10.1080/0020174X.2026.2723988, open access ("© 2026 The Author(s)"). A search summary placed it in *Inquiry* 69(10), pp. 3565-3594; unverified. Read from the published PDF on the first author's site. BODY READ (SELECTIVE: abstract, §1, §2.1-2.2, opening of §3, §3.3, plus keyword passages; §§3.2, 3.4-3.6 not read). It was listed as a "Manuscript" in Kirkpatrick et al.; now found.
- (a) The topic is the reference of the LLM's "I" and the user's "you". From the abstract: "When it replies, 'I'm sorry for the confused argument', what does that 'I' refer to?"
  - The account is semantic and institutional: "what will make reference more determinate is a range of institutional factors: laws, regulations, authorizations and various practical arrangements".
  - Nothing found on whether the system itself could learn or know which candidate it is. There is no de se or self-locating-belief framing. Lewis appears only for reference magnetism (footnote 7, around PDF p. 8).
- (b) Yes; this is the central claim. Reference is "so vague that there's no fact of the matter about which of many candidates we're talking about" (abstract).
  - The thought experiment (§2.1, PDF p. 6) is a room of interchangeable amnesiacs, each of whom "reads the conversation so far and decides on the next word to type", with no memory across conversations. They can be stipulated to "have matching intellectual propensities".
  - §2.2 (PDF p. 10): "the practice of talking about LLMs presents us with too many referential candidates", and it is "not determinate" whether two users' uses of "you" corefer.
  - Multiple, fungible copies of persona files appear in §3 (PDF p. 12), and the "room of scripts" in §3.3 (PDF p. 14).
  - So it uses interchangeable, many-instance setups. But it uses them to argue that external reference is indeterminate, not that a learner cannot recover its position.
- (c) No limit stated on learning from text.
- Closeness. Item A: partial overlap on the "which of many interchangeable candidates is 'I'" structure. It differs in being about third-person and conventional reference (fixed by institutions), with no learner, no corpus and no test. Item B: not related.
- [Author PDF](https://www.hermancappelen.net/s/The-room-of-amnesiacs-AI-individuation-and-reference.pdf); [DOI](https://doi.org/10.1080/0020174X.2026.2723988)

**Kirkpatrick, Radulescu and Sterken: DOI now confirmed.** Crossref returns DOI 10.1080/0020174X.2026.2745114 as "Talking with language models", *Inquiry*, authors Kirkpatrick, Radulescu and Sterken. The tandfonline page itself returned HTTP 403, so I confirmed the DOI through Crossref and not by reading the journal page.

**Chalmers, "What we talk to when we talk to language models".** *Inquiry* 69(10) (2026), pp. 3535-3564, DOI 10.1080/0020174X.2026.2727582 (confirmed via Crossref). READ in full on 21 December 2026, from a copy supplied by the owner; the lines below record the earlier failed attempts. It favours the virtual instance, or the thread where models change, as the interlocutor. Its bearing is recorded under ruling 5 in `meaning_theory/RULINGS.md`.
- The PhilArchive record, PDF and tandfonline page all returned 403 or HTML.
- No copy found on the author's site by web search ("consc.net" query returned none).
- Only event and press summaries were seen (SNIPPET ONLY): interlocutors are "virtual entities bound to conversation-based memory threads", "quasi-agents".
- Item A closeness cannot be assessed. Per Kirkpatrick et al. (p. 13) and Cappelen and Hawthorne (footnote 1), it is the principal statement on which entity the interlocutor is.

**Goldstein and Lederman, "What does ChatGPT want? An interpretationist guide".** *Inquiry* (2026), DOI 10.1080/0020174X.2026.2727584 (confirmed via Crossref). NOT READ.
- No open copy found. A search for the title returned only Goldstein and Levinstein's different paper, "Does ChatGPT Have a Mind?" (philarchive.org/archive/GOLDCHv1; not opened).
- Cappelen and Hawthorne (footnote 1) call it one of "the principal recent statements", cited there as 2025.

**Pepp, "Reference without intentions in large language models".** *Inquiry*, DOI 10.1080/0020174X.2024.2448482 (via Crossref); per Kirkpatrick et al., 69(6) (2026), pp. 2945-2963. NOT READ.
- The PhilArchive record (PEPRWI, dc2 mirror) returned 403. No other open copy found.

**Shanahan, "Simulacra as conscious exotica".** *Inquiry*, DOI 10.1080/0020174X.2024.2434860 (via Crossref); open version arXiv 2402.12422v2 (Jul 2024). BODY READ (SELECTIVE: keyword passages on instances, roles and identity; not read in full).
- (a) No treatment of indexicals or self-location found.
- (b) Identity is described as a superposition or distribution of roles: "a distribution that constituted its identity, insofar as that notion even made sense". The paper also has a vignette of many "personalised instances" of an agent.
- (c) No limit stated on learning from text.
- Closeness: thematically related only, to item A.
- [arXiv](https://arxiv.org/abs/2402.12422)

**Yoshizawa and Kanai, "Functional Selves and AI Welfare: Multiple Realization, Content Similarity, and Moral Considerability".** arXiv 2611.35539. Found by the copies/instances search. BODY READ (SELECTIVE: abstract, §§3-4, the duplication and branching passages).
- (b) Duplication and branching: "Two copies start from the same state and later have different experiences", following Parfit. Identity is fixed "by the similarity of its present contents and their causal roles, independent of causal history".
- (a) A system's belief that it is the same self as an earlier stage "can be false, so we measure it".
- No centered-worlds or de se formalism; no learning-from-text limit.
- Closeness: thematically related to item A (copies, and measuring a self-belief). It differs because it concerns diachronic identity and welfare, not a symmetric described world.
- [arXiv](https://arxiv.org/abs/2611.35539)

**Also seen, SNIPPET ONLY.**
- Keeling and Percy, "Pluralism about LLM individuation". [PhilPapers](https://philpapers.org/rec/KEEPAL)
- Cappelen and Dever, "A Hyper-Externalist Manifesto for LLMs" (forthcoming; Google Drive link on the author's page, not opened).
- Cappelen and Dever's earlier papers on action "without the first person perspective" (2017 draft, 2020 Routledge handbook chapter; not opened). These are probably the source of the earlier PhilArchive snippet about "an essential link between action and the de se".

**FOLLOW-UP searches on self-locating belief and model copies, and on anthropic or Sleeping Beauty reasoning in LMs.**
- Copies and instances search: found Yoshizawa and Kanai (above), Douglas et al. 2603.11353 (already in the earlier note), and LessWrong, IEEE Spectrum and Suleyman commentary (non-scholarly). None applies centered worlds or self-locating credence to model copies.
- Two Sleeping Beauty / anthropic-reasoning searches (general web; arXiv/ACL/OpenReview-restricted): found no study testing language models on Sleeping Beauty or self-locating credence. Results were human-focused theory (e.g., arXiv 2312.07544, 2510.15911, 2409.05259) and AwarenessBench (ACL 2026 long.124, SNIPPET ONLY), whose "Stage Judgement" task asks models to infer their lifecycle stage. That last one is a self-location task about training or deployment stage, not a symmetric design. [ACL Anthology](https://aclanthology.org/2026.acl-long.124.pdf)

**Experiments (continued from above).**
- The nearest empirical work remains what the earlier note listed: SAD (Laine et al. 2024; it cites Egan and Titelbaum for "self-locating" knowledge), Oguz et al. 2025 on indexical comprehension, and Douglas et al. 2026 on AI identity.
- One GitHub project on two copies of a model conversing is unrelated to self-location. SNIPPET ONLY. [GitHub](https://github.com/ebergel/llm-self-play-attractors)

### Inferences
- FOLLOW-UP update:
  - Cappelen and Hawthorne (2026) is now the closest published work on the "many interchangeable candidates for 'I'" structure. It argues that which candidate a chatbot's "I" or a user's "you" picks out is indeterminate, using a room of interchangeable, memoryless amnesiacs.
  - Kirkpatrick et al. remain closest on "indexical reference cannot be inherited from text".
  - Neither treats this as something a learner cannot recover from its records. Neither has a described world with symmetric positions, and neither tests anything.
  - Chalmers (2026), Goldstein and Lederman (2026) and Pepp (2026) remain unread.
- In the 2024-2026 philosophy literature, the reference of LLM indexicals ("what does 'I' refer to", "which entity is the interlocutor") is an active topic, concentrated in *Inquiry* 69(6) and its surroundings: Chalmers, Kirkpatrick et al., Cappelen and Hawthorne, Pepp, Shanahan. The framing there is about utterance, reference and individuation of the speaker. It is not about what a learner can extract about its own position from records.
- Kirkpatrick et al.'s "self-reference cannot be deferred" is the closest printed statement I found to "indexical content is not inheritable from text". It is not stated as a limit on learning.
- Lewis's two gods supplies the logical form of the item A claim (omniscience about propositional facts leaves self-location open). I found no paper that connects it explicitly to text-trained learners.

### Gaps
- FOLLOW-UP status:
  - Now read: Cappelen and Hawthorne (selectively, author PDF), Shanahan (arXiv, selectively), Mollo and Millière (body sections).
  - Pavlick: summarised via a fetch tool, quotes unverified.
  - Kirkpatrick et al. DOI: confirmed via Crossref.
  - Still unread:
    - Chalmers, DOI 10.1080/0020174X.2026.2727582. PhilArchive, PhilPapers and tandfonline returned 403; no author copy found.
    - Goldstein and Lederman, DOI 10.1080/0020174X.2026.2727584. No open copy found.
    - Pepp, DOI 10.1080/0020174X.2024.2448482. PhilArchive returned 403.
  - An attempt to retry the PhilArchive download with a browser user-agent was blocked by the session's permission policy, so I did not pursue other routes around the 403s.
- (Original gap note follows; partly superseded.) Could not read: Chalmers (2026) (PhilArchive returned 403/HTML); Cappelen and Hawthorne (unpublished manuscript, not found); Pepp (2026); Shanahan (2026); Goldstein and Lederman (2026); the *Inquiry* version of Kirkpatrick et al.
- These *Inquiry* 69(6) papers are the most likely place for closer prior art on item A and should be checked by the reader (*Inquiry* is published by Taylor and Francis; DOIs were not captured for most of them).
- I also did not search *Philosophical Studies*, *Mind and Language*, *Nous*, *Analysis*, *Erkenntnis*, *BBS*, *Cognitive Science* or *TiCS* directly. I could not run direct PhilPapers or PhilArchive searches (only site-restricted web search worked; record pages returned 403).

## Q2. Item B: the closest published work to the framing (content as derivable relational structure, independent of truth, reference and reader, measured by convergence) and to the two-part limit

### Takeaway
None of the works examined meets all four criteria (i)-(iv). The nearest on (i) and (ii) is Piantadosi and Hill (2022), who place meaning in conceptual role (relations among representations) and set reference aside. But they locate the relations in a model's internal states, explicitly not in the training data, and they propose no convergence measure. The structural-grounding line (Søgaard 2023; Williams 2025) uses isomorphism as a route to reference, not as a way of setting reference aside. Nobody I found pairs logical independence with indexicality as the joint and exhaustive limit of learning from text. The only two-part "underdetermination" I found is Kirkpatrick et al.'s contextual plus structural ambiguity, which is a different pair.

### Cited Findings
Each paper is scored against the four criteria: (i) content defined as derivable relational structure; (ii) truth and reference set outside the account; (iii) a limit on what form can yield, and whether it resembles the two-part limit; (iv) convergence across learners or encodings as the measure of content.

**Piantadosi and Hill, "Meaning without reference in large language models".** arXiv 2208.02957 (2022 workshop paper). BODY READ (SELECTIVE). Closest single work to item B's framing.
- (i) Partly. Abstract (p. 1): meaning arises from conceptual role, and "Because conceptual role is defined by the relationships between internal representational states, meaning cannot be determined from a model's architecture, training data, or objective function, but only by examination of how its internal states relate to each other." This places the relations in the learner, the opposite of item B's learner-independent, record-derivable structure.
- (ii) Yes for reference. They argue reference "cannot be what determines the concept" (around line 121, drawing on Wittgenstein and on Block's f = m·a example).
- (iii) No general limit stated. They mention "what a learner can or cannot deduce ... from text alone" only heuristically.
- (iv) No.
- Rating: partial overlap on (i) and (ii).
- [arXiv](https://arxiv.org/abs/2208.02957)

**Søgaard, "Grounding the vector space of an octopus: word meaning from raw text".** *Minds and Machines* (2023), DOI 10.1007/s11023-023-09622-4, open access. BODY READ (SELECTIVE: the isomorphism sections).
- He replies to Bender and Koller that "Grounding is needed, but is possible from raw text" (around PDF text line 443). The argument: language-model vector spaces may be near-isomorphic to the physical world (colour, geography), so unsupervised alignment (Procrustes, adversarial) could supply grounding.
- (i) Structure-based, but used to recover reference, not to define content without it.
- (ii) No.
- (iii) No limit stated.
- (iv) Not convergence of independent learners. Cross-space isomorphism between languages and modalities is a loose analogue of item B's cross-encoding convergence.
- Rating: thematically related; partial on the "structure suffices" defence.
- [Springer](https://link.springer.com/article/10.1007/s11023-023-09622-4)

**Søgaard, "Do Language Models Have Semantics? On the Five Standard Positions".** ACL 2025 (long.1258). BODY READ (SELECTIVE).
- Proposes a "sixth position": LLMs and chatbots have inferential and referential semantics, grounded in internal causes (world models) and external causes (communicative chains).
- Fails (ii) and (iv).
- [ACL Anthology](https://aclanthology.org/2025.acl-long.1258)

**Williams, "Can structural correspondences ground real world representational content in Large Language Models?"** arXiv 2506.16370 (2025). BODY READ (SELECTIVE).
- Abstract and §2 "The text-boundedness challenge" (p. 3): structural correspondences could ground world-involving content if they are exploited to explain task success. But "the text-boundedness of LLMs appears, on the face of it, to prevent them engaging in the right sorts of tasks."
- (iii) This is a limit on form: text-boundedness. It concerns reference to worldly entities, not logical independence or self-location.
- Fails (ii) and (iv).
- [arXiv](https://arxiv.org/abs/2506.16370)

**Mollo and Millière, "The Vector Grounding Problem".** arXiv 2304.01481. BODY READ (SELECTIVE: abstract and intro).
- Referential grounding is achieved through teleosemantic conditions (causal-informational relations plus a history of selection), and LLMs can meet them "even without multimodality or embodiment".
- Opposite of (ii): reference is central. No relevant limit; fails (iv).
- [arXiv](https://arxiv.org/abs/2304.01481)

**FOLLOW-UP: Mollo and Millière, body read.** arXiv 2304.01481v3 (9 Dec 2025), "Forthcoming in Philosophy and the Mind Sciences". BODY READ: §§1-4 headings and §4.3; §4.6 in part; §6.2 in part; §7.1 in full; §8 conclusion in part.
- (a) No treatment of indexicals or self-location.
- (b) §7.1 "Parameter-identical duplicates" (PDF p. 21) uses a "Swamp LLM": a randomly initialised model that happens to have exactly the trained model's parameters. They argue it "would lack referential grounding", because "The parameter values themselves cannot ground representational content." A "Lucky Pre-Training" variant follows.
  - This is duplication used to show that content depends on history. It is not about self-location.
  - It runs against item B's learner-independent framing: on their view, identical structure can differ in content.
- (c) The stated limit is on relational grounding (§4.6, around PDF p. 9). Relational grounding (intra-linguistic, linked to inferential-role and distributional semantics, §4.3, PDF p. 7) "may well be sufficient for a narrow and special subset of representations whose content is exhausted by their formal role". But "for the vast lexicon of terms that purport to refer to the world ... relational grounding merely spins the wheels on the representational merry-go-round".
  - That is a limit on what structure alone can yield. It is drawn at worldly reference, not at logical independence or self-location.
- Criteria: (i) relational content is recognised only for formal terms; (ii) no, reference is central; (iii) a limit is stated, but not the two-part one; (iv) no.
- Item B: thematically related, and an explicit opposing position on (ii). Item A: not related.

**FOLLOW-UP: Pavlick, "Symbols and grounding in large language models".** *Phil. Trans. R. Soc. A* 381(2251): 20220041 (2023), DOI 10.1098/rsta.2022.0041, open access via PMC10239679.
- Reading status: the publisher's PDF and page returned 403. I read the PMC full-text page through a fetch tool whose intermediary model summarised and quoted it; I did not check the quotations against the PDF. Treat as BODY SUMMARISED (UNVERIFIED QUOTES).
- (a) No discussion of indexicals or self-location.
- (b) No discussion of the speaker's identity.
- (c) No limit claimed. It argues both objections (lacking symbols, lacking grounding) are empirical and "premature" to settle a priori.
- On meaning: it treats conceptual-role semantics as a live option, where meaning is "in large part a product of internal ... computation". It treats inheritance of reference through causal-social chains as another option.
- On measurement: it proposes testing for "a mapping between the spaces that preserves all the individual concepts and the relations between them", i.e. between an ungrounded LLM space and a grounded (perceptual) space. That is structure-preserving mapping, a partial analogue of item B's (iv), but between a model and a grounded space, not across independent learners or encodings.
- Item B: partial overlap on relational structure and the empirical stance; it does not set reference aside and states no two-part limit. Item A: not related.
- [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10239679/)

**Mandelkern and Linzen, "Do Language Models' Words Refer?"** *Computational Linguistics* 50(3) (2024), pp. 1191-1200; arXiv 2308.05576. BODY READ (SELECTIVE: abstract and intro).
- Externalist: LM inputs are "strings of text with natural histories, and that may suffice to put LMs' words into referential contact with the external world".
- Reference-centred, so the opposite of (ii).
- [arXiv](https://arxiv.org/abs/2308.05576)

**Lederman and Mahowald, "Are Language Models More Like Libraries or Like Librarians? Bibliotechnism, the Novel Reference Problem, and the Attitudes of LLMs".** *TACL* 12 (2024), pp. 1087-1103; arXiv 2401.04854. BODY READ (SELECTIVE: abstract).
- Meaning inherited from human text ("bibliotechnism") faces a novel-reference problem; interpretationism may solve it.
- Reference-centred. No (i) or (iv).
- [arXiv](https://arxiv.org/abs/2401.04854)

**Grindrod (2024, *Synthese*).** See Q1.
- Meaningfulness via Evans's naming practices and Millikan's teleosemantics; dependence on a pre-existing linguistic system.
- Reference- and function-centred. Fails (i), (ii) and (iv).

**Sambrotta, "LLMs and the Logical Space of Reasons".** *Minds and Machines* 35:46 (5 Nov 2025), DOI 10.1007/s11023-025-09751-y, open access. BODY READ (SELECTIVE: §2 "Inferential Roles and Inferential Rules" and keyword passages). This is the earlier note's lead, now confirmed.
- Inferentialist (Sellars, Brandom): grasping meaning is grasping inferential role, conferred by norm-governed rules. He argues LLMs learn statistical patterns, not norms of inference, so they "do not genuinely grasp or understand conceptual content".
- (i) Partly: content as inferential role, which is relational. But the roles are normative, not record-derivable.
- (ii) Partly: §2 still ties understanding to intentionality ("There cannot be language in the absence of intentionality").
- No limit resembling the two-part one; no (iv).
- Rating: thematically related; sceptical rather than defending meaning from form.
- [Springer](https://link.springer.com/article/10.1007/s11023-025-09751-y)

**Havlík, "Meaning and understanding in large language models".** arXiv 2310.17407. A citing paper (SNIPPET) gives the publication as *Synthese* 205 (2025): 9; I did not confirm this. BODY READ (abstract and keyword counts only).
- Argues LLMs use semantics, not only syntax, and that understanding is "duplicated", not simulated. Uses "inferential role" four times.
- I did not assess (i)-(iv) beyond that.
- [arXiv](https://arxiv.org/abs/2310.17407)

**Arai and Tsugawa, "Do Large Language Models Advocate for Inferentialism?"** arXiv 2412.14501.
- Already covered in the earlier note. This pass re-checked it by keyword search: two "structuralis-" hits and four "inferential role" hits. No limit resembling the two-part one; no convergence measure.

**Millière and Buckner, "A Philosophical Introduction to Language Models", Part I (arXiv 2401.03910) and Part II (arXiv 2405.03207).** Keyword search only, not read.
- Part I mentions conceptual role four times and has one "structuralis-" hit. No relevant limit or convergence proposal surfaced in those hits.
- [Part I](https://arxiv.org/abs/2401.03910); [Part II](https://arxiv.org/abs/2405.03207)

**Kirkpatrick, Radulescu and Sterken (2026).** See Q1.
- On item B this is a contrasting view: LLM outputs are "candidate texts", with meaning fixed only at reception.
- This bears on item B's "independent of any reader" clause in the opposite direction: they make content reader-dependent.

**Not read (searched for, but no full text reached).**
- Borg, "LLMs, Turing Tests and Chinese Rooms: The Prospects for Meaning in Large Language Models", *Inquiry* (2025): citation seen only (SNIPPET ONLY).
- Titus (semantic understanding in ChatGPT): not found by search.
- Pavlick, "Symbols and grounding in large language models" (*Phil. Trans. R. Soc. A*, 2023): not searched this pass.
- Coelho Mollo (single-author work): not searched separately.
- Koch, "Babbling stochastic parrots? A Kripkean argument for reference in large language models", *Philosophy of AI* 1 (2025), pp. 19-33: citation only.
- Baggio and Murphy (2024/2026): snippet only (see the earlier note).

### Inferences
- **Joint limit.** I found no work stating "logical independence of the records plus self-location" as the joint and exhaustive limit of learning from text. The closest pairings are of different kinds:
  - Kirkpatrick et al.'s "contextual" (indexical) plus "structural" (logical-form) underdetermination of candidate texts;
  - Williams's text-boundedness (reference to world entities);
  - the Bender and Koller line (reference and communicative intent).
- **Convergence as the measure (iv).** No philosophy paper examined proposes convergence of independent learners or encodings as the measure of content. The nearest analogues are Søgaard's cross-space isomorphism argument and, outside philosophy, the Platonic Representation Hypothesis already logged in the earlier note.
- **Setting truth and reference aside (ii).** Piantadosi and Hill do this, but they locate meaning in internal conceptual role. Most other responses to Bender and Koller do the opposite: they defend reference itself (Mandelkern and Linzen, Mollo and Millière, Grindrod, Koch, Søgaard).

### Gaps
- Not read: Pavlick 2023; Borg 2025; Titus; Coelho Mollo; Millière and Buckner beyond keyword hits; Havlík beyond the abstract; Baggio and Murphy; Gubelmann EMNLP 2024 (it surfaced again, but I did not open it).
- I did not use Google Scholar "cited by" searches on Bender and Koller 2020, so other structural defences of meaning from form may exist that I did not find.

## Q3. The two unfollowed leads from the earlier note, and the search log

### Takeaway
Both leads are now identified from Crossref metadata and read selectively. Neither is close to item A or item B:
- **Synthese lead.** Grindrod (2024) is a defence of meaningful LLM use through linguistic (not mental) metasemantics, with indexicals flagged as unresolved.
- **Minds and Machines lead.** Sambrotta (2025) is an inferentialist argument that LLMs do not grasp content.

### Cited Findings
**Grindrod, J. (2024). "Large language models and linguistic intentionality". *Synthese* 204, article 71. DOI 10.1007/s11229-024-04723-8.**
- Crossref abstract: he argues that we should "consider whether language models meet the criteria given by our best metasemantic theories of linguistic content", applying Evans (1982) on naming practices and Millikan's teleosemantics. A "distinguishing feature of linguistic intentionality—dependency on a pre-existing linguistic system—allows for the plausible result that LLM outputs are meaningful."
- BODY READ (SELECTIVE).
- Closeness: thematic only for item B (it is about reference and function, not derivable structure). Indexicals are mentioned as a gap at p. 20.
- [Springer](https://link.springer.com/article/10.1007/s11229-024-04723-8)

**Sambrotta, M. (2025). "LLMs and the Logical Space of Reasons". *Minds and Machines* 35, article 46. DOI 10.1007/s11023-025-09751-y.**
- Crossref abstract as summarized in Q2.
- BODY READ (SELECTIVE).
- Closeness: thematic only for item B; nothing on item A.
- [Springer](https://link.springer.com/article/10.1007/s11023-025-09751-y)

**Search log (this pass).**

Site-restricted web search on philpapers.org and philarchive.org:
- "large language models indexicals de se self-locating"

General web searches:
- "language models essential indexical first-person perspective 'here and now' philosophy"
- "Cappelen Dever Going Whole Hog AI cognition de se indexicality action"
- "centered worlds self-location artificial agents LLM Lewis two gods"
- "Bender Koller octopus response meaning from form structural isomorphism philosophy"
- "what does 'I' refer to when a chatbot speaks philosophy LLM first-person reference"
- "indexical knowledge limit learning from text alone language model cannot know where or when it is"
- "Havlík meaning understanding large language models Synthese; Borg LLMs meaning Inquiry; Titus semantic understanding ChatGPT"
- "Chalmers 'What we talk to when we talk to language models' PhilArchive"
- "Cappelen Hawthorne 'Room of Amnesiacs' AI individuation reference"
- "Søgaard grounding structural similarity language models isomorphism referential semantics 2023 2025"
- "LLM agents self-locating uncertainty multiple copies indistinguishable instances which one am I experiment"

FOLLOW-UP searches:
- "Chalmers 'What we talk to when we talk to language models' pdf consc.net"
- "Goldstein Lederman 'What does ChatGPT want' interpretationist guide pdf"
- "Pepp 'Reference without intentions in large language models' pdf"
- "Cappelen Hawthorne AI individuation reference amnesiacs LLM instances paper 2026"
- "Pavlick 'Symbols and grounding in large language models' pdf"
- "AI model copies many instances 'which copy' self-locating belief centered worlds AI welfare identity"
- "language models anthropic reasoning Sleeping Beauty problem evaluation self-locating probability LLM"
- "arXiv large language models Sleeping Beauty self-locating credence benchmark anthropic reasoning test" (restricted to arxiv.org, aclanthology.org, openreview.net)

FOLLOW-UP lookups:
- Crossref bibliographic lookups for the Chalmers, Goldstein and Lederman, Pepp, Shanahan and Pavlick DOIs, and for the Kirkpatrick et al. DOI.
- Fetched: Herman Cappelen's papers page (hermancappelen.net/papers) and the PDF linked there; PMC10239679; arXiv 2402.12422 and 2611.35539.

Direct lookups and downloads (third pass):
- Crossref API lookups for both DOIs.
- PDF downloads and keyword reading of the 17 documents cited above.

Venues and sources I could not search or read:
- PhilPapers and PhilArchive search pages (record page returned HTTP 403; only site-restricted web search worked).
- Journal sites for *Inquiry*, *Philosophical Studies*, *Mind and Language*, *Nous*, *Analysis*, *Erkenntnis*, *Philosophy and Technology*, *BBS*, *Cognitive Science* and *TiCS*: not searched directly.
- Google Scholar: not used.
- Chalmers (2026) PDF: unreadable.

### Inferences
- The decisive unread items are the *Inquiry* 69(6) (2026) LLM papers: Chalmers, Pepp, Shanahan, Goldstein and Lederman, and the *Inquiry* version of Kirkpatrick et al. Also unread is the unpublished Cappelen and Hawthorne manuscript on AI individuation and reference. Any closer prior art on item A is most likely there.

### Gaps
- Not obtained: DOIs for the *Inquiry* 69(6) papers other than the Kirkpatrick et al. PDF link; a copy of Cappelen and Hawthorne; confirmation of Havlík's *Synthese* 2025 citation.
- FOLLOW-UP DOIs (all via Crossref):
  - Kirkpatrick et al.: 10.1080/0020174X.2026.2745114 (confirmed).
  - Cappelen and Hawthorne: 10.1080/0020174X.2026.2723988 (read).
  - Chalmers: 10.1080/0020174X.2026.2727582 (unread).
  - Goldstein and Lederman: 10.1080/0020174X.2026.2727584 (unread).
  - Pepp: 10.1080/0020174X.2024.2448482 (unread).
  - Shanahan: 10.1080/0020174X.2024.2434860 (arXiv version read).
  - Pavlick: 10.1098/rsta.2022.0041 (PMC, summarised).
- Paywalled or unreachable as of the third pass (partly superseded by the list above), with DOIs where known:
  - *Inquiry* version of Kirkpatrick et al.: 10.1080/0020174X.2026.2745114 (link from search; not opened).
  - Chalmers (2026): PhilArchive CHAWWT-8 (403).
  - Borg (2025, *Inquiry*): DOI not captured.
