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
from common import CONFIG,ROOT,read_json,sha
from build import probe_bundle
from reference import make_world,render,counterfactual_checks
from learner import score,train
from model import Transformer
from statistics_plan import decide,summarize
from run import atomic_result


class PipelineTests(unittest.TestCase):
    def test_inputs_regenerate_and_labels_separate(self):
        for w in (-1,0,15):
            world=make_world(w);last=None
            for arm in CONFIG['conditions']:
                q,o=probe_bundle(world,arm)
                self.assertEqual(q,read_json(ROOT/f'queries/w{w}_{arm}.json'))
                self.assertEqual(o,read_json(ROOT/f'oracle/w{w}_{arm}_targets.json'))
                if last is not None:self.assertEqual(q,last)
                last=q
                for p in q:self.assertNotIn('target',p)
                self.assertEqual(render(world,arm),(ROOT/f'books/w{w}_{arm}.txt').read_text())
        self.assertTrue(counterfactual_checks(make_world(0)))

    def test_padding_and_no_rng_change(self):
        vocab=['<pad>','a','b','c','d'];idx={w:i for i,w in enumerate(vocab)}
        model=Transformer(5,dict(CONFIG['transformer'],d_model=16,n_layer=1,n_head=2))
        q=[{'prefix':['a'],'candidates':['c','d']},{'prefix':['a','b'],'candidates':['c','d']}]
        before=torch.get_rng_state().clone()
        batch=score(model,q,idx,4,'cpu')
        self.assertTrue(torch.equal(before,torch.get_rng_state()));self.assertTrue(model.training)
        for query,out in zip(q,batch):
            np.testing.assert_allclose(out['logprobs'],score(model,[query],idx,4,'cpu')[0]['logprobs'],rtol=1e-5)
        with self.assertRaises(AssertionError):score(model,[dict(q[0],target=1)],idx,4,'cpu')

    def test_short_training_repeatable_and_eval_schedule_inert(self):
        q=[{'prefix':['a'],'candidates':['c','d']}];v=['<pad>','a','b','c','d'];words=['a','b','c','d']*10
        with patch.dict(CONFIG['transformer'],d_model=16,n_layer=1,n_head=2,ctx=4,batch=2,warmup_steps=1):
            a=train(words,v,q,5,steps=4,every=2,device='cpu')
            b=train(words,v,q,5,steps=4,every=4,device='cpu')
        self.assertEqual(a['checkpoints'][-1],b['checkpoints'][-1])
        self.assertNotIn('stepwise',a['checkpoints'][-1])

    def test_joint_tests_and_capability(self):
        rows=[]
        for w in range(16):
            for a in CONFIG['conditions']:
                own=.75+.05*(w%2);rr=own if a=='R' else (1-own if a=='S' else .48+.04*(w%2))
                rows.append({'world':w,'condition':a,'rates':{ref:dict(stated_A=1.,stated_B=1.,stated_C=1.,context=rr if ref=='R' else 1-rr) for ref in ['R','S']}})
        self.assertTrue(decide(rows)['conjunction_pass'])
        rows[0]['rates']['R']['stated_A']=0.
        rows[3]['rates']['R']['stated_A']=0.
        self.assertFalse(decide(rows)['conjunction_pass'])
        with self.assertRaises(ValueError):decide(rows[:-1])
        self.assertEqual(summarize([0.]*16)['p_greater'],1.)
        self.assertEqual(summarize([.1]*16)['p_greater'],0.)

    def test_freeze_detects_altered_file(self):
        import freeze
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/'x').write_text('a');files={'x':sha(root/'x')}
            (root/'FREEZE.json').write_text(json.dumps({'digest':freeze.fingerprint(files),'files':files}))
            with patch('freeze.ROOT',root),patch('freeze.inventory',return_value=['x']):
                freeze.verify();(root/'x').write_text('b')
                with self.assertRaises(RuntimeError):freeze.verify()

    def test_atomic_and_exclusive_lock(self):
        import fcntl
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'x.json';atomic_result(p,{'id':'x'})
            with self.assertRaises(RuntimeError):atomic_result(p,{})
            self.assertFalse(p.with_suffix('.tmp').exists())
            with open(Path(d)/'lock','a') as a,open(Path(d)/'lock','a') as b:
                fcntl.flock(a,fcntl.LOCK_EX|fcntl.LOCK_NB)
                with self.assertRaises(BlockingIOError):fcntl.flock(b,fcntl.LOCK_EX|fcntl.LOCK_NB)

    def test_resume(self):
        import run
        plan=[{'id':'w0_R'},{'id':'w0_S'}]
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);original=read_json;calls=[]
            def read(p):return plan if p.name=='plan.json' else original(p)
            def execute(p,f):
                calls.append(p['id'])
                if len(calls)==2:raise KeyboardInterrupt()
                return dict(p,freeze_digest=f)
            with patch('run.ROOT',root),patch('run.verify',return_value='f'),patch('run.read_json',side_effect=read),patch('run.execute',side_effect=execute),patch('analyze.validate_record'):
                with self.assertRaises(KeyboardInterrupt):run.production()
            with patch('run.ROOT',root),patch('run.verify',return_value='f'),patch('run.read_json',side_effect=read),patch('run.execute',side_effect=lambda p,f:dict(p,freeze_digest=f)) as exe,patch('analyze.validate_record'):
                run.production();self.assertEqual(exe.call_count,1)
            self.assertEqual(len(list((root/'results/runs').glob('*.json'))),2)

    def test_analysis_end_to_end_synthetic_only(self):
        import analyze
        # Artificial perfect outputs exercise reporting; NEVER use main-model outcomes.
        plan=read_json(ROOT/'plan.json')
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/'plan.json').write_text(json.dumps(plan));(root/'results/runs').mkdir(parents=True)
            for name in ['queries','oracle','books']:(root/name).symlink_to(ROOT/name,target_is_directory=True)
            for p in plan:
                q=read_json(ROOT/f'queries/{p["id"]}.json');o=read_json(ROOT/f'oracle/{p["id"]}_targets.json')
                ref=p['condition'] if p['condition']!='U' else 'R'
                choices=list(o['targets'][ref])
                if p['condition']=='U':
                    for i,x in enumerate(q):
                        if x['family'] in ('context','direct'):choices[i]=0
                cp={'step':2,'loss_ema':.1,'choices':choices,'logprobs':[[-.1,-2.] if c==0 else [-2.,-.1] for c in choices]}
                r=dict(p,freeze_digest='synthetic',steps=2,gpu='synthetic_gpu',seconds=1,first20_loss=1,final_loss_ema=.1,checkpoints=[cp])
                (root/f'results/runs/{p["id"]}.json').write_text(json.dumps(r))
            with patch('analyze.ROOT',root),patch('analyze.verify',return_value='synthetic'),patch.dict(CONFIG['transformer'],steps=2,eval_every=2),contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(analyze.main(),0)
                self.assertTrue(read_json(root/'results/analysis.json')['decision']['conjunction_pass'])
                path=root/f'results/runs/{plan[0]["id"]}.json'
                bad=read_json(path);bad['checkpoints'][0]['logprobs'].pop();path.write_text(json.dumps(bad))
                with self.assertRaises(ValueError):analyze.audit()
                path.unlink()
                self.assertEqual(analyze.main(),1)


if __name__=='__main__':unittest.main()
