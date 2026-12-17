import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_reproducibility_round_robin_1000000(self):
        config = {'services': 6, 'ticks': 20, 'traffic': 30, 'capacity': 8, 'failure': 0.3, 'recovery': 0.4, 'retries': 2, 'policy': 'round-robin', 'seed': 1000000}
        result = simulate(config)
        self.assertEqual(result, simulate(dict(config)))
        self.assertEqual(result["config"], config)
        self.assertEqual([r["tick"] for r in result["timeline"]], list(range(1, config["ticks"] + 1)))
        self.assertEqual(result["attempts"], sum(r["attempts"] for r in result["timeline"]))


if __name__ == "__main__":
    unittest.main()

