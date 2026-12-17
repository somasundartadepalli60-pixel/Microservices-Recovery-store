import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_routing_random_11(self):
        config = {'services': 11, 'ticks': 4, 'traffic': 33, 'capacity': 100, 'failure': 0, 'recovery': 0, 'policy': 'random', 'retries': 0, 'seed': 42}
        result = simulate(config)
        self.assertEqual(result["availability"], 100.0)
        self.assertEqual(result["failed"], 0)
        self.assertEqual(result["attempts"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(row["up"], config["services"])
            self.assertTrue(all(s == "healthy" for s in row["states"]))


if __name__ == "__main__":
    unittest.main()

