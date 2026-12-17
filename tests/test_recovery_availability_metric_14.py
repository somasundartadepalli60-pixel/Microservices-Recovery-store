import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_availability_metric_14(self):
        config = {'services': 2, 'ticks': 1, 'traffic': 14, 'capacity': 2, 'failure': 0, 'recovery': 0, 'retries': 0, 'policy': 'least-load'}
        result = simulate(config)
        expected = min(config["traffic"], 4)
        self.assertEqual(result["success"], expected)
        self.assertEqual(result["failed"], config["traffic"] - expected)
        self.assertEqual(result["availability"], round(100 * expected / config["traffic"], 2))
        self.assertEqual(result["timeline"][0]["success"], expected)


if __name__ == "__main__":
    unittest.main()

