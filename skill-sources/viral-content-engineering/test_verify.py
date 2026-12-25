import unittest,json,copy
from pathlib import Path
from verify import verify,RULES
class Tests(unittest.TestCase):
 def setUp(self): self.d=json.loads(Path(__file__).with_name('experiment.json').read_text())
 def test_coverage(self): self.assertEqual(RULES,{f'R{i:02}' for i in range(1,51)})
 def test_lift(self): self.assertAlmostEqual(verify(self.d)['relative_lift'],.375)
 def test_absolute(self): self.assertAlmostEqual(verify(self.d)['absolute_lift'],.15)
 def test_no_causality(self): self.assertFalse(verify(self.d)['causal_claim'])
 def test_small(self): self.d['min_sample']=101; self.assertEqual(verify(self.d)['status'],'insufficient_sample')
 def test_zero(self): self.d['control']['numerator']=0; self.assertIsNone(verify(self.d)['relative_lift'])
 def test_empty(self): self.d['control']={'numerator':0,'denominator':0}; self.assertIsNone(verify(self.d)['control_rate'])
 def test_bad_counts(self): self.d['control']['numerator']=101; self.assertRaises(ValueError,verify,self.d)
 def test_bad_rule(self): self.d['rule_ids']=['R99']; self.assertRaises(ValueError,verify,self.d)
 def test_missing(self): del self.d['window']; self.assertRaises(ValueError,verify,self.d)
 def test_approval(self): self.d['approval_status']='published'; self.assertRaises(ValueError,verify,self.d)
 def test_bool(self): self.d['control']['numerator']=True; self.assertRaises(ValueError,verify,self.d)
if __name__=='__main__': unittest.main()
