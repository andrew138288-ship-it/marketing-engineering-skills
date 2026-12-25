"""Local deterministic workflow coordinator; no network or model calls."""
import json, sqlite3, hashlib
from runtime.engine import Engine
AGENTS={'research':(), 'strategy':('research',), 'content':('strategy',), 'search':('strategy',), 'ads':('content',), 'outbound':('strategy',), 'retention':('strategy',), 'analytics':('research',)}
class Orchestrator:
 def __init__(self,path=':memory:'):
  self.engine=Engine(path); self.db=self.engine.db
  self.db.execute('CREATE TABLE IF NOT EXISTS workflows(project TEXT,campaign TEXT,digest TEXT,result TEXT,PRIMARY KEY(project,campaign))')
 def run(self,project,campaign,inputs):
  if not all(isinstance(x,str) and x.strip() for x in (project,campaign)) or not isinstance(inputs,dict): raise ValueError('invalid workflow')
  if set(inputs)-set(AGENTS) or any(not isinstance(p,dict) for p in inputs.values()): raise ValueError('invalid agent input')
  for p in inputs.values():
   if p.get('project_id',project)!=project or p.get('campaign_id',campaign)!=campaign: raise ValueError('scope mismatch')
  digest=hashlib.sha256(json.dumps(inputs,sort_keys=True,allow_nan=False).encode()).hexdigest()
  old=self.db.execute('SELECT digest,result FROM workflows WHERE project=? AND campaign=?',(project,campaign)).fetchone()
  if old:
   if old[0]!=digest: raise ValueError('workflow conflict; use new campaign revision')
   return json.loads(old[1])
  results={}
  for agent,deps in AGENTS.items():
   p=dict(inputs.get(agent,{}),project_id=project,campaign_id=campaign)
   if any(results[d]['state']!='ready' for d in deps): r={'state':'blocked','decision':'dependency_not_ready'}
   elif agent not in inputs: r={'state':'blocked','decision':'missing_input'}
   elif agent=='strategy':
    required=('audience','angle','proof','offer')
    r={'state':'ready','decision':{k:p[k] for k in required}} if all(isinstance(p.get(k),str) and p[k].strip() for k in required) else {'state':'blocked','decision':'missing_brief'}
   else:
    task_id=json.dumps([campaign,agent],separators=(',',':'))
    r=self.engine.run(dict(project_id=project,task_id=task_id,kind=agent,payload=p))
   results[agent]=dict(r,agent=agent,project_id=project,campaign_id=campaign,external_executed=False)
  result=dict(project_id=project,campaign_id=campaign,agents=results,external_executed=False)
  with self.db: self.db.execute('INSERT INTO workflows VALUES (?,?,?,?)',(project,campaign,digest,json.dumps(result)))
  return result
