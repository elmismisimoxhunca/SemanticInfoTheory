import contextlib
import copy
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import numpy as np
import torch
from common import ROOT,CONFIG,read_json
from generate import make_world,render,reference,audit_world,probes,name_bank,COLOURS
from learner import score,evaluate
from model import Transformer
from statistics_plan import summarize,equivalent,decisions
from run import atomic_result


class GeneratorTests(unittest.TestCase):
    def test_determinism_and_matches_written(self):
        for n in [0,1,15,-1]:
            world=make_world(n)
            self.assertEqual(world,make_world(n))
            self.assertTrue(all(audit_world(world).values()))
            for c in CONFIG['conditions']:
                self.assertEqual(render(world,c),(ROOT/f'books/w{n}_{c}.txt').read_text())
                q,t=probes(world,c)
                self.assertEqual(q,read_json(ROOT/f'queries/w{n}_{c}.json'))
                self.assertEqual(t,read_json(ROOT/f'oracle/w{n}_{c}_targets.json'))

    def test_reference_and_witnesses(self):
        world=make_world(0)
        member,marks,closure=reference(render(world,'consistent'))
        for x in world['items']:
            if x['family']=='neptune':
                self.assertNotIn(x['entity'],marks)
                self.assertEqual(closure[x['entity']],x['colour'])
            if x['family']=='independent':
                self.assertNotIn(x['kind'],marks)
                self.assertNotIn(x['entity'],closure)
        alternative=copy.deepcopy(world)
        for x in alternative['items']:
            if x['family']=='independent':x['colour']=COLOURS[1-COLOURS.index(x['colour'])]
        for c in CONFIG['conditions']: self.assertEqual(render(world,c),render(alternative,c))
        q,_=probes(world,'consistent');aq,_=probes(alternative,'consistent')
        self.assertEqual(q,aq)  # no hidden target may enter even context prompts

    def test_balance_and_paired_controls(self):
        world=make_world(2);a,ta=probes(world,'consistent');b,tb=probes(world,'scrambled')
        self.assertEqual(a,b)
        for family in ['stated','neptune']:
            self.assertEqual(sum(x['colour']=='blue' for x in world['items'] if x['family']==family),64)
        self.assertEqual(sum(x!=y for x,y in zip(ta,tb)),64)
        self.assertEqual(len(name_bank()),len(set(name_bank())))
        self.assertFalse(any('target' in q for q in a))

    def test_corrupt_membership_rejected(self):
        world=make_world(0)
        text=render(world,'consistent')
        x=world['items'][0]
        with self.assertRaises(AssertionError): reference(text+f"{x['entity']} belongs to {x['kind']} .\n")


class PredictorTests(unittest.TestCase):
    def test_padding_rng_and_target_rejection(self):
        vocab=['<pad>','.','a','b','blue','green','has','mark']
        idx={w:i for i,w in enumerate(vocab)}
        model=Transformer(len(vocab),dict(CONFIG['transformer'],d_model=16,n_head=2,n_layer=1))
        q=[{'prefix':['.','a'],'candidates':['blue','green']}, {'prefix':['.','b','has','mark'],'candidates':['blue','green']}]
        before=torch.get_rng_state().clone()
        batch=score(model,q,idx,4,'cpu')
        self.assertTrue(torch.equal(before,torch.get_rng_state()))
        self.assertTrue(model.training)
        for p,b in zip(q,batch):
            one=score(model,[p],idx,4,'cpu')[0]
            np.testing.assert_allclose(one['logprobs'],b['logprobs'],rtol=1e-5,atol=1e-6)
        with self.assertRaises(AssertionError): score(model,[dict(q[0],target=0)],idx,4,'cpu')

    def test_stepwise_uses_predicted_not_oracle_kind(self):
        q=[{'id':'0','item':0,'family':'stated_membership','prefix':['.','entity','belongs','to'],'candidates':['kind_a','kind_b']},
           {'id':'1','item':0,'family':'neptune','prefix':['.','entity','has','mark'],'candidates':['blue','green']}]
        scripted=[[{'choice':1},{'choice':0}],[{'choice':0},{'choice':1}]]
        with patch('learner.score',side_effect=scripted):
            out=evaluate(None,q,{},1,'cpu')
        self.assertEqual(out['stepwise'],[{'query_id':'1','kind_choice':1,'choice':1}])


class StatisticsTests(unittest.TestCase):
    def test_equivalence_not_non_significance(self):
        self.assertTrue(equivalent([.49,.51]*8)['equivalent'])
        self.assertFalse(equivalent([.1,.9]*8)['equivalent'])
        self.assertFalse(equivalent([.6]*16)['equivalent'])
        self.assertEqual(summarize([0.]*16)['p_greater'],1.)
        self.assertLess(summarize([.1,.2]*8)['p_greater'],.01)

    def test_decision_branches(self):
        rates={c:{'stated_membership':[1.]*16,'stated_kind':[1.]*16,'stated_conclusion':[1.]*16,
                  'neptune':([.7,.8]*8 if c=='consistent' else [.49,.51]*8),'independent':[.49,.51]*8} for c in CONFIG['conditions']}
        self.assertIn('Supports',decisions(rates)['verdict'])
        rates['scrambled']['neptune']=rates['consistent']['neptune']
        self.assertIn('without established',decisions(rates)['verdict'])
        rates['consistent']['stated_membership']=[.8]*16
        self.assertIn('Capability',decisions(rates)['verdict'])
        rates['consistent']['independent']=[.7]*16
        self.assertTrue(decisions(rates)['independence_warning'])


class IntegrityTests(unittest.TestCase):
    def test_atomic_no_overwrite_and_resume_files(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'runs/x.json'
            atomic_result(p,{'id':'x'})
            self.assertEqual(read_json(p),{'id':'x'})
            with self.assertRaises(RuntimeError): atomic_result(p,{'id':'other'})
            self.assertFalse(p.with_suffix('.tmp').exists())

    def test_incomplete_audit_no_rates(self):
        import analyze
        with patch('analyze.audit',side_effect=ValueError('Incomplete')),contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(analyze.main(),1)
        self.assertIn('AUDIT FAILED',out.getvalue())
        self.assertNotIn('recovery:',out.getvalue())

    def test_resume_skips_completed_records(self):
        import run
        plan=[{'id':'w0_consistent','world':0,'condition':'consistent','seed':123},
              {'id':'w0_scrambled','world':0,'condition':'scrambled','seed':123}]
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            calls=[]
            def execute(p,f):
                calls.append(p['id'])
                if len(calls)==2: raise KeyboardInterrupt()
                return dict(p,freeze_digest=f)
            original_read=run.read_json
            def read(p):
                return plan if Path(p).name=='plan.json' else original_read(p)
            with patch('run.ROOT',root),patch('run.verify',return_value='f'),patch('run.read_json',side_effect=read),patch('analyze.validate_record'),patch('run.execute',side_effect=execute):
                with self.assertRaises(KeyboardInterrupt): run.production()
            with patch('run.ROOT',root),patch('run.verify',return_value='f'),patch('run.read_json',side_effect=read),patch('analyze.validate_record'),patch('run.execute',side_effect=lambda p,f:dict(p,freeze_digest=f)) as exe:
                run.production()
                self.assertEqual(exe.call_count,1)
            self.assertEqual(len(list((root/'results/runs').glob('*.json'))),2)

    def test_lock_excludes_second_writer(self):
        import fcntl
        with tempfile.TemporaryDirectory() as d:
            with open(Path(d)/'lock','a') as a,open(Path(d)/'lock','a') as b:
                fcntl.flock(a,fcntl.LOCK_EX|fcntl.LOCK_NB)
                with self.assertRaises(BlockingIOError): fcntl.flock(b,fcntl.LOCK_EX|fcntl.LOCK_NB)

    def test_record_validator_rejects_missing_scores_and_wrong_routing(self):
        from analyze import validate_record
        q=[{'id':'0','item':0,'family':'stated_membership','candidates':['a','b']},
           {'id':'1','item':0,'family':'neptune','candidates':['blue','green']}]
        planned={'id':'x','seed':0,'world':0,'condition':'consistent'}
        r=dict(planned,freeze_digest='f',steps=4,gpu='test GPU',seconds=1,first20_loss=1,final_loss_ema=.1,
               checkpoints=[{'step':s,'loss_ema':.1,'choices':[0,1],
                             'stepwise':[{'query_id':'1','kind_choice':0,'choice':1}],
                             'logprobs':[[-1.,-2.],[-2.,-1.]],'second_hop_logprobs':[[-2.,-1.],[-1.,-2.]]} for s in [2,4]])
        with patch.dict(CONFIG['transformer'],steps=4,eval_every=2),patch('analyze.read_json',return_value=q):
            validate_record(r,planned,'f')
            bad=copy.deepcopy(r);bad['checkpoints'][-1]['logprobs'].pop()
            with self.assertRaises(ValueError): validate_record(bad,planned,'f')
            bad=copy.deepcopy(r);bad['checkpoints'][0]['stepwise'][0]['kind_choice']=1
            with self.assertRaises(ValueError): validate_record(bad,planned,'f')

    def test_freeze_detects_change(self):
        import freeze
        from common import sha
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/'x.txt').write_text('a')
            files={'x.txt':sha(root/'x.txt')}
            (root/'FREEZE.json').write_text(json.dumps({'digest':freeze.fingerprint(files),'files':files}))
            with patch('freeze.ROOT',root),patch('freeze.inventory',return_value=['x.txt']):
                self.assertEqual(freeze.verify(),freeze.fingerprint(files))
                (root/'x.txt').write_text('b')
                with self.assertRaises(RuntimeError): freeze.verify()


if __name__=='__main__':unittest.main()
