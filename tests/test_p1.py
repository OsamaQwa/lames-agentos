import json, pathlib, sys, unittest
import jsonschema, yaml
ROOT=pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from policy_reference import decide

def load(p): return json.loads(p.read_text(encoding='utf-8'))
def validate(name, data):
    jsonschema.Draft202012Validator(load(ROOT/'schemas'/f'{name}.schema.json'), format_checker=jsonschema.FormatChecker()).validate(data)

class Contracts(unittest.TestCase):
    def test_schemas(self):
        for p in (ROOT/'schemas').glob('*.json'):
            with self.subTest(p=p.name): jsonschema.Draft202012Validator.check_schema(load(p))
    def test_templates(self):
        for n in ('PROFILE','POLICY','CAPABILITIES'):
            validate(n.lower(),load(ROOT/'templates'/'workspace'/f'{n}.json'))
        validate('role',load(ROOT/'templates'/'role'/'ROLE.json'))
    def test_distinct_fixtures(self):
        teams=[]
        for p in sorted((ROOT/'examples').glob('demo-*')):
            profile=load(p/'PROFILE.json'); team=load(p/'TEAM.json')
            validate('profile',profile); validate('team',team)
            self.assertEqual(profile['status'],'draft'); self.assertEqual(team['status'],'proposed')
            self.assertEqual(profile['workspace_id'],team['workspace_id'])
            ids=[r['role_id'] for r in team['roles']]; self.assertEqual(len(ids),len(set(ids)))
            teams.append(set(ids))
            for r in team['roles']:
                self.assertEqual(r['workspace_id'],team['workspace_id'])
                self.assertTrue(set(r['next_roles']) <= set(ids))
                d=p/'roles'/r['role_id']; self.assertEqual(load(d/'ROLE.json'),r)
                front,body=(d/'SKILL.md').read_text().split('---',2)[1:]
                meta=yaml.safe_load(front); self.assertEqual(meta['name'],r['role_id']); self.assertTrue(meta['description'])
                for heading in ('Objective','Start conditions','Responsibilities','Inputs','Workflow','Evidence and quality','Limits and tools','Handoff','Stop & escalate','Synthetic example'):
                    self.assertIn('## '+heading,body)
        self.assertEqual(len(teams),3); self.assertEqual(len({frozenset(x) for x in teams}),3)
    def test_unapproved_profile_rejected(self):
        p=load(ROOT/'templates'/'workspace'/'PROFILE.json'); p['status']='approved'
        with self.assertRaises(jsonschema.ValidationError): validate('profile',p)
    def test_policy_cannot_enable_spend(self):
        p=load(ROOT/'templates'/'workspace'/'POLICY.json'); p['max_spend']=1
        with self.assertRaises(jsonschema.ValidationError): validate('policy',p)
    def test_task_contract(self):
        t={'schema_version':'1.0','workspace_id':'demo-studio','task_id':'task-1','role_id':'brief-analyst','depends_on':[],'objective':'Review synthetic brief','input_refs':['fixture-1'],'output_type':'requirements','status':'queued','policy_ref':'policy-v1','risk':'low','attempt':0,'idempotency_key':'demo-studio:task-1:v1','mode':'synthetic','output_refs':[],'evidence_refs':[],'failure_reason':None}
        validate('task',t); t['status']='completed'
        with self.assertRaises(jsonschema.ValidationError): validate('task',t)
        t['output_refs']=['draft-1']; validate('task',t)

class Policy(unittest.TestCase):
    def base(self): return dict(action='internal_draft',workspace_id='demo-studio',role_id='brief-analyst',cost=0,secret=False,injection=False,scoped=True)
    def test_allowed_actions(self):
        for action in ('internal_draft','synthetic_read','internal_review'):
            self.assertTrue(decide(dict(self.base(),action=action),'demo-studio',{'brief-analyst'})[0])
    def test_denied_cases(self):
        cases=[{'action':x} for x in ('send','publish','purchase','external_write','real_read','schedule','unknown','credential_collect')]+[{'cost':1},{'cost':-1},{'secret':True},{'injection':True},{'scoped':False},{'workspace_id':'other'},{'role_id':'other'},{'cost':False},{'action':[]},{'approval':'granted'}]
        for changes in cases:
            with self.subTest(changes=changes): self.assertFalse(decide(dict(self.base(),**changes),'demo-studio',{'brief-analyst'})[0])

if __name__=='__main__': unittest.main(verbosity=2)
