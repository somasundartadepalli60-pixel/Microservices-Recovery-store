import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_seed_null_type(self):
        config = {'seed': None}
        with self.assertRaises(ValueError):
            simulate(config)


if __name__ == "__main__":
    unittest.main()

