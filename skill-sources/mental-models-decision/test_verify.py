import unittest,json,copy
from pathlib import Path
from verify import validate,RULES
class Tests(unittest.TestCase):
 def setUp(self): self.d=json.loads(Path('example.json').read_text())
 def test_coverage(self): self.assertEqual(RULES,{f'M{i:02}' for i in range(1,51)})
 def test_valid(self): self.assertEqual(validate(self.d),[])
 def test_loss(self): self.d['estimated_max_loss']=101; self.assertIn('loss exceeds limit',validate(self.d))
 def test_approval(self): self.d['reversible']=False; self.assertIn('approval required',validate(self.d))
 def test_evidence(self): self.d['evidence_status']='pending'; self.assertIn('evidence pending',validate(self.d))
 def test_models(self): self.d['models'][0]['id']='fake'; self.assertIn('invalid model',validate(self.d))
 def test_options(self): self.d['options']=['a','a']; self.assertIn('need distinct options',validate(self.d))
 def test_nan(self): self.d['loss_limit']=float('nan'); self.assertIn('invalid loss_limit',validate(self.d))
 def test_high_risk(self): self.d['risk']='high'; self.assertIn('high risk checks required',validate(self.d))
 def test_missing(self): del self.d['goal']; self.assertIn('missing goal',validate(self.d))
if __name__=='__main__': unittest.main()
