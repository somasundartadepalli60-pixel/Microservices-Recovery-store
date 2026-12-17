import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_services_above_maximum(self):
        config = {'services': 31}
        with self.assertRaises(ValueError):
            simulate(config)


if __name__ == "__main__":
    unittest.main()

