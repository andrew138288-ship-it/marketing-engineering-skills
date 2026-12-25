import json,sys,math
from pathlib import Path
RULES={r['id'] for r in json.loads(Path(__file__).with_name('rules.json').read_text())}
def verify(d):
    for k in ('idea_id','platform','metric','window','rule_ids','min_sample','control','variant','approval_status'):
        if k not in d: raise ValueError('missing '+k)
    for k in ('idea_id','platform','metric','window'):
        if not isinstance(d[k],str) or not d[k].strip(): raise ValueError(k)
    if not isinstance(d['rule_ids'],list) or not d['rule_ids'] or not set(d['rule_ids'])<=RULES: raise ValueError('rule_ids')
    if d['approval_status'] not in ('draft','approved'): raise ValueError('approval_status')
    if type(d['min_sample']) is not int or d['min_sample']<=0: raise ValueError('min_sample')
    rates=[]; enough=True
    for k in ('control','variant'):
        n,x=d[k]['denominator'],d[k]['numerator']
        if type(n) is not int or type(x) is not int or not 0<=x<=n: raise ValueError('counts')
        rates.append(x/n if n else None); enough &= n>=d['min_sample']
    a,b=rates
    return {'status':'descriptive_only' if enough else 'insufficient_sample','control_rate':a,'variant_rate':b,'absolute_lift':None if a is None or b is None else b-a,'relative_lift':None if not a or b is None else b/a-1,'causal_claim':False}
if __name__=='__main__':
    try: print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text())),ensure_ascii=False,indent=2))
    except (ValueError,KeyError,TypeError,IndexError) as e: sys.exit(str(e))
