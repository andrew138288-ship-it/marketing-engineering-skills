import unittest,tempfile,os
from runtime.automation import Automation
from runtime.adapters import AdapterRegistry
from test_orchestrator import fixture
class AutomationTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
  self.registry=AdapterRegistry(); self.a=Automation(os.path.join(self.tmp.name,'test.db'),self.registry)
  self.addCleanup(self.a.db.close); self.addCleanup(self.a.brain.db.close)
 def run_demo(self,skills=(),inputs=None): return self.a.run('p','c',fixture() if inputs is None else inputs,skills)
 def test_context(self):
  b=self.a.brain; v=b.put('p','voice','x','approved','demo'); b.approve('p','voice','x',v,authorized=True); b.put('p','voice','y','draft','demo'); b.put('q','voice','z','other','demo'); self.assertEqual([r['key'] for r in self.run_demo()['knowledge_versions']],['x'])
 def test_mock(self):
  self.registry.bind('yichen-research',lambda r:{'data':r['payload']['context']},mode='mock',projects=['p']); self.assertEqual(self.run_demo(['yichen-research'])['calls']['yichen-research']['state'],'simulated')
 def test_missing(self): self.assertEqual(self.run_demo(['yichen-research'])['calls']['yichen-research']['reason'],'connector_missing')
 def test_blocked(self): self.assertEqual(self.run_demo(['ai-search-visibility'])['calls']['ai-search-visibility']['reason'],'agent_not_ready')
 def test_live_denied(self):
  self.registry.bind('yichen-research',lambda r:self.fail('live called'),mode='live',projects=['p']); self.assertEqual(self.run_demo(['yichen-research'])['calls']['yichen-research']['reason'],'mode_mismatch')
 def test_replay(self): self.assertEqual(self.run_demo(),self.run_demo())
 def test_revision(self):
  self.run_demo(); self.assertRaises(ValueError,self.run_demo,['dub'])
 def test_metrics(self):
  self.a.brain.event('p','1','c','cost',10,'USD'); self.a.brain.event('p','2','c','revenue',30,'USD'); self.assertEqual(self.run_demo()['metrics']['roas'],3)
 def test_no_external(self): self.assertFalse(self.run_demo()['external_executed'])
