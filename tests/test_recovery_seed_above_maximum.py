import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_seed_above_maximum(self):
        config = {'seed': 1000001}
        with self.assertRaises(ValueError):
            simulate(config)


if __name__ == "__main__":
    unittest.main()

