"""Frozen E19b world-unit intersection-union decision; no pooled items."""
from collections.abc import Mapping
from numbers import Real
import numpy as np
from scipy.stats import t

WORLDS = 16
ALPHA = .01
MARGIN = .10
ENCODINGS = ('prose', 'emoji')
CONDITIONS = ('R', 'S', 'U')
FAMILIES = ('context', 'direct', 'stated_A', 'stated_B', 'stated_C')


def summarize(values, mu=0.):
    x = np.asarray(values, dtype=float)
    if x.ndim != 1 or len(x) < 2 or not np.isfinite(x).all():
        raise ValueError('Need finite independent-world values')
    mean = float(x.mean())
    se = float(x.std(ddof=1) / np.sqrt(len(x)))
    p = float(t.sf((mean-mu)/se, len(x)-1)) if se else float(mean <= mu)
    half = float(t.ppf(1-ALPHA, len(x)-1)*se)
    return dict(mean=mean, se=se, worlds=len(x), p_greater=p,
                ci98=[mean-half, mean+half])


def equivalence(values):
    result = summarize(values)
    mean, se = result['mean'], result['se']
    df = result['worlds']-1
    lower = float(t.sf((mean+MARGIN)/se, df)) if se else float(mean <= -MARGIN)
    upper = float(t.cdf((mean-MARGIN)/se, df)) if se else float(mean >= MARGIN)
    result.update(p_lower=lower, p_upper=upper, margin=MARGIN,
                  passed=lower < ALPHA and upper < ALPHA and
                  result['ci98'][0] > -MARGIN and result['ci98'][1] < MARGIN)
    return result


def _rate(value):
    if isinstance(value, (bool, np.bool_)) or not isinstance(value, Real):
        raise ValueError('Rate must be a numeric scalar')
    value = float(value)
    if not np.isfinite(value) or not 0 <= value <= 1:
        raise ValueError('Rate outside [0,1]')
    return value


def decide(world_rows, agreement_rows):
    """Only final checkpoint rows; upstream audit certifies item alignment/96 runs."""
    if not isinstance(world_rows, (list, tuple)) or not isinstance(agreement_rows, (list, tuple)):
        raise ValueError('Rows must be explicit lists or tuples')
    groups = {}
    for row in world_rows:
        if not isinstance(row, Mapping) or not {'world','encoding','condition','rates'} <= row.keys():
            raise ValueError('Malformed world row')
        if not isinstance(row['rates'], Mapping) or any(
                ref not in row['rates'] or not isinstance(row['rates'][ref], Mapping) or
                not set(FAMILIES) <= row['rates'][ref].keys() for ref in ('R','S')):
            raise ValueError('Missing reference or family rates')
        key = (row['world'], row['encoding'], row['condition'])
        if type(key[0]) is not int or key[0] not in range(WORLDS) or key[1] not in ENCODINGS or key[2] not in CONDITIONS or key in groups:
            raise ValueError('Invalid or duplicate world/encoding/condition')
        rates = {ref: {f: _rate(row['rates'][ref][f]) for f in FAMILIES} for ref in ('R','S')}
        for f in ('context', 'direct'):
            if not np.isclose(rates['R'][f]+rates['S'][f], 1., atol=1e-12, rtol=0):
                raise ValueError('Complementary reference rates required')
        for f in FAMILIES[2:]:
            if rates['R'][f] != rates['S'][f]:
                raise ValueError('Stated rates cannot depend on scoring reference')
        groups[key] = rates
    if len(groups) != WORLDS*6:
        raise ValueError('Need all 96 final world/encoding/condition rows')
    agreements = {}
    for row in agreement_rows:
        if not isinstance(row, Mapping) or not {'world','condition','agreement'} <= row.keys():
            raise ValueError('Malformed agreement row')
        key = (row['world'], row['condition'])
        if type(key[0]) is not int or key[0] not in range(WORLDS) or key[1] not in ('R','S') or key in agreements:
            raise ValueError('Invalid or duplicate agreement row')
        agreements[key] = _rate(row['agreement'])
    if len(agreements) != WORLDS*2:
        raise ValueError('Need 32 aligned context agreement rows')
    def rate(enc, arm, ref, family='context'):
        return np.array([groups[w,enc,arm][ref][family] for w in range(WORLDS)])
    tests, gates, gate_means = {}, {}, {}
    for enc in ENCODINGS:
        r, s, u = rate(enc,'R','R'), rate(enc,'S','S'), rate(enc,'U','R')
        tests[enc] = {'R_above_chance': summarize(r,.5), 'S_above_chance': summarize(s,.5),
                      'R_minus_U_on_R': summarize(r-u), 'S_minus_U_on_S': summarize(s-(1-u))}
        gate_means[enc] = {a: {f: float(rate(enc,a,'R',f).mean()) for f in FAMILIES[2:]} for a in CONDITIONS}
        gates[enc] = {a: {f: v >= .90 for f,v in fs.items()} for a,fs in gate_means[enc].items()}
    eq = {a: equivalence(rate('emoji',a,a)-rate('prose',a,a)) for a in ('R','S')}
    agree = {a: summarize([agreements[w,a] for w in range(WORLDS)],.75) for a in ('R','S')}
    # Agreement and accuracy differences must be compatible for aligned binary choices.
    for a in ('R','S'):
        p, e = rate('prose',a,a), rate('emoji',a,a)
        ag = np.array([agreements[w,a] for w in range(WORLDS)])
        if np.any(ag > 1-np.abs(p-e)+1e-12) or np.any(ag < np.abs(p+e-1)-1e-12):
            raise ValueError('Agreement incompatible with aligned binary accuracies')
    passes = {enc: {k: v['p_greater'] < ALPHA for k,v in ts.items()} for enc,ts in tests.items()}
    passed = (all(v for ts in passes.values() for v in ts.values()) and
              all(v for arms in gates.values() for fs in arms.values() for v in fs.values()) and
              all(v['passed'] for v in eq.values()) and all(v['p_greater'] < ALPHA for v in agree.values()))
    return dict(tests=tests, test_passes=passes, gates=gates, gate_means=gate_means,
                equivalence=eq, agreement=agree, conjunction_pass=bool(passed),
                world_rows=world_rows, agreement_rows=agreement_rows,
                mismatch_rows=[dict(world=w,condition=a,mismatch=1-agreements[w,a]) for w in range(WORLDS) for a in ('R','S')],
                reading=('Full conjunction supports bounded body-dependent extraction and cross-encoding stability.' if passed else 'Full E19b conjunction not established; components are descriptive only.'),
                partial_results_policy='ONE conjunction; no partial discoveries, U independence, exact identity, universality or semantic-load claim.')
