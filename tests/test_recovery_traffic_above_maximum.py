import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_traffic_above_maximum(self):
        config = {'traffic': 501}
        with self.assertRaises(ValueError):
            simulate(config)


if __name__ == "__main__":
    unittest.main()

