"""Prospective scenarios for ALL FOUR tests, with U_S=1-U_R exactly."""
import numpy as np
from scipy.stats import t
from common import CONFIG,ROOT,write_json


def simulate(simulations=20000):
    rng=np.random.default_rng(2026100107);n=CONFIG['worlds'];critical=t.ppf(.99,n-1)
    results=[]
    # Gaussian world heterogeneity clipped to rates and rounded to 128 questions.
    # R and S include a shared difficulty term. U's two reference scores are complements.
    for rho in (0.,.5):
        for sd in (.05,.10,.15):
            for effect in (0.,.05,.10,.15,.25):
                shared=rng.normal(size=(simulations,n))
                r=.5+effect+sd*(np.sqrt(rho)*shared+np.sqrt(1-rho)*rng.normal(size=shared.shape))
                s=.5+effect+sd*(np.sqrt(rho)*shared+np.sqrt(1-rho)*rng.normal(size=shared.shape))
                u=.5+rng.normal(0,.05,size=shared.shape)
                r,s,u=[np.round(np.clip(x,0,1)*128)/128 for x in (r,s,u)]
                contrasts=np.stack([r-.5,s-.5,r-u,s-(1-u)],axis=2)
                se=contrasts.std(axis=1,ddof=1)/np.sqrt(n)
                mean=contrasts.mean(axis=1)
                statistics=np.divide(mean,se,out=np.where(mean>0,np.inf,-np.inf),where=se>0)
                passed=statistics>critical
                results.append({'structured_mean_gain':effect,'structured_world_sd':sd,'R_S_correlation':rho,
                                'U_world_sd':.05,'joint_pass_probability_conditional_on_gates':float(passed.all(axis=1).mean()),
                                'individual_pass_probabilities':passed.mean(axis=0).tolist()})
    return {'worlds':n,'simulations_per_scenario':simulations,'seed':2026100107,'alpha':.01,
            'scope':'Hypothetical joint world-rate scenarios, not model outcomes or guaranteed power. Gates assumed passed; unconditional success can only be lower. No world-count adaptation after outcomes.',
            'tests':['R>.5','S>.5','R-U_R>0','S-U_S>0'],'scenarios':results}


if __name__=='__main__':
    result=simulate();write_json(ROOT/'power_assessment.json',result)
    for row in result['scenarios']:
        if row['structured_world_sd']==.10:print(row)
