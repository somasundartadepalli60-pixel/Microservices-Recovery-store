import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_recovery_below_minimum(self):
        config = {'recovery': -1}
        with self.assertRaises(ValueError):
            simulate(config)


if __name__ == "__main__":
    unittest.main()

