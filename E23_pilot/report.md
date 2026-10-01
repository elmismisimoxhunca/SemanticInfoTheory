# E2/E3 pilot with E4 diagnostics

Freeze: `406a898e0d9907447560bc26ed7c8966b8041a36e98bfc8d158e31f90a9038c6`

Audit: PASS. All planned worlds and runs verified.

Total completed-run training time: 25.95 GPU hours.

## Final checkpoint, equally weighted worlds

| Family | Consistent | Scrambled |

|---|---:|---:|

| stated_membership | 99.967% | 99.984% |

| stated_kind | 100.000% | 100.000% |

| stated_conclusion | 100.000% | 100.000% |

| neptune | 50.635% | 50.439% |

| context_neptune | 55.908% | 54.346% |

| independent | 51.611% | 50.391% |

| context_independent | 50.781% | 51.221% |

| stepwise_neptune | 100.000% | 100.000% |

| full_chain_neptune | 100.000% | 100.000% |

| stepwise_independent | 50.732% | 48.633% |

| full_chain_independent | 50.732% | 48.633% |

## Prespecified decisions

**Direct recovery not established within this learner/procedure/budget.**

Consistent Neptune > .5: p=0.29497521.

Paired Neptune contrast: p=0.44059545.

Independent equivalence uses 98% world-level t intervals inside [40%,60%], not a nonsignificant test.

- consistent: mean 51.611%, interval [0.49180919217897, 0.54041737032103], equivalent=True; capability gate=True.

- scrambled: mean 50.391%, interval [0.48147965784702335, 0.5263328421529766], equivalent=True; capability gate=True.

## Interpretation limits

16 independent worlds with one paired initialization each; no pooling of questions as independent trials. Parametric world-level tests assume independent worlds and adequate mean approximation. Small effects may remain unresolved.

Descriptive consistent-arm diagnostic thresholds (>=90%): {'context_neptune': False, 'stepwise_neptune': True, 'full_chain_neptune': True}.

The stepwise orchestrator supplies the rule and uses model-chosen intermediate kinds. Its success demonstrates scaffolded retrieval, not latent rule induction. Context assistance supplies only visible premises. Neither diagnostic replaces the direct primary endpoint.

Classification is relative to the explicitly specified finite reference rule. A null result is not proof of independence or inability. Full world-level rates and descriptive curves: `results/analysis.json`.
