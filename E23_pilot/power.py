"""Prospective world-level power; hypothetical effects only, never training results."""
import json
from pathlib import Path
import numpy as np
from scipy.stats import t


def assess(n=16, simulations=20000):
    rng = np.random.default_rng(2026092901)
    out = {'worlds': n, 'simulations': simulations, 'alpha': .01,
           'assumptions': 'Normal iid world differences; normal iid independent-world accuracy. Not guaranteed power.',
           'paired_superiority': [], 'independent_equivalence': []}
    critical = t.ppf(.99, n-1)
    for sd in (.05, .10, .15):
        for effect in (0., .05, .10, .15):
            x = rng.normal(effect, sd, (simulations, n))
            statistic = x.mean(1) / (x.std(1, ddof=1) / np.sqrt(n))
            out['paired_superiority'].append({'mean_gain': effect, 'world_difference_sd': sd,
                                              'rejection_rate': float((statistic > critical).mean())})
    for sd in (.04, .08, .12):
        for mean in (.5, .55, .6):
            x = rng.normal(mean, sd, (simulations, n))
            half = critical*x.std(1, ddof=1)/np.sqrt(n)
            equivalence = (x.mean(1)-half > .4) & (x.mean(1)+half < .6)
            out['independent_equivalence'].append({'mean_accuracy': mean, 'world_sd': sd,
                                                   'equivalence_rate': float(equivalence.mean())})
    return out


if __name__ == '__main__':
    result=assess()
    Path(__file__).with_name('power_assessment.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
