import unittest
from engine import simulate


class RecoveryRegression(unittest.TestCase):
    def test_services_null_type(self):
        config = {'services': None}
        with self.assertRaises(ValueError):
            simulate(config)


if __name__ == "__main__":
    unittest.main()

