"""Sequential local dry-run integration. No live or mutation transport."""
import json
from runtime.orchestrator import Orchestrator
from runtime.brain import Brain
from runtime.adapters import CATALOG

class Automation:
 def __init__(self,path,registry):
  self.coordinator=Orchestrator(path); self.brain=Brain(path); self.registry=registry
  self.db=self.coordinator.db
  self.db.execute('CREATE TABLE IF NOT EXISTS automation(project TEXT,campaign TEXT,request TEXT,result TEXT,PRIMARY KEY(project,campaign))')
 def run(self,project,campaign,inputs,skills=(),currency='USD'):
  skills=tuple(skills)
  if len(set(skills))!=len(skills) or any(s not in CATALOG for s in skills): raise ValueError('invalid skills')
  if not all(isinstance(x,str) and x.strip() for x in (project,campaign,currency)): raise ValueError('invalid scope')
  request=json.dumps([inputs,skills,currency],sort_keys=True,allow_nan=False)
  old=self.db.execute('SELECT request,result FROM automation WHERE project=? AND campaign=?',(project,campaign)).fetchone()
  if old:
   if old[0]!=request: raise ValueError('revision required')
   return json.loads(old[1])
  context=self.brain.context(project)
  plan=self.coordinator.run(project,campaign,inputs)
  calls={}
  for skill in skills:
   agent,operation=CATALOG[skill]
   if plan['agents'][agent]['state']!='ready':
    calls[skill]={'state':'blocked','reason':'agent_not_ready'}; continue
   calls[skill]=self.registry.invoke(skill,project=project,campaign=campaign,agent=agent,operation=operation,payload={'context':context,'brief':inputs.get(agent,{})},mode='mock')
  result={'project_id':project,'campaign_id':campaign,'mode':'dry_run','plan':plan,'knowledge_versions':[{k:r[k] for k in ('kind','key','version')} for r in context],'calls':calls,'metrics':self.brain.report(project,campaign,currency),'external_executed':False}
  with self.db: self.db.execute('INSERT INTO automation VALUES (?,?,?,?)',(project,campaign,request,json.dumps(result,allow_nan=False)))
  return result
