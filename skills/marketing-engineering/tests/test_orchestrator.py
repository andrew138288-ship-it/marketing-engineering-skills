import unittest,tempfile,os
from runtime.orchestrator import Orchestrator

def fixture():
 return {'research':{'evidence':['synthetic review']},'strategy':{'audience':'demo','angle':'save time','proof':'synthetic demo','offer':'trial'},'content':{},'search':{'connected':False},'ads':{'spend':300,'target':100,'signups':0,'window_complete':True},'outbound':{'verified':True,'opt_out':True},'retention':{'completed':True},'analytics':{'cost':100,'margin':150}}
class WorkflowTests(unittest.TestCase):
 def run_demo(self,p=None): return Orchestrator().run('p','c',fixture() if p is None else p)['agents']
 def test_eight(self): self.assertEqual(len(self.run_demo()),8)
 def test_dependency(self):
  p=fixture(); p['research']={}; self.assertEqual(self.run_demo(p)['content']['decision'],'dependency_not_ready')
 def test_brief(self):
  p=fixture(); p['strategy']={}; self.assertEqual(self.run_demo(p)['strategy']['state'],'blocked')
 def test_ads(self): self.assertEqual(self.run_demo()['ads']['state'],'approval_required')
 def test_search(self): self.assertEqual(self.run_demo()['search']['state'],'blocked')
 def test_outbound(self): self.assertEqual(self.run_demo()['outbound']['state'],'blocked')
 def test_retention(self): self.assertEqual(self.run_demo()['retention']['state'],'stopped')
 def test_analytics(self): self.assertEqual(self.run_demo()['analytics']['decision']['payback'],1.5)
 def test_scope(self):
  p=fixture(); p['content']['campaign_id']='other'
  with self.assertRaises(ValueError): self.run_demo(p)
 def test_no_external(self): self.assertTrue(all(not r['external_executed'] for r in self.run_demo().values()))
 def test_persistence(self):
  with tempfile.TemporaryDirectory() as d:
   path=os.path.join(d,'audit.db'); a=Orchestrator(path); r=a.run('p','c',fixture()); a.db.close(); b=Orchestrator(path); self.assertEqual(r,b.run('p','c',fixture())); b.db.close()
 def test_conflict(self):
  o=Orchestrator(); p=fixture(); o.run('p','c',p); p['content']['x']=1
  with self.assertRaises(ValueError): o.run('p','c',p)
