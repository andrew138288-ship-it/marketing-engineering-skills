import json,sys,math
from pathlib import Path
RULES={r['id'] for r in json.loads(Path(__file__).with_name('rules.json').read_text())}
def validate(d):
 errors=[]
 for k in ('goal','metric','baseline','review_date','stop_condition','owner'):
  if not isinstance(d.get(k),str) or not d[k].strip(): errors.append('missing '+k)
 opts=d.get('options',[])
 if not isinstance(opts,list) or len(set(x for x in opts if isinstance(x,str) and x.strip()))<2: errors.append('need distinct options')
 models=d.get('models',[])
 if not isinstance(models,list): models=[]
 ids=set()
 for m in models:
  if not isinstance(m,dict) or m.get('id') not in RULES or not all(isinstance(m.get(k),str) and m[k].strip() for k in ('analysis','evidence','limitation')): errors.append('invalid model')
  else: ids.add(m['id'])
 if len(ids)<2: errors.append('need two models')
 if d.get('risk') not in ('low','medium','high'): errors.append('invalid risk')
 if type(d.get('reversible')) is not bool: errors.append('invalid reversibility')
 if d.get('risk')=='high' or d.get('reversible') is False:
  if d.get('approval')!='approved': errors.append('approval required')
  if not {'M02','M11','M48'}<=ids: errors.append('high risk checks required')
 for k in ('loss_limit','estimated_max_loss'):
  v=d.get(k)
  if type(v) not in (int,float) or not math.isfinite(v) or v<0: errors.append('invalid '+k)
 if not any('loss' in e for e in errors) and d['estimated_max_loss']>d['loss_limit']: errors.append('loss exceeds limit')
 if d.get('evidence_status')!='verified': errors.append('evidence pending')
 return errors
if __name__=='__main__':
 e=validate(json.load(open(sys.argv[1]))); print(json.dumps({'status':'blocked' if e else 'structure_pass','errors':e},ensure_ascii=False));sys.exit(bool(e))
