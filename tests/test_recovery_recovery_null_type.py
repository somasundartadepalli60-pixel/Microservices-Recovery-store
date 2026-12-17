import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_recovery_null_type(self):
        config = {'recovery': None}
        with self.assertRaises(ValueError):
            simulate(config)


if __name__ == "__main__":
    unittest.main()

