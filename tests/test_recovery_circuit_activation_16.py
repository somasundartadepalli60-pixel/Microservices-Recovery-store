import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_circuit_activation_16(self):
        config = {'services': 16, 'ticks': 1, 'traffic': 49, 'capacity': 10, 'failure': 1, 'recovery': 0, 'retries': 0, 'policy': 'round-robin'}
        result = simulate(config)
        row = result["timeline"][0]
        self.assertEqual(row["states"], ["open"] * config["services"])
        self.assertEqual(row["attempts"], config["services"] * 3)
        self.assertEqual(row["blocked"], 1)
        self.assertEqual(len([e for e in row["events"] if e.endswith("opened")]), config["services"])


if __name__ == "__main__":
    unittest.main()

