import unittest
from runtime.engine import Engine,retry_read
class Test(unittest.TestCase):
 def run_task(self,k,p): return Engine().run(dict(project_id='p',task_id='1',kind=k,payload=p))
 def test_evidence(self): self.assertEqual(self.run_task('research',{})['state'],'blocked')
 def test_attribution(self): self.assertEqual(self.run_task('analytics',{'cost':0})['decision'],{'campaign_id':'unknown','payback':None})
 def test_pause(self): self.assertEqual(self.run_task('ads',dict(spend=300,target=100,signups=0,window_complete=True))['decision'],'recommend_pause')
 def test_optout(self): self.assertEqual(self.run_task('outbound',dict(opt_out=True,verified=True))['state'],'blocked')
 def test_connector(self): self.assertEqual(self.run_task('search',{})['state'],'blocked')
 def test_stop(self): self.assertEqual(self.run_task('retention',dict(completed=True))['state'],'stopped')
 def test_budget(self): self.assertEqual(self.run_task('ads',dict(spend=500,target=100,signups=10,window_complete=True))['state'],'approval_required')
 def test_project(self): self.assertEqual(self.run_task('content',dict(project_id='other'))['state'],'blocked')
 def test_delay(self): self.assertEqual(self.run_task('ads',dict(spend=300,target=100,signups=0))['decision'],'observe')
 def test_invalid(self): self.assertEqual(self.run_task('ads',dict(spend=300,target=0,signups=0))['state'],'blocked')
 def test_idempotent(self):
  e=Engine(); t=dict(project_id='p',task_id='1',kind='content',payload={}); self.assertEqual(e.run(t),e.run(t)); t['payload']['x']=1
  with self.assertRaises(ValueError): e.run(t)
 def test_retry(self):
  calls=[]
  def f():
   calls.append(1)
   if len(calls)<3: raise TimeoutError()
   return 7
  self.assertEqual(retry_read(f),7)
 def test_no_execution(self): self.assertFalse(self.run_task('content',{})['external_executed'])
if __name__=='__main__': unittest.main()
