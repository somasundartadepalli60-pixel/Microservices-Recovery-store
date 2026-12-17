import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_seed_string_type(self):
        config = {'seed': 'invalid'}
        with self.assertRaises(ValueError):
            simulate(config)


if __name__ == "__main__":
    unittest.main()

