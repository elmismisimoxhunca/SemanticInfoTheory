# E19 report

Freeze: `51d8dc853593e0e3a3fbc30f0fea1cdafe89b81447937857c8045f9d5de79ff3`

Audit: PASS, 48 runs / 16 triplets.

Completed-run training time: 39.92 GPU-hours.

## Final checkpoint

| Arm / scoring reference | Context | Direct | Stated A | Stated B | Stated C |

|---|---:|---:|---:|---:|---:|

| R / R | 89.844% | 66.309% | 99.976% | 100.000% | 100.000% |

| S / S | 87.256% | 66.357% | 100.000% | 100.000% | 99.951% |

| U / R | 50.439% | 50.098% | 100.000% | 100.000% | 100.000% |

| U / S | 49.561% | 49.902% | 100.000% | 100.000% | 100.000% |

## Frozen conjunction

**Supports body-dependent rule extraction within the declared finite family.**

All gates and four tests pass: True.

- R_above_chance: mean=0.89844; p=8.7140412e-13; 98% interval=[0.8486693723331662, 0.9482056276668338].

- S_above_chance: mean=0.87256; p=2.6816296e-11; 98% interval=[0.8135226165160591, 0.9315945709839409].

- R_minus_U_on_R: mean=0.39404; p=3.7400693e-12; 98% interval=[0.33961423984813555, 0.44847169765186445].

- S_minus_U_on_S: mean=0.37695; p=4.663372e-11; 98% interval=[0.31485208030351364, 0.43905416969648636].

Capability gates: {'R': {'stated_A': True, 'stated_B': True, 'stated_C': True}, 'S': {'stated_A': True, 'stated_B': True, 'stated_C': True}, 'U': {'stated_A': True, 'stated_B': True, 'stated_C': True}}.

## Limits

Partial threshold patterns are descriptive, not separately confirmed discoveries; only the four-test conjunction is inferential.

Primary is context-assisted identity transfer, not context-free closure. All four input cells were exemplified. A learned four-entry table suffices; abstract algebraic discovery and uniqueness outside the declared family are not established.

U scored against complementary R and S references necessarily sums to one. This is not an independence-equivalence result. No external actuality or truth criterion is being tested.

This is a bounded test of body-dependent extraction, not a definition of meaning, a semantic quantity, universality across learners/encodings, or a Shannon-like law.

World-level rates, cell rates, margins, conditional probabilities, descriptive reversal and curves: results/analysis.json. No checkpoint was selected for its outcome.

## Provenance: owner-authorized early unblinding

After 5/48 runs, the owner explicitly authorized an early correctness preview. It was documented before inspecting outcomes in `EARLY_UNBLINDING_EXCEPTION.md`. Frozen inputs, training settings, tests and decision rules were not changed; nevertheless, this experiment was **not fully blinded through completion**. The freeze is local, not an external registration.
