import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from common import json_read
from make_books import build, check_build, CONDITIONS
from run_e1a import run
from analyze_e1a import main as analyze_main


def reference_solver(lines, role, lane):
    colours, residents, said = {}, {}, None
    for line in lines:
        m = re.fullmatch(rf'in lane {lane} house ([1-3]) is (\w+) \.', line)
        if m:
            colours[int(m[1])] = m[2]
        m = re.fullmatch(rf'(\w+) lives in lane {lane} house ([1-3]) \.', line)
        if m:
            residents[int(m[2])] = m[1]
        m = re.fullmatch(rf'the {role} says : my house is (\w+) \.', line)
        if m:
            said = m[1]
    match = [residents[h] for h in colours if colours[h] == said]
    if len(match) != 1:
        raise ValueError('No unique derivation')
    return match[0]


class E1aTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.books, cls.scenes, cls.base, cls.checks = build(write=False)
        cls.plan = json_read('plan.json')

    def test_determinism(self):
        second, _, _, _ = build(write=False)
        self.assertEqual(self.books, second)
        self.assertEqual([('\n'.join(v) + '\n').encode() for v in self.books.values()],
                         [('\n'.join(v) + '\n').encode() for v in second.values()])

    def test_checks_and_scrambled_insertion(self):
        self.assertTrue(all(self.checks.values()))
        books = {key: list(lines) for key, lines in self.books.items()}
        info = self.scenes['k8', 'S'][0]['info']
        original = f"the {info['role']} says : i am {info['target']} ."
        books['k8', 'S'].remove(original)
        books['k8', 'S'].append(f"the {info['role']} says : i am {info['residents'][(info['speaker']+1)%3]} .")
        checks = check_build(books, self.scenes, self.base, self.plan['observers'], self.plan['special'])
        self.assertFalse(checks[f'k8_S_lane{info["j"]}_conclusion'])

    def test_probe_tokens_and_candidates(self):
        vocab = set(json_read('vocab.json'))
        for probes in json_read('probes.json').values():
            for probe in (probes['narrator'], *probes['heldout']):
                self.assertTrue(set(probe['prefix']) <= vocab)
                self.assertTrue(set(probe['candidates']) <= vocab)
                self.assertTrue(all(len(name.split()) == 1 for name in probe['candidates']))

    def test_reference_solver_miniature(self):
        lines = ['in lane 1 house 1 is blue .', 'in lane 1 house 2 is green .', 'in lane 1 house 3 is yellow .',
                 'fagolu lives in lane 1 house 1 .', 'tamenu lives in lane 1 house 2 .',
                 'bidora lives in lane 1 house 3 .', 'the murika says : my house is green .',
                 'the murika says : i am tamenu .']
        self.assertEqual(reference_solver(lines, 'murika', 1), 'tamenu')

    def test_resume(self):
        sample = self.plan['runs'][:2]
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'results').mkdir()
            calls = []
            def interrupted(item, frozen):
                calls.append(item['id'])
                if len(calls) == 2:
                    raise KeyboardInterrupt()
                return dict(item, freeze_digest=frozen)
            with patch('run_e1a.ROOT', root), patch('run_e1a.verify', return_value='test'), patch('run_e1a.json_read', return_value={'runs': sample}), patch('run_e1a.execute', side_effect=interrupted):
                with self.assertRaises(KeyboardInterrupt):
                    run()
            with patch('run_e1a.ROOT', root), patch('run_e1a.verify', return_value='test'), patch('run_e1a.json_read', return_value={'runs': sample}), patch('run_e1a.execute', side_effect=lambda item, frozen: dict(item, freeze_digest=frozen)):
                run()
            results = [json.loads(line) for line in (root / 'results/results_e1a.jsonl').read_text().splitlines()]
            self.assertEqual(len(results), len({r['id'] for r in results}))
            self.assertEqual(len(results), 2)

    def test_incomplete_analysis_blinded(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            with patch('analyze_e1a.ROOT', root), patch('analyze_e1a.audit', return_value=({'complete unique plan': False}, [], [], None)):
                analyze_main()
            text = (root / 'report_e1a.md').read_text()
            self.assertIn('AUDIT FAILED', text)
            self.assertNotIn('recovered:', text)


if __name__ == '__main__':
    unittest.main()
