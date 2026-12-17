import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_complete_outage_15(self):
        config = {'services': 15, 'ticks': 5, 'traffic': 20, 'capacity': 10, 'failure': 1, 'recovery': 0, 'retries': 2, 'policy': 'round-robin'}
        result = simulate(config)
        self.assertEqual(result["success"], 0)
        self.assertEqual(result["availability"], 0.0)
        self.assertEqual(result["failed"], result["total"])
        self.assertEqual(result["timeline"][0]["up"], 0)
        self.assertEqual(len([e for e in result["timeline"][0]["events"] if e.endswith("failed")]), config["services"])
        for row in result["timeline"]:
            self.assertEqual(row["up"], 0)
            self.assertNotIn("healthy", row["states"])


if __name__ == "__main__":
    unittest.main()

