import copy, pathlib, tempfile, unittest, subprocess, sys, json, socket
from unittest.mock import patch
from test_p2 import demo, one, finish, ROOT
from runtime.agentos import *

class Hardening(unittest.TestCase):
    def test_duplicate_tasks_on_import(self):
        s=demo(); one(s); t=copy.deepcopy(s['tasks']['task-1']); t.update(task_id='task-2',idempotency_key='key-2',objective='Ｅxtract REQUIREMENTS'); s['tasks']['task-2']=t
        with self.assertRaises(ValueError): validate(s)
    def test_duplicate_records_on_import(self):
        s=demo(); one(s); s['records']['other']=copy.deepcopy(s['records']['brief'])
        with self.assertRaises(ValueError): validate(s)
    def test_duplicate_json_and_nonfinite(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/'x.json'
            for raw in ('{"mode":"real","mode":"synthetic"}', '{"value":NaN}', '{"value":Infinity}'):
                p.write_text(raw)
                with self.assertRaises(ValueError): read(p)
    def test_multiple_active_on_import(self):
        s=demo(); one(s); queue(s,'task-2','brief-analyst','Other','requirements',[],[],'key-2'); start(s,'task-1'); s['tasks']['task-2'].update(status='running',attempt=1)
        with self.assertRaises(ValueError): validate(s)
    def test_illegal_runtime_statuses(self):
        s=demo(); one(s)
        for status in ('draft','awaiting_approval','review','completed','running','changes_requested'):
            c=copy.deepcopy(s); c['tasks']['task-1']['status']=status
            with self.assertRaises((ValueError,jsonschema.ValidationError)): validate(c)
    def test_unanswered_required_profile(self):
        s=demo(); s['profile']['sections']['work'].update(status='unknown',value=None,reason='Not answered')
        with self.assertRaises((ValueError,jsonschema.ValidationError)): validate(s)
    def test_unreviewed_memory(self):
        s=demo(); one(s); start(s,'task-1'); submit(s,'task-1','Synthetic draft','Fixture'); remember(s,'lesson','Draft not reviewed',s['tasks']['task-1']['output_refs'][0],'mock')
        with self.assertRaises(ValueError): validate(s)
    def test_old_rejected_artifact_cannot_handoff(self):
        s=demo(); one(s); start(s,'task-1'); submit(s,'task-1','Mock rejected','Fixture'); old=s['tasks']['task-1']['output_refs'][0]; review(s,'task-1',0,0,0,0,False,'mock','Rejected'); retry(s,'task-1','mock'); finish(s); queue(s,'task-2','concept-writer','Draft','draft',[old],['task-1'],'key-2')
        with self.assertRaises(ValueError): validate(s)
    def test_retry_reuses_unchanged_evidence(self):
        s=demo(); one(s); start(s,'task-1'); submit(s,'task-1','Draft','Same fixture'); review(s,'task-1',0,0,0,0,True,'mock','Rework'); retry(s,'task-1','mock'); start(s,'task-1'); submit(s,'task-1','Improved','Same fixture'); validate(s); self.assertEqual(len([r for r in s['records'].values() if r['kind']=='evidence']),1)
    def test_bad_skill_metadata(self):
        s=demo(); role=next(iter(s['skills']))
        for raw in (f'---\nname: {role}\ndescription: 42\n---\nbody',f'---\nname: {role}\ndescription: &a hi\nother: *a\n---\nbody',f'---\nname: {role}\ndescription: valid\n---\nbody'):
            c=copy.deepcopy(s); c['skills'][role]=raw
            with self.assertRaises(ValueError): validate(c)
    def test_skill_path_escape(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d); base=p/'roles'; base.mkdir(); outside=p/'outside'; outside.mkdir(); (outside/'SKILL.md').write_text('not a skill'); s=demo(); r=s['team']['roles'][0]['role_id'];
            try: (base/r).symlink_to(outside,target_is_directory=True)
            except OSError: self.skipTest('symlinks unavailable')
            with self.assertRaises(ValueError): skills_from(base,s['team'])
    def test_lock(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/'state.json'
            with writer_lock(p):
                with self.assertRaises(FileExistsError):
                    with writer_lock(p): pass
            self.assertFalse(p.with_name('state.json.lock').exists())
    def test_ten_mock_tasks_and_pending_restore_no_network(self):
        count=0
        with patch.object(socket.socket,'connect',side_effect=AssertionError('network attempted')):
            for name in ('demo-studio','demo-stationery','demo-research'):
                s=demo(name); fixture(s,'brief','Fictional example only'); first=s['team']['roles'][0]['role_id']; next_role=s['team']['roles'][0]['next_roles'][0]
                for i in range(2):
                    a=f'task-{i}-a'; b=f'task-{i}-b'; queue(s,a,first,f'Extract mock item {i}','requirements',['brief'],[],f'key-{i}-a'); finish(s,a,f'Fixture result {i}'); queue(s,b,next_role,f'Draft mock item {i}','draft',s['tasks'][a]['output_refs'],[a],f'key-{i}-b'); finish(s,b,f'Fixture draft {i}'); count+=2
                queue(s,'pending',first,'Pending fixture','requirements',['brief'],[],'pending-key'); validate(s)
                with tempfile.TemporaryDirectory() as d:
                    a=pathlib.Path(d)/'bundle'; b=pathlib.Path(d)/'restored'; export(s,a); restore(a,b); self.assertEqual(s,read(b)); self.assertEqual(read(b)['tasks']['pending']['status'],'queued')
        self.assertEqual(count,12)
    def test_ten_exact_duplicates_three_ambiguous(self):
        s=demo(); one(s); role=s['team']['roles'][0]['role_id']; variants=['Extract requirements',' extract requirements ','EXTRACT REQUIREMENTS','Extract   requirements','Extract\trequirements','Ｅxtract requirements','extract REQUIREMENTS','Extract\nrequirements','EXTRACT\tREQUIREMENTS','Extract requirements ']
        for i,v in enumerate(variants):
            with self.assertRaises(ValueError): queue(s,f'dup-{i}',role,v,'requirements',['brief'],[],f'dup-key-{i}')
        for i,v in enumerate(['Extract requirement','Summarize requirements','Extract constraints']): queue(s,f'amb-{i}',role,v,'requirements',['brief'],[],f'amb-key-{i}')
        validate(s); self.assertEqual(len(s['tasks']),4) # never silently merge ambiguous cases
    def test_cli_rejection_preserves_file(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/'state.json'; s=demo(); one(s); atomic(p,s); before=p.read_bytes()
            for cmd in (['send'],['publish'],['purchase'],['schedule'],['connect'],['start','missing']):
                r=subprocess.run([sys.executable,'-m','runtime.agentos','--state',str(p),*cmd],cwd=ROOT,capture_output=True); self.assertNotEqual(r.returncode,0); self.assertEqual(p.read_bytes(),before)
if __name__=='__main__': unittest.main()
