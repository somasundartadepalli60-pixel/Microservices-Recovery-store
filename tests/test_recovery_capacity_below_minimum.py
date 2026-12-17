import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_capacity_below_minimum(self):
        config = {'capacity': 0}
        with self.assertRaises(ValueError):
            simulate(config)


if __name__ == "__main__":
    unittest.main()

