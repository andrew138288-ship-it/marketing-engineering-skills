import unittest
from runtime.adapters import AdapterRegistry,CATALOG
class AdapterTests(unittest.TestCase):
 def setUp(self): self.r=AdapterRegistry(); self.calls=[]
 def handler(self,q): self.calls.append(q); return {'data':{'sample':True},'receipt':'fixture'}
 def bind(self,mode='mock',handler=None): self.r.bind('yichen-research',handler or self.handler,mode=mode,projects={'p'})
 def invoke(self,**kw):
  args=dict(project='p',campaign='c',agent='research',operation='read',payload={}); args.update(kw); return self.r.invoke('yichen-research',**args)
 def test_catalog(self): self.assertEqual(len(CATALOG),10)
 def test_missing(self): self.assertEqual(self.invoke()['reason'],'connector_missing')
 def test_mock(self): self.bind(); self.assertEqual(self.invoke()['state'],'simulated')
 def test_mode(self): self.bind(); self.assertEqual(self.invoke(mode='live')['reason'],'mode_mismatch'); self.assertFalse(self.calls)
 def test_project(self): self.bind(); self.assertEqual(self.invoke(project='q')['reason'],'project_not_authorized'); self.assertFalse(self.calls)
 def test_scope(self): self.bind(); self.assertEqual(self.invoke(payload={'campaign_id':'q'})['reason'],'scope_mismatch')
 def test_mutation(self): self.bind(); self.assertEqual(self.invoke(operation='publish')['reason'],'operation_not_allowed'); self.assertFalse(self.calls)
 def test_role(self): self.bind(); self.assertEqual(self.invoke(agent='ads')['reason'],'operation_not_allowed')
 def test_live_contract(self): self.bind('live'); self.assertEqual(self.invoke(mode='live')['state'],'completed')
 def test_receipt(self): self.bind('live',lambda q:{'data':{}}); self.assertEqual(self.invoke(mode='live')['reason'],'invalid_response')
 def test_error(self): self.bind(handler=lambda q:1/0); self.assertEqual(self.invoke()['reason'],'handler_error')
 def test_all_routes(self):
  for name,(agent,op) in CATALOG.items():
   self.r.bind(name,self.handler,mode='mock',projects={'p'}); self.assertEqual(self.r.invoke(name,project='p',campaign='c',agent=agent,operation=op,payload={})['state'],'simulated')
