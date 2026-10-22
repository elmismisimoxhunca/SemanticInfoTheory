"""CPU-only synthetic tests; never opens outcomes or initializes a learner."""
import copy
import importlib.util
from pathlib import Path
import unittest
import sys
import numpy as np
from scipy.stats import t

PATH = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('e19b_statistics_test_target', PATH/'statistics_plan.py')
stats = importlib.util.module_from_spec(spec)
spec.loader.exec_module(stats)


def fixture():
    rows, agreements = [], []
    for world in range(16):
        for encoding in stats.ENCODINGS:
            for arm in stats.CONDITIONS:
                r = .875 if arm == 'R' else .125 if arm == 'S' else .5
                rates = {ref: dict(context=r if ref == 'R' else 1-r,
                                  direct=.5,stated_A=1.,stated_B=1.,stated_C=1.) for ref in ('R','S')}
                rows.append(dict(world=world,encoding=encoding,condition=arm,rates=rates))
        agreements.extend(dict(world=world,condition=a,agreement=.875) for a in ('R','S'))
    return rows, agreements


class StatisticsTests(unittest.TestCase):
    def test_complete_conjunction(self):
        result = stats.decide(*fixture())
        self.assertTrue(result['conjunction_pass'])
        self.assertEqual(sum(map(len,result['tests'].values())),8)
        self.assertEqual(len(result['mismatch_rows']),32)
        self.assertEqual(result['mismatch_rows'][0]['mismatch'],.125)

    def test_gate_inclusive_and_any_failure_blocks(self):
        rows, ag = fixture()
        for row in rows:
            for ref in ('R','S'):
                row['rates'][ref]['stated_C'] = .9
        self.assertTrue(stats.decide(rows,ag)['conjunction_pass'])
        rows[0]['rates']['R']['stated_C'] = rows[0]['rates']['S']['stated_C'] = .89
        self.assertFalse(stats.decide(rows,ag)['conjunction_pass'])

    def test_same_accuracy_not_agreement(self):
        rows, ag = fixture()
        for row in ag:
            row['agreement'] = .75
        self.assertFalse(stats.decide(rows,ag)['conjunction_pass'])

    def test_superiority_in_each_encoding_required(self):
        rows, ag = fixture()
        for row in rows:
            if row['encoding'] == 'emoji':
                row['rates']['R']['context'] = row['rates']['S']['context'] = .5
        for row in ag:
            row['agreement'] = .5
        self.assertFalse(stats.decide(rows,ag)['conjunction_pass'])

    def test_equivalence_strict_boundaries_and_uncertainty(self):
        for value in (-.1,.1):
            self.assertFalse(stats.equivalence([value]*16)['passed'])
        self.assertTrue(stats.equivalence([0.]*16)['passed'])
        self.assertFalse(stats.equivalence([-.3,.3]*8)['passed'])
        self.assertEqual(stats.summarize([.75]*16,.75)['p_greater'],1.)

    def test_t_summary_matches_reference(self):
        x = np.linspace(.7,.95,16)
        result = stats.summarize(x,.5)
        se = x.std(ddof=1)/4
        self.assertAlmostEqual(result['p_greater'], t.sf((x.mean()-.5)/se,15))
        self.assertAlmostEqual(result['ci98'][1],x.mean()+t.ppf(.99,15)*se)

    def test_fail_closed_incomplete_duplicate_unknown_world(self):
        rows, ag = fixture()
        for bad_rows,bad_ag in ((rows[:-1],ag),(rows+[rows[0]],ag),(rows,ag[:-1]),(rows,ag+[ag[0]])):
            with self.assertRaises(ValueError):
                stats.decide(bad_rows,bad_ag)
        rows[0]['world'] = -1
        with self.assertRaises(ValueError):
            stats.decide(rows,ag)

    def test_invalid_rates_and_inconsistent_choices(self):
        for value in (float('nan'),float('inf'),-1.,1.1,True,np.bool_(True),1+0j,'0.5'):
            rows,ag = fixture()
            rows[0]['rates']['R']['context'] = value
            with self.assertRaises(ValueError):
                stats.decide(rows,ag)
        rows,ag = fixture()
        ag[0]['agreement'] = .1
        with self.assertRaises(ValueError):
            stats.decide(rows,ag)
        rows,ag = fixture()
        rows[0]['rates']['S']['context'] = .5
        with self.assertRaises(ValueError):
            stats.decide(rows,ag)

    def test_malformed_and_misaligned_rows(self):
        for field in ('world','encoding','condition','rates'):
            rows,ag = fixture()
            del rows[0][field]
            with self.assertRaises(ValueError):
                stats.decide(rows,ag)
        rows,ag = fixture()
        del rows[0]['rates']['S']['direct']
        with self.assertRaises(ValueError):
            stats.decide(rows,ag)
        rows,ag = fixture()
        ag[0]['world'] = 16
        with self.assertRaises(ValueError):
            stats.decide(rows,ag)
        rows,ag = fixture()
        ag[0] = None
        with self.assertRaises(ValueError):
            stats.decide(rows,ag)
        with self.assertRaises(ValueError):
            stats.decide(None,ag)

    def test_power_joint_choice_bounds_and_reproducibility(self):
        power_spec = importlib.util.spec_from_file_location('e19b_power_test_target',PATH/'power.py')
        power = importlib.util.module_from_spec(power_spec)
        previous = sys.modules.get('statistics_plan')
        sys.modules['statistics_plan'] = stats
        try:
            power_spec.loader.exec_module(power)
        finally:
            if previous is None:
                del sys.modules['statistics_plan']
            else:
                sys.modules['statistics_plan'] = previous
        rng = np.random.default_rng(123)
        p = np.linspace(0,1,1000)
        q = p[::-1]
        a,b,ag = power._paired_rates(rng,p,q,.8)
        self.assertTrue(np.all(ag <= 1-np.abs(a-b)+1e-12))
        self.assertTrue(np.all(ag >= np.abs(a+b-1)-1e-12))
        first = power.simulate(100)
        self.assertEqual(first,power.simulate(100))
        self.assertEqual(len(first['scenarios']),8)
        for scenario in first['scenarios']:
            self.assertLessEqual(scenario['full_conjunction_power'],min(scenario['component_probabilities'].values()))
            low,high = scenario['monte_carlo_ci95']
            self.assertLess(low,high)

    def test_order_invariant_and_no_mutation(self):
        rows,ag = fixture()
        original = copy.deepcopy(rows)
        self.assertEqual(stats.decide(rows,ag)['tests'],stats.decide(rows[::-1],ag[::-1])['tests'])
        self.assertEqual(rows,original)


if __name__ == '__main__':
    unittest.main()
