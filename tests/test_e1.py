import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from common import ROOT, CONFIG, json_read, tokens
from make_books import build, checks
from world import observers
from learners import ngram
from run_e1 import shard_for, run_shard
from analyze import main as analyze_main


class E1Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.books, cls.audit = build(write=False)
        cls.names, cls.special = observers()

    def test_determinism(self):
        second, _ = build(write=False)
        for key in self.books:
            self.assertEqual(('\n'.join(self.books[key]) + '\n').encode(), ('\n'.join(second[key]) + '\n').encode())
        self.assertEqual(sorted({w for b in self.books.values() for w in tokens(b)}), sorted({w for b in second.values() for w in tokens(b)}))

    def test_build_checks_and_corruption(self):
        self.assertTrue(all(self.audit.values()))
        corrupted = {key: list(lines) for key, lines in self.books.items()}
        corrupted['sym', 'S', 0][0] = 'a deliberately corrupted line .'
        self.assertFalse(checks(corrupted, self.names, self.special)['S_sym_multisets_and_shuffles'])

    def test_ngram(self):
        vocabulary = json_read('vocab.json')
        for owner in range(8):
            scores, _, tie, *_ = ngram(tokens(self.books['sym', 'S', owner]), vocabulary, ['.', 'i', 'am'], self.names, 1)
            self.assertTrue(tie)
            self.assertEqual(len(set(scores)), 1)
        _, choice, _, *_ = ngram(tokens(self.books['c1', 'S', self.special]), vocabulary, ['.', 'i', 'am'], self.names, 1)
        self.assertEqual(choice, self.special)

    def test_sharding(self):
        plan = json_read('plan.json')['runs']
        assigned = [[r['id'] for i, r in enumerate(plan) if shard_for(i) == s] for s in range(2)]
        self.assertEqual(len(assigned[0]), 200)
        self.assertEqual(len(assigned[1]), 100)
        self.assertEqual(set(assigned[0]) | set(assigned[1]), {r['id'] for r in plan})
        self.assertFalse(set(assigned[0]) & set(assigned[1]))

    def test_resume_and_incomplete_analysis(self):
        sample = [r for i, r in enumerate(json_read('plan.json')['runs']) if shard_for(i) == 0][:2]
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)
            (path / 'results').mkdir()
            calls = []
            def interrupted(run, frozen):
                calls.append(run['id'])
                if len(calls) == 2:
                    raise KeyboardInterrupt()
                return dict(run, freeze_digest=frozen)
            with patch('run_e1.ROOT', path), patch('run_e1.verify', return_value='test'), patch('run_e1.json_read', return_value={'runs': sample}), patch('run_e1.execute', side_effect=interrupted):
                with self.assertRaises(KeyboardInterrupt):
                    run_shard(0)
            with patch('run_e1.ROOT', path), patch('run_e1.verify', return_value='test'), patch('run_e1.json_read', return_value={'runs': sample}), patch('run_e1.execute', side_effect=lambda run, frozen: dict(run, freeze_digest=frozen)):
                run_shard(0)
            saved = [json.loads(line) for line in (path / 'results/results_shard0.jsonl').read_text().splitlines()]
            self.assertEqual(len({r['id'] for r in saved}), len(saved))
            self.assertEqual(len(saved), 2)
            with patch('analyze.ROOT', path), patch('analyze.audit', return_value=({'complete unique planned IDs': False}, [], [], None, 0, 0)):
                analyze_main()
            self.assertNotIn('hits', (path / 'report.md').read_text())


if __name__ == '__main__':
    unittest.main()
