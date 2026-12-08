import copy, pathlib, sys, tempfile, unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from runtime.agentos import *

def demo(name='demo-studio'):
    p=ROOT/'examples'/name; t=read(p/'TEAM.json'); return new(read(p/'PROFILE.json'),t,'synthetic profile confirmation','synthetic team confirmation',skills_from(p/'roles',t))
def one(s):
    r=s['team']['roles'][0]['role_id']; fixture(s,'brief','Fictional brief: use only two colors.'); queue(s,'task-1',r,'Extract requirements','requirements',['brief'],[],'key-1'); validate(s)
def finish(s,k='task-1',text='Fictional result: two colors'):
    start(s,k); submit(s,k,text,'Synthetic fixture, not external evidence'); review(s,k,35,27,18,9,True,'mock human review','Fixture rubric'); validate(s)
class P2(unittest.TestCase):
    def test_three_workflows(self):
        for name in ('demo-studio','demo-stationery','demo-research'):
            with self.subTest(name=name):
                s=demo(name); one(s); finish(s); r=s['team']['roles'][0]; next_role=r['next_roles'][0]; queue(s,'task-2',next_role,'Use reviewed requirements','draft',s['tasks']['task-1']['output_refs'],['task-1'],'key-2'); finish(s,'task-2','Fictional downstream result'); remember(s,'lesson','Keep fixture constraint',s['tasks']['task-1']['output_refs'][0],'mock confirmation'); validate(s); self.assertIn('completed: 2',dashboard(s)); self.assertEqual(len(s['memory']),1)
                with tempfile.TemporaryDirectory() as d:
                    a=pathlib.Path(d)/'export.json'; b=pathlib.Path(d)/'state.json'; export(s,a); restore(a,b); self.assertEqual(s,read(b)); self.assertRaises(FileExistsError,restore,a,b)
    def test_duplicate_key_and_objective(self):
        s=demo(); one(s); r=s['team']['roles'][0]['role_id']
        for obj,key in [('Other','key-1'),(' extract  REQUIREMENTS ','key-2')]:
            with self.assertRaises(ValueError): queue(s,'task-2',r,obj,'requirements',['brief'],[],key)
    def test_dependency_gate(self):
        s=demo(); one(s); queue(s,'task-2','concept-writer','Draft','draft',[],['task-1'],'key-2'); validate(s); self.assertRaises(ValueError,start,s,'task-2')
    def test_review_safety_and_retry_cap(self):
        s=demo(); one(s)
        for i in range(3):
            start(s,'task-1'); submit(s,'task-1',f'Unsafe mock {i}',f'Fake evidence {i}'); review(s,'task-1',40,30,20,10,False,'mock','Safety failed'); self.assertEqual(s['tasks']['task-1']['status'],'changes_requested'); validate(s)
            if i<2: retry(s,'task-1','mock retry')
        self.assertRaises(ValueError,retry,s,'task-1','mock')
    def test_low_quality(self):
        s=demo(); one(s); start(s,'task-1'); submit(s,'task-1','Draft','Fixture'); review(s,'task-1',20,20,10,5,True,'mock','Low score'); self.assertEqual(s['tasks']['task-1']['status'],'changes_requested')
    def test_tamper_and_scope(self):
        s=demo(); one(s); finish(s)
        for mutate in [lambda x:x['policy'].update(max_spend=1),lambda x:x['tasks']['task-1'].update(workspace_id='other'),lambda x:x['audit'][0].update(detail='edited'),lambda x:x['records']['brief'].update(text='changed'),lambda x:x['reviews'].clear(),lambda x:x['skills'].clear(),lambda x:x['tasks']['task-1'].update(depends_on=['task-1']),lambda x:x['capabilities'].update(extra=True)]:
            c=copy.deepcopy(s); mutate(c)
            with self.assertRaises((ValueError,jsonschema.ValidationError)): validate(c)
    def test_bundle_corruption(self):
        s=demo()
        with tempfile.TemporaryDirectory() as d:
            a=pathlib.Path(d)/'a.json'; b=pathlib.Path(d)/'b.json'; export(s,a); x=read(a); x['state']['mode']='real'; atomic(a,x); self.assertRaises(ValueError,restore,a,b); self.assertFalse(b.exists())
    def test_block_and_cancel(self):
        s=demo(); one(s); start(s,'task-1'); stop(s,'task-1','blocked','Missing fixture details'); validate(s); retry(s,'task-1','mock confirmation'); stop(s,'task-1','cancelled','mock human cancel'); validate(s); self.assertRaises(ValueError,start,s,'task-1')
    def test_cross_role_input_denied(self):
        s=demo(); one(s); finish(s); queue(s,'task-2','reviewer','Skip handoff','review',s['tasks']['task-1']['output_refs'],['task-1'],'key-2'); self.assertRaises(ValueError,validate,s)
    def test_unapproved_config_denied(self):
        s=demo(); s['profile']['status']='draft'; self.assertRaises(ValueError,validate,s)
    def test_single_active_task(self):
        s=demo(); one(s); queue(s,'task-2','brief-analyst','Other task','requirements',[],[],'key-2'); start(s,'task-1'); self.assertRaises(ValueError,start,s,'task-2')
if __name__=='__main__': unittest.main()
