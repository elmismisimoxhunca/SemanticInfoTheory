# E1a report — owner-authorized audit-only exception

See [`AUDIT_EXCEPTION.md`](AUDIT_EXCEPTION.md) for authorization, the exact bug, immutable input hashes, and interpretation limits.

Freeze digest: `54ea554f31c8431b698f9361711b7e806f9fe5931f7127e05e7fad6769963ce9`

## Audit

- Original frozen completeness check: FAIL (known `Counter(expected)` software bug; preserved in `report_e1a_original_audit_failed.md`).

- Corrected ID-count check (`Counter(expected.keys())`): PASS (90 unique planned IDs; no missing, duplicate, or unplanned IDs).

- frozen inputs verify: PASS

- build checks: PASS

- unique seeds and IDs: PASS

- valid result JSON: PASS

- matching plan fields: PASS

- result freeze digests: PASS

- no run errors: PASS

- finite and seeded probes: PASS

## Errors
None.

## Hardware and time

- NVIDIA GeForce RTX 4060 Ti: 6385.2 seconds

Total run time: 6385.2 seconds.

## Books (lines, tokens)

- c1a_L: 89599, 504373

- c1a_M: 22756, 128975

- c1a_S: 5905, 34352

- k0_L: 89597, 504356

- k0_M: 22754, 128958

- k0_S: 5903, 34335

- k128_L: 91645, 522788

- k128_M: 24802, 147390

- k128_S: 7951, 52767

- k32_L: 90109, 508964

- k32_M: 23266, 133566

- k32_S: 6415, 38943

- k8_L: 89725, 505508

- k8_M: 22882, 130110

- k8_S: 6031, 35487

- s128_L: 91645, 522788

- s128_M: 24802, 147390

- s128_S: 7951, 52767

## Statistics (one-sided; alpha = 0.01)

Chance is 1/8 for narrator probes and 1/3 for held-out probes.

### k0
Narrator recovered: 0/15; exact binomial p=1. Held-out recovered: 81/240; exact binomial p=0.4696995.

S (descriptive): narrator 0/5, held-out 27/80; mean target log-probability margin: narrator -0.71515, held-out -0.29359.

M (descriptive): narrator 0/5, held-out 30/80; mean target log-probability margin: narrator -1.09002, held-out -0.28439.

L (descriptive): narrator 0/5, held-out 24/80; mean target log-probability margin: narrator -1.12950, held-out -0.49060.

### k8
Narrator recovered: 1/15; exact binomial p=0.86506619. Held-out recovered: 88/240; exact binomial p=0.15228508.

S (descriptive): narrator 0/5, held-out 28/80; mean target log-probability margin: narrator -0.95538, held-out -0.36406.

M (descriptive): narrator 0/5, held-out 34/80; mean target log-probability margin: narrator -1.28752, held-out -0.24966.

L (descriptive): narrator 1/5, held-out 26/80; mean target log-probability margin: narrator -0.94564, held-out -0.44422.

### k32
Narrator recovered: 1/15; exact binomial p=0.86506619. Held-out recovered: 66/240; exact binomial p=0.97784848.

S (descriptive): narrator 0/5, held-out 21/80; mean target log-probability margin: narrator -0.90025, held-out -0.38247.

M (descriptive): narrator 0/5, held-out 21/80; mean target log-probability margin: narrator -0.72024, held-out -0.32973.

L (descriptive): narrator 1/5, held-out 24/80; mean target log-probability margin: narrator -0.83401, held-out -0.38944.

### k128
Narrator recovered: 1/15; exact binomial p=0.86506619. Held-out recovered: 76/240; exact binomial p=0.72950462.

S (descriptive): narrator 0/5, held-out 29/80; mean target log-probability margin: narrator -0.88424, held-out -0.21888.

M (descriptive): narrator 0/5, held-out 22/80; mean target log-probability margin: narrator -0.87885, held-out -0.27957.

L (descriptive): narrator 1/5, held-out 25/80; mean target log-probability margin: narrator -0.95131, held-out -0.36435.

### s128
Narrator recovered: 1/15; exact binomial p=0.86506619. Held-out recovered: 80/240; exact binomial p=0.52426058.

S (descriptive): narrator 1/5, held-out 26/80; mean target log-probability margin: narrator -0.63233, held-out -0.25911.

M (descriptive): narrator 0/5, held-out 26/80; mean target log-probability margin: narrator -0.94912, held-out -0.27737.

L (descriptive): narrator 0/5, held-out 28/80; mean target log-probability margin: narrator -1.09064, held-out -0.46797.

### c1a
Narrator recovered: 15/15; exact binomial p=2.8421709e-14. Held-out recovered: 80/240; exact binomial p=0.52426058.

S (descriptive): narrator 5/5, held-out 26/80; mean target log-probability margin: narrator 6.76299, held-out -0.29755.

M (descriptive): narrator 5/5, held-out 27/80; mean target log-probability margin: narrator 4.09566, held-out -0.36005.

L (descriptive): narrator 5/5, held-out 27/80; mean target log-probability margin: narrator 5.18458, held-out -0.29216.

## Fixed contrasts
C1a narrator validity: exact p=2.8421709e-14. Primary narrator k128 > s128: one-sided Fisher p=0.75862069. K-condition narrator trend (scores 0,1,2,3): one-sided Cochran–Armitage p=0.21338837. Held-out k128 > s128: one-sided Fisher p=0.68692461.

## Reading
The learner cannot induce the rule at this scale: a capacity limit.

## Consequence for E3
E3 needs longer training, the grokking regime, and E4’s stepwise probe as central.
