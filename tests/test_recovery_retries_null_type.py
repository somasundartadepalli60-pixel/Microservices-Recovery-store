import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_retries_null_type(self):
        config = {'retries': None}
        with self.assertRaises(ValueError):
            simulate(config)


if __name__ == "__main__":
    unittest.main()

