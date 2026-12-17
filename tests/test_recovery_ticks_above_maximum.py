import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_ticks_above_maximum(self):
        config = {'ticks': 201}
        with self.assertRaises(ValueError):
            simulate(config)


if __name__ == "__main__":
    unittest.main()

