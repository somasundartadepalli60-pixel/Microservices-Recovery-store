import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_capacity_above_maximum(self):
        config = {'capacity': 101}
        with self.assertRaises(ValueError):
            simulate(config)


if __name__ == "__main__":
    unittest.main()

