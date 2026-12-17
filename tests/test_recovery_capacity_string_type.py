import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_capacity_string_type(self):
        config = {'capacity': 'invalid'}
        with self.assertRaises(ValueError):
            simulate(config)


if __name__ == "__main__":
    unittest.main()

