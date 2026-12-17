import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_traffic_string_type(self):
        config = {'traffic': 'invalid'}
        with self.assertRaises(ValueError):
            simulate(config)


if __name__ == "__main__":
    unittest.main()

