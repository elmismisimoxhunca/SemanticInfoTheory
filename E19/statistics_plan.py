"""World-level intersection-union test; never pooled question significance."""
import numpy as np
from scipy.stats import t
from common import CONFIG


def summarize(values,mu=0.):
    x=np.asarray(values,dtype=float)
    if x.ndim!=1 or len(x)<2 or not np.isfinite(x).all():raise ValueError('Need finite independent-world rates')
    mean=float(x.mean());se=float(x.std(ddof=1)/np.sqrt(len(x)))
    p=float(t.sf((mean-mu)/se,len(x)-1)) if se>0 else (0. if mean>mu else 1.)
    half=float(t.ppf(1-CONFIG['alpha'],len(x)-1)*se)
    return {'mean':mean,'se':se,'worlds':len(x),'p_greater':p,'ci98':[mean-half,mean+half]}


def decide(world_rows):
    groups={a:{} for a in CONFIG['conditions']}
    for row in world_rows:
        a,w=row['condition'],row['world']
        if w in groups[a]:raise ValueError('Duplicate world/arm')
        groups[a][w]=row
    worlds=sorted(groups['R'])
    if len(worlds)!=CONFIG['worlds'] or any(sorted(g)!=worlds for g in groups.values()):raise ValueError('Incomplete triplets')
    rate=lambda arm,reference,family:np.array([groups[arm][w]['rates'][reference][family] for w in worlds])
    tests={'R_above_chance':summarize(rate('R','R','context'),.5),
           'S_above_chance':summarize(rate('S','S','context'),.5),
           'R_minus_U_on_R':summarize(rate('R','R','context')-rate('U','R','context')),
           'S_minus_U_on_S':summarize(rate('S','S','context')-rate('U','S','context'))}
    gates={a:{f:float(rate(a,'R',f).mean())>=CONFIG['capability_gate'] for f in ['stated_A','stated_B','stated_C']} for a in groups}
    gates_pass=all(all(v.values()) for v in gates.values())
    passes={k:v['p_greater']<CONFIG['alpha'] for k,v in tests.items()}
    if not gates_pass:reading='Stated capability gate failed; primary interpretation limited.'
    elif all(passes.values()):reading='Supports body-dependent rule extraction within the declared finite family.'
    elif passes['R_above_chance'] and passes['S_above_chance']:reading='Both structured arms show recovery; conjunction against controls not established.'
    elif passes['R_above_chance'] or passes['S_above_chance']:reading='Asymmetric recovery signal; full E19 criterion not established.'
    else:reading='Rule extraction not established for this learner/presentation/budget.'
    return {'tests':tests,'gates':gates,'test_passes':passes,'conjunction_pass':gates_pass and all(passes.values()),'reading':reading,
            'partial_results_policy':'Partial threshold patterns are descriptive, not separately confirmed discoveries; only the four-test conjunction is inferential.'}
