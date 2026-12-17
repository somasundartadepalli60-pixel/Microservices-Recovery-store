import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_retries_above_maximum(self):
        config = {'retries': 4}
        with self.assertRaises(ValueError):
            simulate(config)


if __name__ == "__main__":
    unittest.main()

