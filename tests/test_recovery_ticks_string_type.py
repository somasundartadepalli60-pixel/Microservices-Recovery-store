import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_ticks_string_type(self):
        config = {'ticks': 'invalid'}
        with self.assertRaises(ValueError):
            simulate(config)


if __name__ == "__main__":
    unittest.main()

