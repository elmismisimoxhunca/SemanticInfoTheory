import ast
from collections import Counter
import copy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import torch
from common import ROOT, CONFIG, read_json, seed
from reference import make_world, render, decode, label_map, encode_prefix, output_index
from build import check_world, probe_bundle
from freeze import atomic_json, runtime_estimate
from learner import score
from model import Transformer


class Inputs(unittest.TestCase):
    def test_frozen_design(self):
        self.assertEqual(CONFIG['worlds'],16)
        self.assertEqual(CONFIG['transformer'],dict(d_model=384,n_layer=6,n_head=6,ctx=64,dropout=.1,batch=64,lr=.0003,weight_decay=.1,warmup_steps=200,steps=60000,eval_every=2000,grad_clip=1.))
        self.assertEqual(CONFIG['operational_gates'],dict(smoke_steps=300,smoke_every=100,min_loss_drop=.3,max_main_hours=120,no_competing_compute=True,resource_check_every=100))

    def test_mechanical_design(self):
        w=make_world(-1); check_world(w)
        mapping=label_map(w)
        self.assertEqual(len(mapping),len(set(mapping.values())))
        self.assertTrue(all(len(x.split())==1 for x in mapping.values()))
        i=w['items'][0];role=w['roles'][0]
        self.assertEqual(encode_prefix(w,[i['kind'],'has',role],'emoji'),[mapping[role],mapping['has'],mapping[i['kind']]])
        self.assertNotEqual(render(w,'R'),render(make_world(0),'R'))

    def test_all_persisted_inputs(self):
        plan=read_json(ROOT/'plan.json');vocab=read_json(ROOT/'vocab.json')
        self.assertEqual(len(plan),96);self.assertEqual(len({p['id'] for p in plan}),96)
        self.assertEqual(len(vocab),len(set(vocab)))
        identities=set()
        for w in list(range(16))+[-1]:
            world=make_world(w)
            self.assertEqual(json.loads(json.dumps(world)),read_json(ROOT/f'oracle/world_{w}.json'))
            names={x[k] for x in world['items'] for k in ('entity','kind')}
            self.assertFalse(identities&names);identities|=names
            previous={}; hist={}
            for e in CONFIG['encodings']:
                for c in CONFIG['conditions']:
                    rid=f'w{w}_{e}_{c}';text=(ROOT/f'books/{rid}.txt').read_text();q,t=probe_bundle(world,c,e)
                    self.assertEqual(text,render(world,c,e))
                    self.assertEqual(q,read_json(ROOT/f'queries/{rid}.json'))
                    self.assertEqual(t,read_json(ROOT/f'oracle/{rid}_targets.json'))
                    self.assertEqual(len(text.split()),4480)
                    self.assertEqual(len(q),896)
                    self.assertTrue(set(text.split())<=set(vocab))
                    self.assertEqual(decode(world,text,e),decode(world,render(world,c),'prose'))
                    self.assertEqual(t,probe_bundle(world,c,'prose')[1])
                    if e in previous:self.assertEqual(previous[e],q);self.assertEqual(hist[e],Counter(text.split()))
                    previous[e]=q;hist[e]=Counter(text.split())
                    self.assertEqual({len(p['prefix']) for p in q if p['family']=='context'},{18})
                    member,assignments=decode(world,text,e)
                    self.assertTrue(all((x['entity'],world['roles'][2]) not in assignments for x in world['items'] if x['family']=='withheld'))
            if w>=0:
                group=[p for p in plan if p['world']==w]
                self.assertEqual({p['seed'] for p in group},{seed('train',w)})
                self.assertEqual({(p['encoding'],p['condition']) for p in group},{(e,c) for e in CONFIG['encodings'] for c in CONFIG['conditions']})

    def test_predictor_has_no_oracle_imports(self):
        tree=ast.parse((ROOT/'learner.py').read_text())
        imports=[n.module for n in ast.walk(tree) if isinstance(n,ast.ImportFrom)]
        self.assertFalse(set(imports)&{'reference','build','analyze','statistics_plan'})
        self.assertNotIn('oracle/',(ROOT/'learner.py').read_text())

    def test_scorer_fp32_target_free(self):
        torch.set_num_threads(1)
        cfg=dict(d_model=12,n_layer=1,n_head=3,ctx=64,dropout=0.)
        model=Transformer(4,cfg)
        q=[dict(id='0',family='context',prefix=['a','b'],candidates=['a','b'],item=0)]
        out=score(model,q,{'<pad>':0,'a':1,'b':2,'c':3},7,'cpu')
        self.assertEqual(len(out),1);self.assertEqual(len(out[0]['logprobs']),2)
        self.assertTrue(all(p.dtype==torch.float32 for p in model.parameters()))
        with self.assertRaises(AssertionError):score(model,[dict(q[0],target=1)],{'<pad>':0},7,'cpu')

    def test_scoring_padding_rng_and_training_mode(self):
        import random
        torch.set_num_threads(1);torch.manual_seed(123)
        model=Transformer(4,dict(d_model=12,n_layer=1,n_head=3,ctx=64,dropout=.1))
        index={'<pad>':0,'a':1,'b':2,'c':3}
        qs=[dict(id=str(i),family='context',prefix=['a','b','c'][:i+1],candidates=['a','b'],item=i) for i in range(3)]
        before_torch=torch.get_rng_state().clone();before_python=random.getstate()
        batch=score(model,qs,index,3,'cpu')
        singles=[score(model,[q],index,3,'cpu')[0] for q in qs]
        self.assertTrue(model.training)
        self.assertTrue(torch.equal(before_torch,torch.get_rng_state()))
        self.assertEqual(before_python,random.getstate())
        for a,b in zip(batch,singles):
            self.assertEqual(a['choice'],b['choice'])
            self.assertTrue(torch.allclose(torch.tensor(a['logprobs']),torch.tensor(b['logprobs']),atol=1e-6,rtol=0))

    def test_evaluation_frequency_and_fresh_restart_exact(self):
        from learner import train
        cfg=dict(CONFIG['transformer'],d_model=12,n_layer=1,n_head=3,ctx=4,batch=2,warmup_steps=1)
        q=[dict(id='0',family='context',prefix=['a','b'],candidates=['a','b'],item=0)]
        args=(['a','b','c']*30,['<pad>','a','b','c'],q,123)
        # PyTorch 2.14's CPU AdamW still probes accelerator graph capture unless
        # the test explicitly selects a CPU-only accelerator environment.
        with patch.dict(CONFIG,{'transformer':cfg}),patch('torch.accelerator.current_accelerator',return_value=None),patch('torch.cuda._lazy_init',side_effect=AssertionError('CPU test initialized CUDA')):
            a=train(*args,steps=3,every=1,device='cpu')
            b=train(*args,steps=3,every=3,device='cpu')
            c=train(*args,steps=3,every=3,device='cpu')
        self.assertEqual(a['checkpoints'][-1],b['checkpoints'][-1])
        self.assertEqual(b['checkpoints'][-1],c['checkpoints'][-1])
        self.assertEqual(a['first20_loss'],b['first20_loss'])
        self.assertEqual(b['final_loss_ema'],c['final_loss_ema'])

    def test_atomic_no_overwrite(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            path=Path(tmp)/'record.json';atomic_json(path,{'a':1})
            with self.assertRaises(RuntimeError):atomic_json(path,{'a':2})
            self.assertEqual(read_json(path),{'a':1})

    def test_conservative_runtime_estimate(self):
        rows=[dict(seconds=31+i,evaluation_seconds=1,steps=300,checkpoints=[1,2,3],peak_reserved_bytes=100+i) for i in range(6)]
        result=runtime_estimate(rows)
        self.assertAlmostEqual(result['training_seconds_per_step'],35/300)
        self.assertEqual(result['max_peak_reserved_bytes'],105)

class Operational(unittest.TestCase):
    def smoke(self):
        return [dict(id=f'w-1_{e}_{c}',world=-1,encoding=e,condition=c,seed=seed('train',-1),steps=300,
                     freeze_digest='pre',provenance={'fixed':True},finite=True,parameters=100,
                     first20_loss=10.,final_loss_ema=7.,seconds=3.3,evaluation_seconds=.3,
                     peak_reserved_bytes=100,checkpoints=[{'step':i} for i in (100,200,300)],
                     resources_before={'free_bytes':100,'competing_compute':[]},resources_after={'competing_compute':[]},
                     resource_samples=[{'competing_compute':[]}]*3)
                for e in ('prose','emoji') for c in ('R','S','U')]

    def test_operational_gates_fail_closed(self):
        from freeze import operational_gates
        with patch('freeze.verify_pre',return_value='pre'),patch('freeze.read_json',return_value={'fixed':True}):
            good=self.smoke();self.assertTrue(operational_gates(good,runtime_estimate(good)))
            for key,value in [('final_loss_ema',7.001),('first20_loss',float('nan')),('finite',False),
                              ('world',0),('seed',0),('peak_reserved_bytes',101),('steps',301),
                              ('provenance',{'fixed':False}),('seconds',9999),('parameters',101),
                              ('resource_samples',[{'competing_compute':[999]}]*3)]:
                bad=copy.deepcopy(good);bad[-1][key]=value
                with self.subTest(key=key),self.assertRaises(RuntimeError):operational_gates(bad,runtime_estimate(bad))
            with self.assertRaises(RuntimeError):operational_gates(good[:-1],runtime_estimate(good[:-1]))
            with self.assertRaises(RuntimeError):operational_gates(good,dict(runtime_estimate(good),estimated_total_hours=0))

    def test_precise_seal_tamper_detection(self):
        import freeze
        from common import sha
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            root=Path(tmp)
            for f in ('code.py','acceptance.json','runtime.json'): (root/f).write_text('{}')
            files={'code.py':sha(root/'code.py')}
            atomic_json(root/'PRECALIBRATION.json',dict(files=files,digest=freeze.fingerprint(files),
                        acceptance_sha256=sha(root/'acceptance.json'),runtime_sha256=sha(root/'runtime.json')))
            with patch('freeze.ROOT',root),patch('freeze.inventory',return_value=['code.py']),patch('integrity.verify_archives'),patch('integrity.verify_generation'):
                freeze.verify_pre()
                (root/'code.py').write_text('changed')
                with self.assertRaises(RuntimeError):freeze.verify_pre()

    def test_metadata_never_initializes_cuda(self):
        import runtime
        gpu={'uuid':'test-uuid','name':CONFIG['runtime']['gpu_name'],'driver_version':'test','memory.total':'8188','compute_cap':'8.9'}
        self.assertFalse(torch.cuda.is_initialized())
        with (patch('runtime.smi',return_value=gpu),patch('runtime.torch.cuda.is_available',side_effect=AssertionError('No parent CUDA API')),
              patch('runtime.torch.cuda.is_bf16_supported',side_effect=AssertionError('No parent CUDA API')),
              patch('torch.cuda._lazy_init',side_effect=AssertionError('Metadata initialized CUDA'))):
            record=runtime.metadata()
        self.assertEqual(record['gpu'],gpu)
        self.assertFalse(record['effective_flags']['matmul_tf32'])
        self.assertFalse(record['effective_flags']['cudnn_tf32'])
        self.assertFalse(torch.cuda.is_initialized())
        with patch.dict('os.environ',{'TORCH_ALLOW_TF32_CUBLAS_OVERRIDE':'1'}):
            with self.assertRaises(RuntimeError):runtime.configure()

    def test_launcher_checks_context_before_child(self):
        import launch
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            root=Path(tmp);(root/'results').mkdir()
            for name in ['results/smoke.json','runtime_assessment.json','FREEZE.json']:(root/name).write_text('{}')
            with patch('launch.ROOT',root),patch('launch.prepare'),patch('launch.verify'),patch('runtime.metadata',return_value={}),patch('runtime.resources',return_value={'free_bytes':1}),patch('runtime.competing_compute',return_value=[]) as idle,patch('launch.read_json',side_effect=lambda p: {} if Path(p).name=='runtime.json' else {'max_peak_reserved_bytes':0}),patch('launch.subprocess.run') as child:
                launch.launch();idle.assert_called_once_with(include_self=True);self.assertEqual(child.call_count,1)
            with patch('launch.ROOT',root),patch('launch.prepare'),patch('launch.verify'),patch('runtime.metadata',return_value={}),patch('runtime.competing_compute',return_value=[999]),patch('launch.read_json',return_value={}),patch('launch.subprocess.run') as child:
                with self.assertRaises(RuntimeError):launch.launch()
                child.assert_not_called()

    def test_archives_revb_and_generation_guards(self):
        import integrity
        from common import sha
        from types import SimpleNamespace
        self.assertTrue(integrity.verify_archives())
        self.assertTrue(integrity.verify_generation())
        baseline=read_json(ROOT/'archive_baseline.json')
        self.assertEqual(len(baseline['files']),425)
        targets=[ROOT.parent/next(iter(baseline['files'])),ROOT.parent/next(iter(integrity.ARCHIVES)),
                 ROOT.parent/'REVB_PROTOCOL.md',ROOT.parent/'REVB_FREEZE.sha256']
        for target in targets:
            with self.subTest(target=target),patch('integrity.sha',side_effect=lambda p: '0'*64 if Path(p)==target else sha(p)):
                with self.assertRaises(RuntimeError):integrity.verify_archives()
        with patch('integrity.subprocess.run',return_value=SimpleNamespace(returncode=1)):
            with self.assertRaises(RuntimeError):integrity.verify_archives()
        with patch('integrity.sha',side_effect=lambda p: '0'*64 if Path(p)==ROOT/'config.json' else sha(p)):
            with self.assertRaises(RuntimeError):integrity.verify_generation()

    def test_outcome_report_does_not_change_seal(self):
        import freeze
        from common import sha
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            root=Path(tmp)
            for f in ('code.py','SPEC.md','README.md','acceptance.json','runtime.json'): (root/f).write_text('{}')
            with patch('freeze.ROOT',root),patch('integrity.verify_archives'),patch('integrity.verify_generation'):
                files={p:sha(root/p) for p in freeze.inventory()}
                atomic_json(root/'PRECALIBRATION.json',dict(files=files,digest=freeze.fingerprint(files),
                            acceptance_sha256=sha(root/'acceptance.json'),runtime_sha256=sha(root/'runtime.json')))
                before=freeze.verify_pre()
                (root/'report.md').write_text('post-audit outcomes')
                self.assertEqual(before,freeze.verify_pre())
                self.assertNotIn('report.md',freeze.inventory())

    def test_progress_contains_only_operational_fields(self):
        from run import write_progress
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp,patch('run.ROOT',Path(tmp)):
            write_progress('main',1,96,2000,60000,20.)
            data=read_json(Path(tmp)/'results/blindedprogress.json')
            self.assertEqual(set(data),{'phase','completed_runs','total_runs','current_step','steps_per_run','current_run_seconds','utc'})
            write_progress('main',2,96,4000,60000,40.)
            self.assertEqual(read_json(Path(tmp)/'results/blindedprogress.json')['completed_runs'],2)

    def test_cell_stratified_aligned_agreement(self):
        from analyze import aligned
        records=[]
        for e in CONFIG['encodings']:
            for arm in CONFIG['conditions']:
                q=read_json(ROOT/f'queries/w0_{e}_{arm}.json')
                choices=[int(e=='emoji' and p['item']==0) for p in q]
                records.append({'world':0,'encoding':e,'condition':arm,'id':f'w0_{e}_{arm}',
                                'checkpoints':[{'step':60000,'choices':choices}]})
        with patch.dict(CONFIG,{'worlds':1}):rows=aligned(records)
        self.assertEqual(len(rows),15)
        for row in rows:
            self.assertEqual(sum(c['items'] for c in row['cell_agreement'].values()),row['items'])
            self.assertEqual(sum(c['mismatch_count'] for c in row['cell_agreement'].values()),row['mismatch_count'])
            self.assertEqual(set(row['cell_agreement']),{'0','1','2','3'})

    def test_incomplete_analysis_blinded(self):
        from analyze import main
        import io
        from contextlib import redirect_stdout
        output=io.StringIO()
        with patch('analyze.audit',side_effect=ValueError('secret 15/96 rates')),redirect_stdout(output):
            self.assertEqual(main(),1)
        self.assertNotIn('15',output.getvalue());self.assertNotIn('rates',output.getvalue())

if __name__=='__main__':unittest.main()
