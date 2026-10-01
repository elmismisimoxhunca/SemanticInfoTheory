"""Prespecified world-level tests. No selection over questions/checkpoints."""
import numpy as np
from scipy.stats import t
from common import CONFIG


def summarize(values,mu=0.):
    x=np.asarray(values,dtype=float)
    if len(x)<2 or not np.isfinite(x).all(): raise ValueError('Need >=2 finite worlds')
    mean=float(x.mean());se=float(x.std(ddof=1)/np.sqrt(len(x)))
    if se==0:
        p=0. if mean>mu else 1.
        two=0. if mean!=mu else 1.
    else:
        statistic=(mean-mu)/se
        p=float(t.sf(statistic,len(x)-1))
        two=float(2*t.sf(abs(statistic),len(x)-1))
    half=float(t.ppf(1-CONFIG['alpha'],len(x)-1)*se)
    return {'mean':mean,'worlds':len(x),'se':se,'p_greater':p,'p_two_sided':two,'ci98':[mean-half,mean+half]}


def equivalent(values):
    out=summarize(values,.5)
    lo,hi=CONFIG['equivalence_bounds']
    out['equivalent']=out['ci98'][0]>lo and out['ci98'][1]<hi
    return out


def decisions(rates):
    a=CONFIG['alpha'];gate=CONFIG['capability_gate']
    conditions=CONFIG['conditions']
    cap={c:all(np.mean(rates[c][f])>=gate for f in ['stated_membership','stated_kind','stated_conclusion']) for c in conditions}
    above=summarize(rates['consistent']['neptune'],.5)
    difference=summarize(np.asarray(rates['consistent']['neptune'])-np.asarray(rates['scrambled']['neptune']))
    independent={c:equivalent(rates[c]['independent']) for c in conditions}
    leakage=any(v['p_greater']<a for v in independent.values())
    if not all(cap.values()): verdict='Capability control failed: central comparison inconclusive.'
    elif above['p_greater']<a and difference['p_greater']<a:
        if all(v['equivalent'] for v in independent.values()): verdict='Supports the central dissociation in this operational task.'
        else: verdict='Example-specific recovery; independent equivalence not established.'
    elif above['p_greater']<a: verdict='Recovery signal without established worked-example effect.'
    else: verdict='Direct recovery not established within this learner/procedure/budget.'
    if leakage: verdict='Independent-recovery warning: investigate leakage/independence before interpreting. '+verdict
    return {'capability':cap,'neptune_above_chance':above,'paired_neptune_difference':difference,
            'independent':independent,'independence_warning':leakage,'verdict':verdict}
