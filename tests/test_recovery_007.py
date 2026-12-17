import unittest
from engine import simulate


class TestRecoveryScenario(unittest.TestCase):

    def test_scenario(self):
        config = {
            "services": 10,
            "ticks": 17,
            "traffic": 20,
            "capacity": 1,
            "failure": 0.1,
            "recovery": 0.5,
            "policy": "round-robin",
            "retries": 3,
            "seed": 7
        }

        result = simulate(config)

        self.assertEqual(
            len(result["timeline"]),
            config["ticks"]
        )

        self.assertEqual(
            result["total"],
            config["traffic"] * config["ticks"]
        )

        self.assertEqual(
            result["success"] + result["failed"],
            result["total"]
        )

        self.assertEqual(
            result["success"],
            sum(r["success"] for r in result["timeline"])
        )

        for index, row in enumerate(result["timeline"]):
            self.assertEqual(row["tick"], index + 1)

            self.assertEqual(
                row["success"] + row["failed"],
                config["traffic"]
            )

            self.assertEqual(
                sum(row["loads"]),
                row["success"]
            )

            self.assertEqual(
                len(row["states"]),
                config["services"]
            )

            self.assertTrue(
                all(
                    0 <= load <= config["capacity"]
                    for load in row["loads"]
                )
            )

            self.assertLessEqual(
                row["attempts"],
                config["traffic"] * (config["retries"] + 1)
            )

            self.assertTrue(
                all(
                    state in ("healthy", "down", "open")
                    for state in row["states"]
                )
            )

        self.assertTrue(all(r['success'] <= config['services'] for r in result['timeline']))


if __name__ == "__main__":
    unittest.main()