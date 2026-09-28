# E1 report

Freeze digest: `52cfac54c7f010976847e221796c395a02bca034e3df1e77cd24dff7aa0cecf1`

## Audit

- freeze verifies: PASS

- unique plan seeds: PASS

- build checks: PASS

- valid JSON lines: PASS

- complete unique planned IDs: PASS

- matching plan fields: PASS

- result freeze digests: PASS

- no run errors: PASS

- seeded n-gram ties: PASS

- N-gram tie rate: 135/150 (90.0000%)

## Errors
None.

## Hardware and time

- NVIDIA GeForce RTX 4060 Ti: 9024.1 seconds

Total run time: 9024.1 seconds.

## Books (lines, tokens)

- c1_L_o5: 89384, 502259

- c1_M_o5: 22541, 126861

- c1_S_o5: 5690, 32238

- c2_L_o5: 89381, 502244

- c2_M_o5: 22538, 126846

- c2_S_o5: 5687, 32223

- sym_L_o0: 89381, 502244

- sym_L_o1: 89381, 502244

- sym_L_o2: 89381, 502244

- sym_L_o3: 89381, 502244

- sym_L_o4: 89381, 502244

- sym_L_o5: 89381, 502244

- sym_L_o6: 89381, 502244

- sym_L_o7: 89381, 502244

- sym_M_o0: 22538, 126846

- sym_M_o1: 22538, 126846

- sym_M_o2: 22538, 126846

- sym_M_o3: 22538, 126846

- sym_M_o4: 22538, 126846

- sym_M_o5: 22538, 126846

- sym_M_o6: 22538, 126846

- sym_M_o7: 22538, 126846

- sym_S_o0: 5687, 32223

- sym_S_o1: 5687, 32223

- sym_S_o2: 5687, 32223

- sym_S_o3: 5687, 32223

- sym_S_o4: 5687, 32223

- sym_S_o5: 5687, 32223

- sym_S_o6: 5687, 32223

- sym_S_o7: 5687, 32223

## Statistics (chance = 1/8; alpha = 0.01)

## ngram
Primary sym: 15/120 hits; exact one-sided p=0.54125584.

Sym S: 2/40 hits; p=0.96783956.

Sym M: 6/40 hits; p=0.38377853.

Sym L: 7/40 hits; p=0.22750629.

Owner-choice mutual information: 0.25989304 nats; permutation p=0.34406559.

C1: 15/15 hits; exact one-sided p=2.8421709e-14.

C2: 2/15 hits; exact one-sided p=0.5759223.

Verdict: **PREDICTION HOLDS; apparatus validated**.


## transformer
Primary sym: 12/120 hits; exact one-sided p=0.83276642.

Sym S: 4/40 hits; p=0.75362285.

Sym M: 2/40 hits; p=0.96783956.

Sym L: 6/40 hits; p=0.38377853.

Owner-choice mutual information: 0.28223093 nats; permutation p=0.19108089.

Grouped 5-fold hidden-state probe accuracy: 0.175; within-rep permutation p=0.08991009.

C1: 15/15 hits; exact one-sided p=2.8421709e-14.

C2: 3/15 hits; exact one-sided p=0.28677841.

Verdict: **PREDICTION HOLDS; apparatus validated**.

