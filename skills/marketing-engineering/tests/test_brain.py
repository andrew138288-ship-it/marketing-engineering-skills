import unittest,tempfile,os
from runtime.brain import Brain
class BrainTests(unittest.TestCase):
 def setUp(self): self.b=Brain()
 def put(self,p='p',body='hello'): return self.b.put(p,'customers','a',body,'source')
 def approve(self,v=1,p='p'): self.b.approve(p,'customers','a',v,authorized=True)
 def test_draft(self): self.put(); self.assertEqual(self.b.context('p'),[])
 def test_approval(self): self.put(); self.approve(); self.assertEqual(self.b.context('p')[0]['body'],'hello')
 def test_permission(self):
  self.put()
  with self.assertRaises(PermissionError): self.b.approve('p','customers','a',1)
 def test_versions(self):
  self.put(); self.approve(); self.assertEqual(self.put(body='new'),2); self.assertEqual(self.b.context('p')[0]['version'],1); self.approve(2); self.assertEqual(self.b.context('p')[0]['body'],'new')
 def test_isolation(self): self.put(); self.approve(); self.assertEqual(self.b.context('q'),[])
 def test_search(self): self.put(body='需求'); self.approve(); self.assertEqual(len(self.b.context('p','需求')),1); self.assertEqual(self.b.context('p','absent'),[])
 def test_source(self):
  with self.assertRaises(ValueError): self.b.put('p','customers','a','x','')
 def test_event(self):
  self.b.event('p','1','c','cost',10,'USD'); self.b.event('p','2','c','revenue',30,'USD'); self.assertEqual(self.b.report('p','c','USD')['roas'],3)
 def test_duplicate(self):
  for _ in range(2): self.b.event('p','1','c','cost',10,'USD')
  self.assertEqual(self.b.report('p','c','USD')['cost'],10)
 def test_conflict(self):
  self.b.event('p','1','c','cost',10,'USD')
  with self.assertRaises(ValueError): self.b.event('p','1','c','cost',20,'USD')
 def test_currency_scope(self):
  self.b.event('p','1','c','cost',10,'USD'); self.assertIsNone(self.b.report('p','c','EUR')['roas']); self.assertEqual(self.b.report('q','c','USD')['cost'],0)
 def test_persistence(self):
  with tempfile.TemporaryDirectory() as d:
   path=os.path.join(d,'db'); b=Brain(path); b.put('p','asset','a','x','s'); b.approve('p','asset','a',1,authorized=True); b.db.close(); c=Brain(path); self.assertEqual(c.context('p')[0]['body'],'x'); c.db.close()
