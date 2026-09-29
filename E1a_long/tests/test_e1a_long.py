import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import torch
from common import CONFIG, ROOT, json_read
import inputs
from inputs import build, fact_probes
from learners import Transformer, ordered_probes, score
from run import run
from analyze import main as analyze_main


class E1aLongTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.probes, cls.plan, cls.checks = build(write=False)

    def test_inputs_deterministic_and_match_written(self):
        again, plan, _ = build(write=False)
        self.assertEqual(self.probes, again)
        self.assertEqual(self.probes, json_read('probes.json'))
        self.assertEqual(plan, json_read('plan.json')['runs'])
        self.assertTrue(all(self.checks.values()))

    def test_copy_mismatch_refused(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            shutil.copytree(ROOT / 'books', root / 'books')
            shutil.copy(ROOT / 'vocab.json', root / 'vocab.json')
            with (root / 'books' / 'k128_S.txt').open('a') as f:
                f.write('extra .\n')
            with patch('inputs.ROOT', root), self.assertRaises(RuntimeError):
                inputs.verify_sources()

    def test_fact_targets_are_stated_in_book(self):
        for key, probes in self.probes.items():
            lines = set((ROOT / 'books' / f'{key}.txt').read_text().splitlines())
            for p in probes['facts']:
                answer = p['candidates'][p['target']]
                self.assertIn(' '.join(p['prefix'][1:] + [answer, '.']), lines)

    def test_heldout_target_derivable_by_colour_rule(self):
        for key, probes in self.probes.items():
            facts = {tuple(p['prefix']): p['candidates'][p['target']] for p in probes['facts']}
            for h in probes['heldout']:
                role = h['prefix'][2]
                said = facts[('.', 'the', role, 'says', ':', 'my', 'house', 'is')]
                match = []
                for i, name in enumerate(h['candidates']):
                    lane_house = [k for k in facts if k[:3] == ('.', name, 'lives')][0]
                    house = facts[lane_house]
                    colour = facts[('.', 'in', 'lane', lane_house[5], 'house', house, 'is')]
                    if colour == said:
                        match.append(i)
                self.assertEqual(match, [h['target']])

    def test_padded_batch_scoring_matches_unpadded(self):
        vocab = json_read('vocab.json')
        index = {w: i for i, w in enumerate(vocab)}
        cfg = dict(CONFIG['transformer'], d_model=32, n_layer=2, n_head=2)
        torch.manual_seed(0)
        model = Transformer(len(vocab), cfg)
        probes = self.probes['k128_S']
        batched = score(model, probes, index, 1, 'cpu', full=True)
        model.eval()
        for row, probe in enumerate(ordered_probes(probes)[:20] + ordered_probes(probes)[-3:]):
            ids = torch.tensor([[index[w] for w in probe['prefix']]])
            with torch.no_grad():
                logits, _ = model(ids)
            single = torch.log_softmax(logits[0, -1], -1)[[index[w] for w in probe['candidates']]].tolist()
            row = ordered_probes(probes).index(probe)
            for a, b in zip(single, batched['logprobs'][row]):
                self.assertAlmostEqual(a, b, places=4)

    def test_resume(self):
        sample = self.plan[:2]
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'results').mkdir()
            calls = []
            def interrupted(item, frozen):
                calls.append(item['id'])
                if len(calls) == 2:
                    raise KeyboardInterrupt()
                return dict(item, freeze_digest=frozen)
            with patch('run.ROOT', root), patch('run.verify', return_value='test'), patch('run.json_read', return_value={'runs': sample}), patch('run.execute', side_effect=interrupted):
                with self.assertRaises(KeyboardInterrupt):
                    run()
            with patch('run.ROOT', root), patch('run.verify', return_value='test'), patch('run.json_read', return_value={'runs': sample}), patch('run.execute', side_effect=lambda item, frozen: dict(item, freeze_digest=frozen)):
                run()
            results = [json.loads(line) for line in (root / 'results/results.jsonl').read_text().splitlines()]
            self.assertEqual(sorted(r['id'] for r in results), sorted(r['id'] for r in sample))

    def test_incomplete_analysis_blinded(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            with patch('analyze.ROOT', root), patch('analyze.audit', return_value=({'complete unique plan': False}, [], [], None)):
                analyze_main()
            text = (root / 'report.md').read_text()
            self.assertIn('AUDIT FAILED', text)
            self.assertNotIn('Fixed tests', text)

    def test_completeness_check_counts_ids(self):
        from collections import Counter
        expected = {r['id']: r for r in self.plan}
        self.assertEqual(Counter(r['id'] for r in self.plan), Counter(expected.keys()))


if __name__ == '__main__':
    unittest.main()
