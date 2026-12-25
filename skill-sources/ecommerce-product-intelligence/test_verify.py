import unittest
from verify import validate

class ValidatorTests(unittest.TestCase):
    def test_valid_example(self):
        data={"market":"US","platform":"Amazon","category":"x","currency":"USD","period":"30d","budget":100,"target_contribution_profit":5,
              "candidates":[{"net_price":20,"procurement":5,"packaging":1,"shipping":2,"duties":0,"payment_fee":1,"expected_service_loss":1,"acquisition_cost":2,"evidence":[{"source":"https://example.com"}]}],
              "experiment":{"budget":50,"minimum_sample":20,"window_days":7,"stop_loss":50,"success_metric":"contribution"}}
        self.assertEqual(validate(data),[])
    def test_missing_evidence(self):
        data={"market":"US","platform":"Amazon","category":"x","currency":"USD","period":"30d","budget":100,"target_contribution_profit":5,
              "candidates":[{"net_price":20,"procurement":5,"packaging":1,"shipping":2,"duties":0,"payment_fee":1,"expected_service_loss":1,"acquisition_cost":2,"evidence":[]}],
              "experiment":{"budget":50,"minimum_sample":20,"window_days":7,"stop_loss":50,"success_metric":"contribution"}}
        self.assertIn("candidate[0] has no evidence",validate(data))
    def test_missing_experiment(self):
        self.assertIn("experiment missing: budget",validate({}))
if __name__=="__main__": unittest.main()
