import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_capacity_saturation_16(self):
        config = {'services': 4, 'ticks': 1, 'traffic': 64, 'capacity': 16, 'failure': 0, 'recovery': 0, 'retries': 0, 'policy': 'least-load'}
        result = simulate(config)
        row = result["timeline"][0]
        self.assertEqual(row["loads"], [config["capacity"]] * config["services"])
        self.assertEqual(result["availability"], 100.0)
        self.assertEqual(row["blocked"], 0)
        self.assertEqual(row["events"], [])


if __name__ == "__main__":
    unittest.main()

