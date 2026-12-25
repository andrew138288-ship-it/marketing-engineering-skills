import json, sqlite3, hashlib, math
ROUTES = {'research':'customer-research','content':'repurpose','search':'ai-visibility','ads':'budget-guard','outbound':'outbound','retention':'lifecycle','analytics':'attribution'}
def decide(t):
    p=t['payload']; k=t['kind']
    if p.get('project_id',t['project_id']) != t['project_id']: return 'blocked','cross_project'
    if k=='research': return ('ready','research') if p.get('evidence') else ('blocked','missing_evidence')
    if k=='search' and not p.get('connected'): return 'blocked','missing_connector'
    if k=='outbound' and (p.get('opt_out') or p.get('existing_customer') or not p.get('verified')): return 'blocked','excluded_contact'
    if k=='retention' and (p.get('completed') or p.get('opt_out')): return 'stopped','stop_condition'
    if k=='analytics':
        cost=p.get('cost'); margin=p.get('margin')
        return 'ready',{'campaign_id':p.get('campaign_id') or 'unknown','payback':margin/cost if cost and margin is not None else None}
    if k=='ads':
        s,c,n=(p.get(x) for x in ('spend','target','signups'))
        if any(type(x) not in (int,float) or not math.isfinite(x) for x in (s,c,n)) or c<=0 or s<0 or n<0 or n%1: return 'blocked','invalid_metrics'
        if not p.get('window_complete'): return 'ready','observe'
        if (n==0 and s>=3*c) or (n>0 and s/n>2*c): return 'approval_required','recommend_pause'
        if n>=10 and s/n<c: return 'approval_required','request_budget'
        return 'ready','observe'
    return 'ready','draft_only'
class Engine:
    def __init__(self,path=':memory:'):
        self.db=sqlite3.connect(path); self.db.execute('CREATE TABLE IF NOT EXISTS audit (project TEXT, id TEXT, digest TEXT, result TEXT, PRIMARY KEY(project,id))')
    def run(self,t):
        if not isinstance(t,dict) or any(not isinstance(t.get(k),str) or not t[k].strip() for k in ('project_id','task_id','kind')) or t['kind'] not in ROUTES or not isinstance(t.get('payload'),dict): raise ValueError('invalid task')
        digest=hashlib.sha256(json.dumps(t,sort_keys=True,allow_nan=False).encode()).hexdigest()
        with self.db:
            self.db.execute('BEGIN IMMEDIATE')
            old=self.db.execute('SELECT digest,result FROM audit WHERE project=? AND id=?',(t['project_id'],t['task_id'])).fetchone()
            if old:
                if old[0]!=digest: raise ValueError('idempotency conflict')
                return json.loads(old[1])
            state,decision=decide(t)
            result=dict(project_id=t['project_id'],task_id=t['task_id'],route=ROUTES[t['kind']],state=state,decision=decision,external_executed=False)
            self.db.execute('INSERT INTO audit VALUES (?,?,?,?)',(t['project_id'],t['task_id'],digest,json.dumps(result)))
            return result

def retry_read(fn,attempts=3):
    if not 1<=attempts<=5: raise ValueError('attempts')
    for i in range(attempts):
        try: return fn()
        except (TimeoutError,ConnectionError):
            if i==attempts-1: raise
