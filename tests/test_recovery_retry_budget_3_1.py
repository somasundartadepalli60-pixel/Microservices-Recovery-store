import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_retry_budget_3_1(self):
        config = {'services': 30, 'ticks': 1, 'traffic': 1, 'capacity': 10, 'failure': 1, 'recovery': 0, 'retries': 3, 'policy': 'round-robin'}
        result = simulate(config)
        row = result["timeline"][0]
        self.assertEqual(row["attempts"], config["traffic"] * (config["retries"] + 1))
        self.assertEqual(row["blocked"], 0)
        self.assertEqual(row["success"], 0)
        self.assertEqual(row["failed"], config["traffic"])


if __name__ == "__main__":
    unittest.main()

