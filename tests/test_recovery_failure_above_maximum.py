import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_failure_above_maximum(self):
        config = {'failure': 2}
        with self.assertRaises(ValueError):
            simulate(config)


if __name__ == "__main__":
    unittest.main()

