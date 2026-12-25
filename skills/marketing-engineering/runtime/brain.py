"""Local project-scoped knowledge and single-touch event ledger."""
import sqlite3, json, math
KINDS={'start-here','customers','offers','voice','opinions','failed','competitor','asset','campaign','learning'}
class Brain:
 def __init__(self,path=':memory:'):
  self.db=sqlite3.connect(path)
  self.db.executescript('''CREATE TABLE IF NOT EXISTS knowledge(project TEXT,kind TEXT,key TEXT,version INTEGER,body TEXT,source TEXT,approved INTEGER,PRIMARY KEY(project,kind,key,version)); CREATE TABLE IF NOT EXISTS events(project TEXT,id TEXT,campaign TEXT,kind TEXT,amount REAL,currency TEXT,PRIMARY KEY(project,id));''')
 @staticmethod
 def check(*values):
  if not all(isinstance(v,str) and v.strip() for v in values): raise ValueError('missing identifier or source')
 def put(self,project,kind,key,body,source):
  self.check(project,kind,key,source)
  if kind not in KINDS: raise ValueError('unknown kind')
  payload=json.dumps(body,ensure_ascii=False,allow_nan=False)
  with self.db:
   self.db.execute('BEGIN IMMEDIATE')
   v=self.db.execute('SELECT COALESCE(MAX(version),0)+1 FROM knowledge WHERE project=? AND kind=? AND key=?',(project,kind,key)).fetchone()[0]
   self.db.execute('INSERT INTO knowledge VALUES(?,?,?,?,?,?,0)',(project,kind,key,v,payload,source))
  return v
 def approve(self,project,kind,key,version,*,authorized=False):
  self.check(project,kind,key)
  if authorized is not True: raise PermissionError('approval required')
  with self.db:
   if self.db.execute('UPDATE knowledge SET approved=1 WHERE project=? AND kind=? AND key=? AND version=?',(project,kind,key,version)).rowcount!=1: raise KeyError(key)
 def context(self,project,query=''):
  self.check(project)
  rows=self.db.execute('''SELECT kind,key,version,body,source FROM knowledge k WHERE project=? AND approved=1 AND version=(SELECT MAX(version) FROM knowledge WHERE project=k.project AND kind=k.kind AND key=k.key AND approved=1) ORDER BY kind,key''',(project,))
  return [dict(kind=k,key=i,version=v,body=json.loads(b),source=s) for k,i,v,b,s in rows if query.casefold() in (k+' '+i+' '+b).casefold()]
 def event(self,project,id,campaign,kind,amount,currency):
  self.check(project,id,campaign,kind,currency)
  if kind not in ('cost','revenue') or isinstance(amount,bool) or not isinstance(amount,(int,float)) or not math.isfinite(amount) or amount<0 or len(currency)!=3 or not currency.isupper(): raise ValueError('invalid event')
  with self.db:
   self.db.execute('INSERT OR IGNORE INTO events VALUES(?,?,?,?,?,?)',(project,id,campaign,kind,amount,currency))
   if self.db.execute('SELECT campaign,kind,amount,currency FROM events WHERE project=? AND id=?',(project,id)).fetchone()!=(campaign,kind,amount,currency): raise ValueError('event conflict')
 def report(self,project,campaign,currency):
  self.check(project,campaign,currency)
  totals=dict(self.db.execute('SELECT kind,SUM(amount) FROM events WHERE project=? AND campaign=? AND currency=? GROUP BY kind',(project,campaign,currency)))
  cost=totals.get('cost',0); revenue=totals.get('revenue',0)
  return dict(cost=cost,revenue=revenue,roas=revenue/cost if cost else None,currency=currency,method='caller-assigned campaign; not causal attribution')
