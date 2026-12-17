import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_capacity_null_type(self):
        config = {'capacity': None}
        with self.assertRaises(ValueError):
            simulate(config)


if __name__ == "__main__":
    unittest.main()

