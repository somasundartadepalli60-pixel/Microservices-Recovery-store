import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_recovery_cycle_17(self):
        config = {'services': 17, 'ticks': 6, 'traffic': 0, 'failure': 1, 'recovery': 1, 'policy': 'round-robin'}
        result = simulate(config)
        self.assertEqual([r["up"] for r in result["timeline"]], [0, config["services"]] * 3)
        self.assertIsNone(result["availability"])
        for row in result["timeline"]:
            expected = "failed" if row["tick"] % 2 else "recovered"
            self.assertEqual(len(row["events"]), config["services"])
            self.assertTrue(all(e.endswith(expected) for e in row["events"]))


if __name__ == "__main__":
    unittest.main()

