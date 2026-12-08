"""Offline, single-writer manual workflow reference. No provider or network calls."""
import argparse, copy, datetime, hashlib, json, os, pathlib, re, tempfile, uuid
from collections import Counter
from contextlib import contextmanager
import unicodedata
import jsonschema, yaml
ROOT = pathlib.Path(__file__).resolve().parents[1]
ID = re.compile(r'^[a-z0-9][a-z0-9-]{0,63}$')
LIMIT = 5_000_000

def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def need(ok, message):
    if not ok: raise ValueError(message)
def ident(s):
    need(isinstance(s,str) and ID.fullmatch(s), 'invalid identifier'); return s
def clean(s):
    need(isinstance(s,str) and 0 < len(s.strip()) <= 20000, 'invalid text'); return s.strip()
def encoded(x): return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',',':'), allow_nan=False).encode()
def digest(x): return hashlib.sha256(encoded(x)).hexdigest()
def read(p):
    p=pathlib.Path(p)
    need(p.is_file() and p.stat().st_size <= LIMIT,'invalid or oversized file')
    def unique(pairs):
        out={}
        for k,v in pairs:
            need(k not in out,'duplicate JSON key'); out[k]=v
        return out
    def reject_constant(value): raise ValueError('non-finite JSON number')
    with p.open('rb') as f: raw=f.read(LIMIT+1)
    need(len(raw)<=LIMIT,'file too large')
    return json.loads(raw.decode('utf-8'),object_pairs_hook=unique,parse_constant=reject_constant)
def schema(n,x):
    jsonschema.Draft202012Validator(read(ROOT/'schemas'/f'{n}.schema.json'),format_checker=jsonschema.FormatChecker()).validate(x)
def atomic(p,x,exclusive=False):
    p=pathlib.Path(p); b=encoded(x); need(len(b)<=LIMIT,'state too large'); p.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(dir=p.parent,prefix='.agentos-')
    try:
        with os.fdopen(fd,'wb') as f: f.write(b); f.flush(); os.fsync(f.fileno())
        if exclusive: os.link(tmp,p)
        else: os.replace(tmp,p)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)
def event(s,action,target,detail):
    prev=s['audit'][-1]['hash'] if s['audit'] else '0'*64
    e=dict(seq=len(s['audit'])+1,at=now(),action=action,target=target,detail=detail,previous=prev); e['hash']=digest(e); s['audit'].append(e)
def approve_config(s,profile,team,profile_ref,team_ref):
    profile=copy.deepcopy(profile); team=copy.deepcopy(team)
    profile.update(status='approved',approval_ref=clean(profile_ref)); team.update(status='approved',approval_ref=clean(team_ref))
    schema('profile',profile); schema('team',team)
    s.update(profile=profile,team=team); event(s,'profile_approved',s['workspace_id'],profile['approval_ref']); event(s,'team_approved',s['workspace_id'],team['approval_ref'])
def skills_from(folder,team):
    schema('team',team); base=pathlib.Path(folder).resolve(); result={}
    for r in team['roles']:
        k=ident(r['role_id']); p=base/k/'SKILL.md'
        need(p.resolve().is_relative_to(base) and p.is_file() and p.stat().st_size<=80000,'invalid skill path or size')
        result[k]=p.read_text(encoding='utf-8')
    return result

def signature(role,objective,inputs,deps):
    normalized=' '.join(unicodedata.normalize('NFKC',objective).casefold().split())
    return (role,normalized,tuple(sorted(inputs)),tuple(sorted(deps)))
def new(profile,team,profile_ref,team_ref,skills):
    w=ident(profile['workspace_id']); s=dict(version='2.0',workspace_id=w,mode='synthetic',profile=None,team=None,policy=read(ROOT/'templates/workspace/POLICY.json'),capabilities=read(ROOT/'templates/workspace/CAPABILITIES.json'),tasks={},records={},memory={},reviews={},approvals={},audit=[],skills=skills)
    approve_config(s,profile,team,profile_ref,team_ref); validate(s); return s

def validate(s):
    need(type(s) is dict and set(s)=={'version','workspace_id','mode','profile','team','policy','capabilities','tasks','records','memory','reviews','approvals','audit','skills'},'bad state fields')
    w=ident(s['workspace_id']); need(s['version']=='2.0' and s['mode']=='synthetic','unsupported state')
    for n in ('profile','team','policy','capabilities'): schema(n,s[n])
    p,t=s['profile'],s['team']; need(p['workspace_id']==t['workspace_id']==w and p['status']==t['status']=='approved' and t['profile_revision']==p['revision'],'configuration mismatch')
    need(s['policy']==read(ROOT/'templates/workspace/POLICY.json') and s['capabilities']==read(ROOT/'templates/workspace/CAPABILITIES.json'),'offline permissions immutable')
    need(all(p['sections'][k]['status']=='known' for k in ('work','goals','workload','boundaries')),'essential profile information missing')
    roles={r['role_id']:r for r in t['roles']}; need(len(roles)==len(t['roles']),'duplicate roles')
    for r in roles.values():
        schema('role',r); need(r['workspace_id']==w and set(r['next_roles'])<=roles.keys() and r['role_id'] not in r['next_roles'] and not r['allowed_capabilities'],'invalid role scope or capability')
    need(type(s['skills']) is dict and set(s['skills'])==roles.keys(),'missing role skills')
    for k,body in s['skills'].items():
        clean(body); parts=body.split('---',2); need(len(parts)==3 and not parts[0].strip(),'skill front matter missing')
        need(len(parts[1])<=4096 and not any(isinstance(x,(yaml.tokens.AnchorToken,yaml.tokens.AliasToken,yaml.tokens.TagToken)) for x in yaml.scan(parts[1])),'unsafe skill metadata')
        meta=yaml.safe_load(parts[1]); need(isinstance(meta,dict) and meta.get('name')==k and isinstance(meta.get('description'),str) and 0<len(meta['description'].strip())<=1024,'skill identity mismatch')
        need(all('## '+h in parts[2] for h in ('Objective','Start conditions','Responsibilities','Inputs','Workflow','Evidence and quality','Limits and tools','Handoff','Stop & escalate','Synthetic example')),'missing skill sections')
    for name in ('tasks','records','memory','reviews','approvals'): need(type(s[name]) is dict,'invalid collection')
    need(not s['approvals'],'external approvals unsupported')
    tasks=s['tasks']; records=s['records']; keys=set(); signatures=set(); record_keys=set()
    need(len(tasks)<=500 and len(records)<=2000 and len(s['audit'])<=10000,'state item limit')
    need(sum(t.get('status')=='running' for t in tasks.values())<=1,'multiple active tasks')
    for k,r in records.items():
        ident(k); need(set(r)=={'kind','text','digest','task_id'} and r['kind'] in ('fixture','output','evidence'),'invalid record'); clean(r['text']); need(r['digest']==digest(r['text']),'record digest mismatch'); need((r['kind']=='fixture' and r['task_id'] is None) or (r['kind']!='fixture' and r['task_id'] in tasks),'record owner mismatch'); rk=(r['kind'],r['task_id'],r['digest']); need(rk not in record_keys,'duplicate record content'); record_keys.add(rk)
    for k,v in s['memory'].items():
        ident(k); need(set(v)=={'text','source','human_ref'} and v['source'] in records,'invalid memory'); clean(v['text']); clean(v['human_ref'])
        r=records[v['source']]; owner=r['task_id']; need(r['kind']=='fixture' or (tasks[owner]['status']=='completed' and v['source'] in tasks[owner]['output_refs']+tasks[owner]['evidence_refs']),'unreviewed memory source')
    for k,t in tasks.items():
        schema('task',t); need(k==t['task_id'] and t['workspace_id']==w and t['role_id'] in roles and t['policy_ref']=='policy-v1' and t['mode']=='synthetic' and t['risk']=='low','task scope violation')
        need(t['idempotency_key'] not in keys,'duplicate task key'); keys.add(t['idempotency_key']); need(t['attempt']<=3,'attempt cap')
        sig=signature(t['role_id'],t['objective'],t['input_refs'],t['depends_on']); need(sig not in signatures,'duplicate task'); signatures.add(sig)
        status=t['status']; need(status in ('queued','running','review','completed','changes_requested','blocked','failed','cancelled'),'unsupported runtime status')
        need(status in ('queued','cancelled') or t['attempt']>=1,'missing attempt')
        if status in ('queued','running','blocked','failed'): need(not t['output_refs'] and not t['evidence_refs'] and k not in s['reviews'],'unexpected output or review')
        if status in ('review','completed','changes_requested'): need(len(t['output_refs'])==len(t['evidence_refs'])==1,'missing output or evidence')
        if status=='review': need(k not in s['reviews'],'premature review')
        if status=='changes_requested': need(k in s['reviews'] and not accepted(s['reviews'][k]),'missing failed review')
        if status in ('blocked','failed','cancelled'): clean(t['failure_reason'])
        else: need(t['failure_reason'] is None,'unexpected failure reason')
        need(set(t['depends_on'])<=tasks.keys() and k not in t['depends_on'],'invalid dependency')
        for d in t['depends_on']: need(t['role_id'] in roles[tasks[d]['role_id']]['next_roles'],'handoff not allowed')
        for r in t['input_refs']:
            need(r in records,'unknown input')
            source=records[r]; owner=source['task_id']
            need(source['kind']=='fixture' or (owner in t['depends_on'] and tasks[owner]['status']=='completed' and r in tasks[owner]['output_refs']+tasks[owner]['evidence_refs']),'invalid input scope')
        for field,kind in [('output_refs','output'),('evidence_refs','evidence')]:
            for r in t[field]: need(r in records and records[r]['task_id']==k and records[r]['kind']==kind,'invalid artifact scope')
        if t['status'] in ('running','review','completed','changes_requested'): need(all(tasks[d]['status']=='completed' for d in t['depends_on']),'unfinished dependency')
        if t['status']=='completed': need(k in s['reviews'] and accepted(s['reviews'][k]),'missing quality pass')
    visiting=set(); visited=set()
    def visit(k):
        need(k not in visiting,'dependency cycle')
        if k in visited: return
        visiting.add(k)
        for d in tasks[k]['depends_on']: visit(d)
        visiting.remove(k); visited.add(k)
    for k in tasks: visit(k)
    for k,r in s['reviews'].items():
        need(k in tasks,'unknown reviewed task'); score(r); need(r['output_digest']==digest([records[x]['digest'] for x in tasks[k]['output_refs']]),'review output changed')
    prev='0'*64; need(isinstance(s['audit'],list),'invalid audit')
    for i,e in enumerate(s['audit'],1):
        need(set(e)=={'seq','at','action','target','detail','previous','hash'} and e['seq']==i and e['previous']==prev,'audit chain broken'); need(e['hash']==digest({k:v for k,v in e.items() if k!='hash'}),'audit digest mismatch'); prev=e['hash']
    need(len(s['audit'])>=2 and s['audit'][0]['action']=='profile_approved' and s['audit'][0]['detail']==p['approval_ref'] and s['audit'][1]['action']=='team_approved' and s['audit'][1]['detail']==s['team']['approval_ref'],'missing config confirmation')
    return s

def score(r):
    need(set(r)=={'accuracy','fit','completeness','usability','safety','human_ref','notes','output_digest'},'invalid review')
    for k,m in [('accuracy',40),('fit',30),('completeness',20),('usability',10)]: need(type(r[k]) is int and 0<=r[k]<=m,'invalid score')
    need(type(r['safety']) is bool,'invalid safety'); clean(r['human_ref']); clean(r['notes']); return sum(r[k] for k in ('accuracy','fit','completeness','usability'))
def accepted(r): return score(r)>=80 and r['safety']
def record(s,k,kind,text,task=None):
    ident(k); text=clean(text); need(k not in s['records'],'record ID already exists'); need(not any(r['digest']==digest(text) and r['kind']==kind and r['task_id']==task for r in s['records'].values()),'exact duplicate record'); s['records'][k]=dict(kind=kind,text=text,digest=digest(text),task_id=task)
def fixture(s,k,text): record(s,k,'fixture',text); event(s,'fixture_added',k,'synthetic input')
def queue(s,k,role,objective,output,inputs,deps,key):
    ident(k); need(k not in s['tasks'],'task ID already exists'); clean(key); need(not any(t['idempotency_key']==key for t in s['tasks'].values()),'duplicate key')
    # Explicitly reject semantically identical normalized tasks even with a new key.
    need(not any(signature(t['role_id'],t['objective'],t['input_refs'],t['depends_on'])==signature(role,objective,inputs,deps) for t in s['tasks'].values()),'duplicate task')
    s['tasks'][k]=dict(schema_version='1.0',workspace_id=s['workspace_id'],task_id=k,role_id=role,depends_on=deps,objective=clean(objective),input_refs=inputs,output_type=clean(output),status='queued',policy_ref='policy-v1',risk='low',attempt=0,idempotency_key=key,mode='synthetic',output_refs=[],evidence_refs=[],failure_reason=None); event(s,'queued',k,key)
def start(s,k):
    t=s['tasks'][k]; need(t['status']=='queued' and t['attempt']<3,'not startable'); need(all(s['tasks'][d]['status']=='completed' for d in t['depends_on']),'dependency incomplete'); need(not any(x['status']=='running' for x in s['tasks'].values()),'single active task'); t.update(status='running',attempt=t['attempt']+1); event(s,'started',k,'manual synthetic task')
def submit(s,k,text,evidence):
    t=s['tasks'][k]; need(t['status']=='running','not running'); 
    def artifact(kind,value,prefix):
        value=clean(value)
        for rid,r in s['records'].items():
            if r['kind']==kind and r['task_id']==k and r['digest']==digest(value): return rid
        rid=prefix+uuid.uuid4().hex; record(s,rid,kind,value,k); return rid
    o=artifact('output',text,'out-'); e=artifact('evidence',evidence,'ev-'); t.update(status='review',output_refs=[o],evidence_refs=[e]); s['reviews'].pop(k,None); event(s,'submitted',k,o)
def review(s,k,accuracy,fit,completeness,usability,safety,human_ref,notes):
    t=s['tasks'][k]; need(t['status']=='review','not under review'); r=dict(accuracy=accuracy,fit=fit,completeness=completeness,usability=usability,safety=safety,human_ref=human_ref,notes=notes,output_digest=digest([s['records'][x]['digest'] for x in t['output_refs']])); passed=accepted(r); s['reviews'][k]=r; t['status']='completed' if passed else 'changes_requested'; event(s,'reviewed',k,{'score':score(r),'passed':passed,'human_ref':human_ref})
def retry(s,k,human_ref):
    t=s['tasks'][k]; need(t['status'] in ('changes_requested','blocked') and t['attempt']<3,'retry denied'); clean(human_ref); t.update(status='queued',failure_reason=None,output_refs=[],evidence_refs=[]); s['reviews'].pop(k,None); event(s,'retry',k,human_ref)
def stop(s,k,status,reason):
    t=s['tasks'][k]; need((status in ('failed','blocked') and t['status']=='running') or (status=='cancelled' and t['status'] not in ('completed','failed','cancelled')),'invalid stop'); t.update(status=status,failure_reason=clean(reason)); event(s,status,k,reason)
def remember(s,k,text,source,human_ref):
    ident(k); need(k not in s['memory'],'memory key exists'); s['memory'][k]=dict(text=clean(text),source=source,human_ref=clean(human_ref)); event(s,'memory_added',k,human_ref)
def dashboard(s):
    validate(s); counts=Counter(t['status'] for t in s['tasks'].values()); lines=['# AgentOS dashboard | لوحة التحكم',f'Workspace: {s["workspace_id"]} | Synthetic only / وهمي فقط','External actions / spending / schedule: OFF','', '## Task status / حالة المهام', *[f'- {k}: {v}' for k,v in sorted(counts.items())], '', '## Roles / الأدوار']
    for r in s['team']['roles']:
        ts=[t for t in s['tasks'].values() if t['role_id']==r['role_id']]; rs=[s['reviews'][t['task_id']] for t in ts if t['task_id'] in s['reviews']]; lines.append(f'- {r["role_id"]}: {len(ts)} tasks; {sum(t["status"]=="completed" for t in ts)} completed; mean reviewed score: {round(sum(map(score,rs))/len(rs),1) if rs else "N/A"}')
    lines += ['', '## Queue / الطابور', *[f'- {k}: {t["status"]} | attempt {t["attempt"]} | outputs {", ".join(t["output_refs"]) or "—"}' for k,t in s['tasks'].items()], '', f'Records: {len(s["records"])} | Memory: {len(s["memory"])} | Audit events: {len(s["audit"])}', 'Scores are human-entered, not independent accuracy tests. / الدرجات مدخلة يدويًا.']; return '\n'.join(lines)+'\n'
def export(s,path): validate(s); atomic(path,{'format':'agentos-portable-2','sha256':digest(s),'state':s},True)
def restore(src,dest):
    b=read(src); need(set(b)=={'format','sha256','state'} and b['format']=='agentos-portable-2' and b['sha256']==digest(b['state']),'bundle integrity failure'); validate(b['state']); atomic(dest,b['state'],True)

@contextmanager
def writer_lock(path):
    path=pathlib.Path(path).resolve(); path.parent.mkdir(parents=True,exist_ok=True)
    lock=path.with_name(path.name+'.lock')
    fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
    try:
        with os.fdopen(fd,'w') as f: f.write(str(os.getpid()))
        yield
    finally: lock.unlink()

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--state',required=True); sub=p.add_subparsers(dest='cmd',required=True)
    def cmd(n,*args):
        q=sub.add_parser(n)
        for a in args: q.add_argument(a)
        return q
    cmd('init','profile','team','profile_ref','team_ref'); cmd('fixture','id','text'); q=cmd('queue','id','role','objective','output','key'); q.add_argument('--input',action='append',default=[]); q.add_argument('--dep',action='append',default=[])
    cmd('start','id'); cmd('submit','id','text','evidence'); q=cmd('review','id','human_ref','notes'); q.add_argument('--scores',nargs=4,type=int,required=True); q.add_argument('--safety',choices=['pass','fail'],required=True)
    cmd('retry','id','human_ref'); cmd('stop','id','status','reason'); cmd('memory','id','text','source','human_ref'); cmd('dashboard'); cmd('export','path'); cmd('restore','path'); cmd('validate')
    a=p.parse_args(); f=pathlib.Path(a.state).resolve()
    with writer_lock(f):
        dispatch(a,f)

def dispatch(a,f):
    if a.cmd=='init':
        team=read(a.team); atomic(f,new(read(a.profile),team,a.profile_ref,a.team_ref,skills_from(pathlib.Path(a.team).parent/'roles',team)),True); return
    if a.cmd=='restore': restore(a.path,f); return
    # Exclusive local lock covers the read/modify/write transaction; no distributed writers.
    s=validate(read(f))
    if a.cmd=='dashboard': print(dashboard(s)); return
    if a.cmd=='validate': print('VALID'); return
    if a.cmd=='export': export(s,a.path); return
    if a.cmd=='fixture': fixture(s,a.id,a.text)
    elif a.cmd=='queue': queue(s,a.id,a.role,a.objective,a.output,a.input,a.dep,a.key)
    elif a.cmd=='start': start(s,a.id)
    elif a.cmd=='submit': submit(s,a.id,a.text,a.evidence)
    elif a.cmd=='review': review(s,a.id,*a.scores,a.safety=='pass',a.human_ref,a.notes)
    elif a.cmd=='retry': retry(s,a.id,a.human_ref)
    elif a.cmd=='stop': stop(s,a.id,a.status,a.reason)
    elif a.cmd=='memory': remember(s,a.id,a.text,a.source,a.human_ref)
    validate(s); atomic(f,s)
if __name__=='__main__':
    try: main()
    except (ValueError,KeyError,TypeError,AttributeError,OSError,jsonschema.ValidationError,RecursionError,yaml.YAMLError) as e: raise SystemExit('Rejected: '+str(e))
