"""Prospective full-conjunction simulation, never reads neural outcomes.
Run from E19b: ../.venv/bin/python power.py > <parent-owned power report>.
"""
import argparse
import json
import numpy as np
from scipy.stats import t
try:
    from .statistics_plan import WORLDS, ALPHA, MARGIN
except ImportError:
    from statistics_plan import WORLDS, ALPHA, MARGIN

SEED = 2026101902
SCENARIOS = (
    dict(name='modest_shared', accuracy=.65, world_sd=.10, encoding_sd=.04, bias=0., overlap=.80, gate=.98),
    dict(name='moderate_shared', accuracy=.80, world_sd=.10, encoding_sd=.04, bias=0., overlap=.80, gate=.98),
    dict(name='strong_shared', accuracy=.90, world_sd=.07, encoding_sd=.03, bias=0., overlap=.80, gate=.98),
    dict(name='moderate_independent_errors', accuracy=.80, world_sd=.10, encoding_sd=.04, bias=0., overlap=0., gate=.98),
    dict(name='encoding_bias', accuracy=.80, world_sd=.10, encoding_sd=.04, bias=-.09, overlap=.80, gate=.98),
    dict(name='heterogeneous', accuracy=.80, world_sd=.18, encoding_sd=.10, bias=0., overlap=.50, gate=.98),
    dict(name='borderline_capability', accuracy=.85, world_sd=.08, encoding_sd=.03, bias=0., overlap=.80, gate=.905),
    dict(name='chance_negative_control', accuracy=.50, world_sd=.10, encoding_sd=.04, bias=0., overlap=.80, gate=.98),
)


def _paired_rates(rng, p, q, overlap, items=128):
    # P(both correct) interpolates independent errors and maximal shared errors.
    both = p*q + overlap*(np.minimum(p,q)-p*q)
    n11 = rng.binomial(items,both)
    n10 = rng.binomial(items-n11, np.clip(np.divide(p-both,1-both,out=np.zeros_like(p),where=both<1),0,1))
    remaining = 1-p
    n01 = rng.binomial(items-n11-n10,np.clip(np.divide(q-both,remaining,out=np.zeros_like(p),where=remaining>0),0,1))
    return (n11+n10)/items, (n11+n01)/items, 1-(n10+n01)/items


def simulate(simulations=20000, seed=SEED):
    if type(simulations) is not int or simulations < 2:
        raise ValueError('At least two simulations required')
    rng = np.random.default_rng(seed)
    critical = t.ppf(1-ALPHA,WORLDS-1)
    def greater(x,mu=0.):
        return x.mean(axis=1)-mu > critical*x.std(axis=1,ddof=1)/np.sqrt(WORLDS)
    results = []
    for scenario in SCENARIOS:
        shape = (simulations,WORLDS)
        shared = rng.normal(size=shape)
        rates, agreements = [], []
        for _arm in ('R','S'):
            difficulty = scenario['world_sd']*(np.sqrt(.5)*shared+np.sqrt(.5)*rng.normal(size=shape))
            p = np.clip(scenario['accuracy']+difficulty,0,1)
            q = np.clip(p+scenario['bias']+rng.normal(0,scenario['encoding_sd'],shape),0,1)
            a,b,ag = _paired_rates(rng,p,q,scenario['overlap'])
            rates.append((a,b)); agreements.append(ag)
        up = np.clip(.5+rng.normal(0,.05,shape),0,1)
        uq = np.clip(up+rng.normal(0,.04,shape),0,1)
        urates = _paired_rates(rng,up,uq,scenario['overlap'])[:2]
        superiority = np.ones(simulations,dtype=bool)
        for enc in range(2):
            r,s,u = rates[0][enc],rates[1][enc],urates[enc]
            superiority &= greater(r,.5)&greater(s,.5)&greater(r-u)&greater(s-(1-u))
        equiv, agreement = np.ones(simulations,dtype=bool),np.ones(simulations,dtype=bool)
        for arm in range(2):
            delta = rates[arm][1]-rates[arm][0]
            half = critical*delta.std(axis=1,ddof=1)/np.sqrt(WORLDS)
            equiv &= (delta.mean(axis=1)-half > -MARGIN)&(delta.mean(axis=1)+half < MARGIN)
            agreement &= greater(agreements[arm],.75)
        gates = np.ones(simulations,dtype=bool)
        # Shared world capability term links the 18 gates; residual cell noise remains.
        gate_shared = rng.normal(0,.015,shape)
        for _enc in range(2):
            for _arm in range(3):
                for items in (256,256,128):
                    probability = np.clip(scenario['gate']+gate_shared+rng.normal(0,.01,shape),0,1)
                    gates &= (rng.binomial(items,probability)/items).mean(axis=1) >= .90
        full = superiority&equiv&agreement&gates
        probability = float(full.mean())
        # Wilson interval remains informative for zero/all simulated successes.
        z = 1.959963984540054
        denominator = 1+z*z/simulations
        center = (probability+z*z/(2*simulations))/denominator
        half = z*np.sqrt(probability*(1-probability)/simulations+z*z/(4*simulations**2))/denominator
        results.append(dict(assumptions=scenario, full_conjunction_power=probability,
                            monte_carlo_ci95=[max(0.,float(center-half)),min(1.,float(center+half))],
                            monte_carlo_se=float(np.sqrt(probability*(1-probability)/simulations)),
                            component_probabilities=dict(eight_superiority=float(superiority.mean()),
                            both_equivalence=float(equiv.mean()),both_agreement=float(agreement.mean()),
                            all_18_gates=float(gates.mean()))))
    return dict(worlds=WORLDS,simulations_per_scenario=simulations,seed=seed,alpha=ALPHA,
                assumptions='Hypothetical bounded Gaussian world propensities; R/S share correlation .5 before clipping. Emoji propensity adds stated bias and independent encoding SD. Conditional paired Bernoulli correctness has joint probability pq+overlap*(min(p,q)-pq); independent items within world only for simulation. U R/S scores exactly complementary; U world SD .05, encoding SD .04. Gates use shared world SD .015 and independent cell SD .01, clipped probabilities, binomial A/B 256 and C 128. Gate difficulty independent of context difficulty. These assumptions are not outcomes or fitted estimates.',
                limitations='Conditional scenario power, not guarantees or evidence. Clipping alters nominal means/SDs. Error-overlap and between-world heterogeneity matter. No world-count or main-outcome adaptation.',scenarios=results)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--simulations',type=int,default=20000)
    args = parser.parse_args()
    print(json.dumps(simulate(args.simulations),indent=2))
