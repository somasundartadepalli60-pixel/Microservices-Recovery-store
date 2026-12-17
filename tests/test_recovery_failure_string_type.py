import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_failure_string_type(self):
        config = {'failure': 'invalid'}
        with self.assertRaises(ValueError):
            simulate(config)


if __name__ == "__main__":
    unittest.main()

