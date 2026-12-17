import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_recovery_above_maximum(self):
        config = {'recovery': 2}
        with self.assertRaises(ValueError):
            simulate(config)


if __name__ == "__main__":
    unittest.main()

