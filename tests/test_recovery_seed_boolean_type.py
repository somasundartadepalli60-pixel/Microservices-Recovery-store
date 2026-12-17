import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_seed_boolean_type(self):
        config = {'seed': True}
        with self.assertRaises(ValueError):
            simulate(config)


if __name__ == "__main__":
    unittest.main()

