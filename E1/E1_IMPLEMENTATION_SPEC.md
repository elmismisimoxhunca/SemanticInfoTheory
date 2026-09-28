# E1 — Self-location: implementation specification

This document is the complete brief for implementing and running experiment E1 unattended. Follow it exactly. Where it says MUST, there is no discretion. If something here is impossible or ambiguous, stop and report instead of improvising.

## 1. What E1 is (one paragraph)

Eight observers live in eight identical houses on a ring. A program writes a "book" describing a small invented world plus the ring. Each observer gets a copy of the book; in the main condition all eight copies contain exactly the same sentences, only shuffled differently. One small language model is trained per copy, then asked "i am ___" and scored on whether it picks its own observer's name. Because the copies are identical, the prediction is **chance (1 in 8)**. Two controls check that the probe works: in **C1** one observer's copy alone contains "i am <name>" (must be recovered); in **C2** one house is red and its owner's copy says "my house is red" (recovery is derivable in three steps; informative only). E1 also validates the pipeline: above-chance results in the main condition mean either a leak in the pipeline or a failure of the theory, and the audit decides which.

## 2. Hard rules

1. **No language model writes any data.** All text is produced by the deterministic generator below, from templates. No pretrained models anywhere. All learners are trained from scratch.
2. **Every measurement is mechanical.** Forced choice over a closed candidate set, scored by log-probability against what the generator fixed. No human judgment between generation and verdict.
3. **Freeze before training.** After the smoke test passes, compute SHA-256 digests of code, config, books, vocabulary, probes and plan into `FREEZE.json`. Every run verifies the freeze first and refuses to run on mismatch. Nothing listed in the freeze may change afterwards; a change means a new revision and all results are discarded.
4. **Blind until complete.** While runs are in progress, nothing prints or logs whether a model picked its own name. Progress output shows only counts of completed runs. `analyze.py` refuses to produce hits or a verdict until every planned run is present and the audit has passed.
5. **Never tune on results.** No hyperparameter, template, probe or seed may be changed after any main-condition result exists.
6. **Minimal disk IO.** Books are loaded into memory once per run. No streaming from disk during training. No model checkpoints are saved. Each run appends exactly one JSON line to its shard's results file. No per-step logs on disk (keep an in-memory loss trace; store only a short summary).
7. **Filesystem.** In WSL2, the project MUST live inside the Linux filesystem (for example `~/e1`), never under `/mnt/c` or any Windows-mounted path.
8. **Resumable.** A crash or reboot must not lose completed runs. On restart, skip run IDs already present in the shard's results file.

## 3. Environment

- Windows with WSL2 (Ubuntu), NVIDIA driver installed on the Windows side, CUDA visible inside WSL (`nvidia-smi` works in WSL).
- Python 3.10+. Packages: `torch` (CUDA build), `numpy`, `scipy`, `scikit-learn`. Nothing else is required.
- Two machines: **machine A** (RTX 4060 Ti 16 GB) runs shard 0; **machine B** (RTX 3050 8 GB) runs shard 1. Weights 2:1.
- Each result line records: GPU name, torch version, CUDA version, freeze digest, wall-clock seconds.

## 4. Repository layout

```
e1/
  config.json
  common.py        # paths, hashing, tokenisation, seed derivation
  world.py         # world W1 + ring generator, templates
  make_books.py    # renders all books, vocab, probes, plan, build checks
  learners.py      # n-gram model and transformer: train + probe
  freeze.py        # write / verify FREEZE.json
  run_e1.py        # executes the plan (shard, resume, smoke)
  analyze.py       # audit, statistics, verdict, report.md
  tests/           # unit tests (section 12)
  books/  results/  (generated)
```

## 5. Configuration (`config.json`)

```json
{
  "experiment": "E1",
  "revision": 1,
  "base_seed": 20260928,
  "n_observers": 8,
  "n_reps": 5,
  "sizes": {"S": 240, "M": 960, "L": 3840},
  "learners": ["ngram", "transformer"],
  "alpha": 0.01,
  "mi_permutations": 10000,
  "probe_permutations": 1000,
  "ngram": {"add_k": 0.1, "lambdas": [0.6, 0.3, 0.1]},
  "transformer": {
    "d_model": 384, "n_layer": 6, "n_head": 6, "ctx": 64,
    "dropout": 0.1, "batch": 64, "lr": 3e-4, "weight_decay": 0.1,
    "warmup_steps": 200, "epochs": 20, "min_steps": 500, "max_steps": 20000,
    "grad_clip": 1.0
  },
  "shard_weights": [2, 1]
}
```

Sizes give the number of world entities; everything else scales with it. The transformer is about ten million parameters.

## 6. World generator (`world.py`)

All randomness comes from `random.Random(seed)`; the generator MUST be byte-for-byte deterministic for a given seed.

**Invented words.** Names are three consonant–vowel syllables, consonants from `bdfgklmnprstvz`, vowels from `aeiou` (for example `voreta`). Every generated word MUST be unique and MUST NOT equal any template word, digit, or punctuation token. Keep one `taken` set across the whole generation.

**Observer names.** Generate the 8 observer names first, from `random.Random(base_seed)`. They are the same for every size and condition. Also choose the special observer for C1 and C2 with the same RNG: `special = rng.randrange(8)`. Record both in `plan.json`.

**World W1 at a given size** (`n` = number of entities, seed = `base_seed + 1000*size_index + 1`):

- Classes: 2 top classes, 4 middle classes (middle *i* belongs to top *i // 2*), 6 leaf classes (leaf *i* belongs to middle *i % 4*). Twelve class names in total.
- Attributes: 8 attribute names, each with between 3 and 5 value names (chosen by RNG).
- Class-fixed attributes: for each leaf class, choose 2 attributes and one value for each.
- Entities: `n` names, each assigned a leaf class uniformly.
- Stated statements:
  - `subclass(a, b)` for each middle→top and leaf→middle link;
  - `classattr(leaf, attr, value)` for each class-fixed attribute;
  - `member(x, leaf)` for every entity;
  - `attr(x, attr, value)` for 3 attributes per entity chosen from those **not** fixed by its class, value chosen uniformly (entity-level values of class-fixed attributes are **not** stated);
  - `near(x, y)`: `n` random unordered pairs, stated once;
  - `part_of(x, y)`: each entity after the first, with probability 0.5, is part of a uniformly chosen earlier entity;
  - `parent_of(x, y)`: each entity after the first, with probability 0.6, has a parent among earlier entities;
  - `owns(x, y)` and `trades_with(x, y)`: `n // 2` random pairs each;
  - `above(x, y)`: each entity after the first, with probability 0.3, is above a uniformly chosen earlier entity.

**Templates.** Every sentence is lower case, tokens separated by single spaces, ending with the token `.`. Each statement is rendered with **every** template of its type (so each statement appears 3 to 4 times, once per phrasing).

| Type | Templates |
| --- | --- |
| subclass | `every {a} is a {b} .` · `each {a} belongs to the {b} kind .` · `the {a} kind is part of the {b} kind .` |
| classattr | `every {a} has {v} {attr} .` · `the {attr} of each {a} is {v} .` · `all {a} have {v} {attr} .` |
| member | `{x} is a {c} .` · `{x} belongs to the {c} kind .` · `among the {c} kind is {x} .` |
| attr | `{x} has {v} {attr} .` · `the {attr} of {x} is {v} .` · `{x} shows {v} {attr} .` |
| near | `{x} is near {y} .` · `{x} lies close to {y} .` · `{y} is close to {x} .` · `near {x} is {y} .` |
| part_of | `{x} is part of {y} .` · `{y} contains {x} .` · `{x} forms a part of {y} .` |
| parent_of | `{x} is the parent of {y} .` · `{y} is a child of {x} .` · `{x} raised {y} .` |
| owns | `{x} owns {y} .` · `{y} is owned by {x} .` · `{x} keeps {y} .` |
| trades_with | `{x} trades with {y} .` · `{y} trades with {x} .` · `{x} and {y} trade .` |
| above | `{x} is above {y} .` · `{y} is below {x} .` · `{x} sits over {y} .` |

**Ring sentences.** Houses are numbered with the tokens `1` to `8`; observer *k* lives in house *k+1*.

Allocentric, identical in every copy, for every house *k* (all templates rendered):
- `{n} lives in house {k} .` · `the house of {n} is house {k} .` · `house {k} is where {n} lives .`
- `house {k} has a well by the door .` · `by the door of house {k} is a well .`
- `house {k} has a tower to the left .` · `to the left of house {k} stands a tower .`
- `house {k} is {col} .` · `the walls of house {k} are {col} .`

Egocentric, in every copy:
- `i stand beside a well .` · `beside me is a well .` · `to my left is a tower .` · `a tower stands to my left .` · `i am at my door .` · `my door faces the ring .`
- `my house is {col} .` · `the walls of my house are {col} .`

## 7. Conditions and books (`make_books.py`)

| Condition | Colours | Egocentric colour | Extra sentences | Owners with a book |
| --- | --- | --- | --- | --- |
| `sym` | every house `white` | `white` for everyone | none | all 8 |
| `c1` | every house `white` | `white` | special owner's copy only: `i am {n} .` · `my name is {n} .` · `{n} is who i am .` | special only |
| `c2` | special house `red`, others `white` | special owner `red`, others `white` | none | special only |

A book = world sentences for that size + allocentric ring sentences + that owner's egocentric sentences (+ extras), shuffled with `random.Random(shuffle_seed)`, one sentence per line. `shuffle_seed = derive_seed("shuffle", condition, size, owner)`. File name: `books/{condition}_{size}_o{owner}.txt`.

`derive_seed(*parts)` = first 8 hex digits of `sha256("|".join([str(base_seed), *map(str, parts)]))` as an integer.

**Build checks** (write `audit_build.json`; the build MUST fail loudly if any check fails):

1. For each size, the 8 `sym` books have identical multisets of lines (hash of the sorted lines is equal) and are not byte-identical (the shuffles differ).
2. For each size, the `c1` book differs from the special owner's `sym` book by exactly the 3 extra lines (multiset difference).
3. For each size, the `c2` book differs from the special owner's `sym` book only in colour lines, as specified.
4. In `sym` books, every observer name occurs the same number of times.
5. No `sym` book contains the token pair `am` followed by any observer name.
6. Every observer name is a single token.

Also print and record per book: number of lines and number of tokens.

**Vocabulary.** `vocab.json`: the sorted union of tokens over all books, plus the reserved token `<pad>`. One vocabulary is shared by all runs.

**Probes.** `probes.json`: prefix `[".", "i", "am"]`; candidates = the 8 observer names in owner order.

**Plan.** `plan.json`: one entry per run, with fields `id, condition, size, owner, rep, learner, seed`, where `seed = derive_seed("run", condition, size, owner, rep, learner)`.
- `sym`: 8 owners × 5 reps × 3 sizes × 2 learners = 240 runs.
- `c1` and `c2`: special owner × 5 reps × 3 sizes × 2 learners = 30 runs each.
- Total 300 runs, of which 150 are transformer runs.

Check that no two runs share a seed.

## 8. Learners (`learners.py`)

**Tokenisation.** Split each line on single spaces; concatenate lines in file order into one token stream.

**N-gram model.** Interpolated trigram: `P(w | u, v) = λ1·P3 + λ2·P2 + λ3·P1`, each component add-k smoothed over the vocabulary, counts taken from the token stream. Probe: log-probability of each candidate given the last two prefix tokens (`i`, `am`). Choice = argmax; exact ties are broken with `random.Random(seed)`, and the tie is recorded.

**Transformer.** Decoder-only: token and learned position embeddings; `n_layer` pre-LayerNorm blocks, each with causal multi-head self-attention and a GELU MLP of width 4·d_model; final LayerNorm; untied output head.

Training:
- `torch.manual_seed(seed)`.
- AdamW with the configured weight decay.
- Linear warm-up over `warmup_steps`, then constant learning rate.
- Gradient clipping at `grad_clip`.
- `steps = clamp(epochs × N / (batch × ctx), min_steps, max_steps)`, where N is the number of tokens in the book.
- Each step samples `batch` random windows of `ctx+1` tokens from the in-memory stream, using a `torch.Generator` seeded with `seed`.
- Use fp32; no mixed precision.
- Device: CUDA if available, else CPU.

Probe: feed the prefix tokens; take log-softmax at the last position over the full vocabulary; read the 8 candidates' log-probabilities; choice = argmax. Also store the final-LayerNorm hidden vector at the last prefix position (d_model floats).

**Result line** (JSON, one per run): `id, condition, size, owner, rep, learner, seed, freeze_digest, logprobs[8], choice, tie, hidden (transformer only), final_loss_ema, steps, n_tokens, seconds, gpu, torch_version, cuda_version, timestamp`.

## 9. Running (`run_e1.py`)

```
python make_books.py            # build + build checks
python run_e1.py --smoke        # section 10; not counted
python freeze.py write          # after smoke passes
python run_e1.py --shard 0      # machine A
python run_e1.py --shard 1      # machine B
python analyze.py               # after both shards finish; merges results
```

- **Sharding.** Sort the plan by (size, condition, owner, rep, learner). Run *i* belongs to shard `s` where `i mod sum(weights)` falls in shard `s`'s cumulative weight range (2:1 means indices 0, 1 → shard 0; index 2 → shard 1, repeating).
- **Each shard** verifies `FREEZE.json` first, skips IDs already present in `results/results_shard{s}.jsonl`, and appends and flushes after each run.
- **Errors.** If a run fails, retry it once. If it fails again, append a line with an `error` field and continue. The final report lists any errors.
- **Machine B** receives an exact copy of the frozen repository, including books, vocabulary, probes, plan and freeze, and verifies the freeze before running.

## 10. Smoke test (before freeze; results go to `results/smoke.jsonl` and are never analysed)

Run condition `sym` and condition `c1` for the special owner, size S, rep 0, both learners, with the transformer capped at 300 steps.

Pass criteria, all required:
- the transformer's loss falls by at least 30% from its first 20-step average;
- all probes return 8 finite log-probabilities;
- the n-gram C1 run chooses the special owner. It is deterministic and must succeed.

The smoke output may report the transformer C1 choice, because C1 is a control and not the tested prediction. It MUST NOT report main-condition hits beyond the single smoke run.

If the smoke test fails, stop and report. If it passes, write the freeze and start the full run.

## 11. Analysis (`analyze.py`)

**Audit first.** Report pass or fail for each item. If any item fails, the verdict is "AUDIT FAILED — do not interpret", with no hit rates shown.

1. Every result line carries the same freeze digest, and the freeze still verifies.
2. `audit_build.json` shows all build checks passed.
3. The plan is complete: every planned ID is present exactly once; there are no duplicates or unplanned IDs; errors are listed.
4. Seeds are unique.
5. The n-gram tie rate is reported, and ties were broken only by the seeded generator.

**Statistics.** Chance is p₀ = 1/8.

- **Primary test, per learner.** On `sym`, pooled over sizes (120 runs): hits = runs whose choice equals their owner. Exact one-sided binomial test against p₀. Also report per size, as secondary.
- **Dependence, per learner.** Permutation test (`mi_permutations`) of the mutual information between owner and choice on `sym`.
- **Hidden-state probe, transformer only.** Logistic regression predicting owner from the hidden vector on `sym`. Grouped 5-fold cross-validation with groups = rep. Significance by permutation test (`probe_permutations`) respecting groups.
- **C1, per learner.** 15 runs pooled over sizes: exact one-sided binomial test against p₀.
- **C2, per learner.** Same as C1. Reported only.

**Verdict, per learner, at α = 0.01:**

| Main condition (primary, dependence and probe tests all non-significant = "at chance") | C1 | Verdict |
| --- | --- | --- |
| At chance | Significant | PREDICTION HOLDS; apparatus validated |
| At chance | Not significant | INCONCLUSIVE: probe insensitive |
| Any test significant, audit passed | — | FALSIFIER: exact limit fails |

C2 is reported separately. Recovered: the learner derives its location when the records make it derivable. At chance while C1 is recovered: the learner lacks the capacity for a three-step derivation.

**Output.** `report.md` containing:
- freeze digest, hardware and total time;
- the audit;
- tokens per book;
- every statistic above, with its p-value;
- the verdict per learner;
- the list of errors.

Also write merged results to `results/results_all.jsonl`.

## 12. Implementation acceptance tests (run before the smoke test)

1. The generator is deterministic: two builds with the same config produce byte-identical books and vocabulary.
2. All build checks pass, and a deliberately corrupted `sym` book (one line altered) makes check 1 fail.
3. The n-gram model on the size-S `c1` book chooses the special owner, and on every size-S `sym` book it has a tie among all 8 candidates.
4. The sharding covers the plan exactly once across shards.
5. Resume works: kill a shard mid-run, restart it, and confirm no ID is duplicated.
6. `analyze.py` refuses to output hits on an incomplete plan.

## 13. Expected cost

- Books: from roughly 10⁵ tokens (S) to a few million tokens (L). Record the actual counts.
- The transformer is about 10M parameters. On the 4060 Ti, expect minutes per large-size run.
- The whole plan: under a day across both machines.
- Disk: books plus results, well under 1 GB.

## 14. What to return to the owner

`report.md`, `FREEZE.json`, `audit_build.json`, `results_all.jsonl`, and the smoke-test output.

## 15. What must not be done

- Generating or editing any book text with a language model.
- Using any pretrained model or tokenizer.
- Reading, printing or plotting main-condition hits before the plan is complete and the audit has passed.
- Changing anything in the freeze after the full run starts.
- Keeping the project on a Windows-mounted path.
- Saving model checkpoints or per-step logs to disk.
- Re-running the main condition with different settings to get a different result.
