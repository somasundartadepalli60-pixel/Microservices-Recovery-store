import unittest
from engine import simulate

class Benchmark(unittest.TestCase):

    def test_scenario_04800(self):
        config = {'services': 2, 'ticks': 7, 'traffic': 5, 'capacity': 1, 'seed': 4800, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 5)

    def test_scenario_04801(self):
        config = {'services': 3, 'ticks': 8, 'traffic': 6, 'capacity': 2, 'seed': 4801, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_04802(self):
        config = {'services': 4, 'ticks': 2, 'traffic': 7, 'capacity': 3, 'seed': 4802, 'policy': 'random', 'failure': 0.2, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 21)

    def test_scenario_04803(self):
        config = {'services': 5, 'ticks': 3, 'traffic': 8, 'capacity': 4, 'seed': 4803, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 32)

    def test_scenario_04804(self):
        config = {'services': 6, 'ticks': 4, 'traffic': 9, 'capacity': 5, 'seed': 4804, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 9)

    def test_scenario_04805(self):
        config = {'services': 7, 'ticks': 5, 'traffic': 10, 'capacity': 6, 'seed': 4805, 'policy': 'random', 'failure': 0.0, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 20)

    def test_scenario_04806(self):
        config = {'services': 8, 'ticks': 6, 'traffic': 11, 'capacity': 7, 'seed': 4806, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 33)

    def test_scenario_04807(self):
        config = {'services': 9, 'ticks': 7, 'traffic': 12, 'capacity': 8, 'seed': 4807, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_04808(self):
        config = {'services': 2, 'ticks': 8, 'traffic': 13, 'capacity': 9, 'seed': 4808, 'policy': 'random', 'failure': 0.3, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 13)

    def test_scenario_04809(self):
        config = {'services': 3, 'ticks': 2, 'traffic': 14, 'capacity': 10, 'seed': 4809, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 28)

    def test_scenario_04810(self):
        config = {'services': 4, 'ticks': 3, 'traffic': 15, 'capacity': 11, 'seed': 4810, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 45)

    def test_scenario_04811(self):
        config = {'services': 5, 'ticks': 4, 'traffic': 16, 'capacity': 12, 'seed': 4811, 'policy': 'random', 'failure': 0.1, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 64)

    def test_scenario_04812(self):
        config = {'services': 6, 'ticks': 5, 'traffic': 17, 'capacity': 1, 'seed': 4812, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 17)

    def test_scenario_04813(self):
        config = {'services': 7, 'ticks': 6, 'traffic': 18, 'capacity': 2, 'seed': 4813, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 36)

    def test_scenario_04814(self):
        config = {'services': 8, 'ticks': 7, 'traffic': 19, 'capacity': 3, 'seed': 4814, 'policy': 'random', 'failure': 0.4, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 57)

    def test_scenario_04815(self):
        config = {'services': 9, 'ticks': 8, 'traffic': 20, 'capacity': 4, 'seed': 4815, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 80)

    def test_scenario_04816(self):
        config = {'services': 2, 'ticks': 2, 'traffic': 21, 'capacity': 5, 'seed': 4816, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 21)

    def test_scenario_04817(self):
        config = {'services': 3, 'ticks': 3, 'traffic': 22, 'capacity': 6, 'seed': 4817, 'policy': 'random', 'failure': 0.2, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 44)

    def test_scenario_04818(self):
        config = {'services': 4, 'ticks': 4, 'traffic': 23, 'capacity': 7, 'seed': 4818, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 69)

    def test_scenario_04819(self):
        config = {'services': 5, 'ticks': 5, 'traffic': 24, 'capacity': 8, 'seed': 4819, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 96)

    def test_scenario_04820(self):
        config = {'services': 6, 'ticks': 6, 'traffic': 25, 'capacity': 9, 'seed': 4820, 'policy': 'random', 'failure': 0.0, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 25)

    def test_scenario_04821(self):
        config = {'services': 7, 'ticks': 7, 'traffic': 26, 'capacity': 10, 'seed': 4821, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 52)

    def test_scenario_04822(self):
        config = {'services': 8, 'ticks': 8, 'traffic': 27, 'capacity': 11, 'seed': 4822, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 81)

    def test_scenario_04823(self):
        config = {'services': 9, 'ticks': 2, 'traffic': 28, 'capacity': 12, 'seed': 4823, 'policy': 'random', 'failure': 0.3, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 112)

    def test_scenario_04824(self):
        config = {'services': 2, 'ticks': 3, 'traffic': 29, 'capacity': 1, 'seed': 4824, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 29)

    def test_scenario_04825(self):
        config = {'services': 3, 'ticks': 4, 'traffic': 30, 'capacity': 2, 'seed': 4825, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 60)

    def test_scenario_04826(self):
        config = {'services': 4, 'ticks': 5, 'traffic': 31, 'capacity': 3, 'seed': 4826, 'policy': 'random', 'failure': 0.1, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 93)

    def test_scenario_04827(self):
        config = {'services': 5, 'ticks': 6, 'traffic': 32, 'capacity': 4, 'seed': 4827, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 128)

    def test_scenario_04828(self):
        config = {'services': 6, 'ticks': 7, 'traffic': 33, 'capacity': 5, 'seed': 4828, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 33)

    def test_scenario_04829(self):
        config = {'services': 7, 'ticks': 8, 'traffic': 34, 'capacity': 6, 'seed': 4829, 'policy': 'random', 'failure': 0.4, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 68)

    def test_scenario_04830(self):
        config = {'services': 8, 'ticks': 2, 'traffic': 0, 'capacity': 7, 'seed': 4830, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_04831(self):
        config = {'services': 9, 'ticks': 3, 'traffic': 1, 'capacity': 8, 'seed': 4831, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 4)

    def test_scenario_04832(self):
        config = {'services': 2, 'ticks': 4, 'traffic': 2, 'capacity': 9, 'seed': 4832, 'policy': 'random', 'failure': 0.2, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 2)

    def test_scenario_04833(self):
        config = {'services': 3, 'ticks': 5, 'traffic': 3, 'capacity': 10, 'seed': 4833, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 6)

    def test_scenario_04834(self):
        config = {'services': 4, 'ticks': 6, 'traffic': 4, 'capacity': 11, 'seed': 4834, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_04835(self):
        config = {'services': 5, 'ticks': 7, 'traffic': 5, 'capacity': 12, 'seed': 4835, 'policy': 'random', 'failure': 0.0, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 20)

    def test_scenario_04836(self):
        config = {'services': 6, 'ticks': 8, 'traffic': 6, 'capacity': 1, 'seed': 4836, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 6)

    def test_scenario_04837(self):
        config = {'services': 7, 'ticks': 2, 'traffic': 7, 'capacity': 2, 'seed': 4837, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 14)

    def test_scenario_04838(self):
        config = {'services': 8, 'ticks': 3, 'traffic': 8, 'capacity': 3, 'seed': 4838, 'policy': 'random', 'failure': 0.3, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_04839(self):
        config = {'services': 9, 'ticks': 4, 'traffic': 9, 'capacity': 4, 'seed': 4839, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 36)

    def test_scenario_04840(self):
        config = {'services': 2, 'ticks': 5, 'traffic': 10, 'capacity': 5, 'seed': 4840, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 10)

    def test_scenario_04841(self):
        config = {'services': 3, 'ticks': 6, 'traffic': 11, 'capacity': 6, 'seed': 4841, 'policy': 'random', 'failure': 0.1, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 22)

    def test_scenario_04842(self):
        config = {'services': 4, 'ticks': 7, 'traffic': 12, 'capacity': 7, 'seed': 4842, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 36)

    def test_scenario_04843(self):
        config = {'services': 5, 'ticks': 8, 'traffic': 13, 'capacity': 8, 'seed': 4843, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 52)

    def test_scenario_04844(self):
        config = {'services': 6, 'ticks': 2, 'traffic': 14, 'capacity': 9, 'seed': 4844, 'policy': 'random', 'failure': 0.4, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 14)

    def test_scenario_04845(self):
        config = {'services': 7, 'ticks': 3, 'traffic': 15, 'capacity': 10, 'seed': 4845, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 30)

    def test_scenario_04846(self):
        config = {'services': 8, 'ticks': 4, 'traffic': 16, 'capacity': 11, 'seed': 4846, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_04847(self):
        config = {'services': 9, 'ticks': 5, 'traffic': 17, 'capacity': 12, 'seed': 4847, 'policy': 'random', 'failure': 0.2, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 68)

    def test_scenario_04848(self):
        config = {'services': 2, 'ticks': 6, 'traffic': 18, 'capacity': 1, 'seed': 4848, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 18)

    def test_scenario_04849(self):
        config = {'services': 3, 'ticks': 7, 'traffic': 19, 'capacity': 2, 'seed': 4849, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 38)

    def test_scenario_04850(self):
        config = {'services': 4, 'ticks': 8, 'traffic': 20, 'capacity': 3, 'seed': 4850, 'policy': 'random', 'failure': 0.0, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 60)

    def test_scenario_04851(self):
        config = {'services': 5, 'ticks': 2, 'traffic': 21, 'capacity': 4, 'seed': 4851, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 84)

    def test_scenario_04852(self):
        config = {'services': 6, 'ticks': 3, 'traffic': 22, 'capacity': 5, 'seed': 4852, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 22)

    def test_scenario_04853(self):
        config = {'services': 7, 'ticks': 4, 'traffic': 23, 'capacity': 6, 'seed': 4853, 'policy': 'random', 'failure': 0.3, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 46)

    def test_scenario_04854(self):
        config = {'services': 8, 'ticks': 5, 'traffic': 24, 'capacity': 7, 'seed': 4854, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 72)

    def test_scenario_04855(self):
        config = {'services': 9, 'ticks': 6, 'traffic': 25, 'capacity': 8, 'seed': 4855, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 100)

    def test_scenario_04856(self):
        config = {'services': 2, 'ticks': 7, 'traffic': 26, 'capacity': 9, 'seed': 4856, 'policy': 'random', 'failure': 0.1, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 26)

    def test_scenario_04857(self):
        config = {'services': 3, 'ticks': 8, 'traffic': 27, 'capacity': 10, 'seed': 4857, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 54)

    def test_scenario_04858(self):
        config = {'services': 4, 'ticks': 2, 'traffic': 28, 'capacity': 11, 'seed': 4858, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 84)

    def test_scenario_04859(self):
        config = {'services': 5, 'ticks': 3, 'traffic': 29, 'capacity': 12, 'seed': 4859, 'policy': 'random', 'failure': 0.4, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 116)

    def test_scenario_04860(self):
        config = {'services': 6, 'ticks': 4, 'traffic': 30, 'capacity': 1, 'seed': 4860, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 30)

    def test_scenario_04861(self):
        config = {'services': 7, 'ticks': 5, 'traffic': 31, 'capacity': 2, 'seed': 4861, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 62)

    def test_scenario_04862(self):
        config = {'services': 8, 'ticks': 6, 'traffic': 32, 'capacity': 3, 'seed': 4862, 'policy': 'random', 'failure': 0.2, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 96)

    def test_scenario_04863(self):
        config = {'services': 9, 'ticks': 7, 'traffic': 33, 'capacity': 4, 'seed': 4863, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 132)

    def test_scenario_04864(self):
        config = {'services': 2, 'ticks': 8, 'traffic': 34, 'capacity': 5, 'seed': 4864, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 34)

    def test_scenario_04865(self):
        config = {'services': 3, 'ticks': 2, 'traffic': 0, 'capacity': 6, 'seed': 4865, 'policy': 'random', 'failure': 0.0, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_04866(self):
        config = {'services': 4, 'ticks': 3, 'traffic': 1, 'capacity': 7, 'seed': 4866, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 3)

    def test_scenario_04867(self):
        config = {'services': 5, 'ticks': 4, 'traffic': 2, 'capacity': 8, 'seed': 4867, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 8)

    def test_scenario_04868(self):
        config = {'services': 6, 'ticks': 5, 'traffic': 3, 'capacity': 9, 'seed': 4868, 'policy': 'random', 'failure': 0.3, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 3)

    def test_scenario_04869(self):
        config = {'services': 7, 'ticks': 6, 'traffic': 4, 'capacity': 10, 'seed': 4869, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 8)

    def test_scenario_04870(self):
        config = {'services': 8, 'ticks': 7, 'traffic': 5, 'capacity': 11, 'seed': 4870, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 15)

    def test_scenario_04871(self):
        config = {'services': 9, 'ticks': 8, 'traffic': 6, 'capacity': 12, 'seed': 4871, 'policy': 'random', 'failure': 0.1, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_04872(self):
        config = {'services': 2, 'ticks': 2, 'traffic': 7, 'capacity': 1, 'seed': 4872, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 7)

    def test_scenario_04873(self):
        config = {'services': 3, 'ticks': 3, 'traffic': 8, 'capacity': 2, 'seed': 4873, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 16)

    def test_scenario_04874(self):
        config = {'services': 4, 'ticks': 4, 'traffic': 9, 'capacity': 3, 'seed': 4874, 'policy': 'random', 'failure': 0.4, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 27)

    def test_scenario_04875(self):
        config = {'services': 5, 'ticks': 5, 'traffic': 10, 'capacity': 4, 'seed': 4875, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 40)

    def test_scenario_04876(self):
        config = {'services': 6, 'ticks': 6, 'traffic': 11, 'capacity': 5, 'seed': 4876, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 11)

    def test_scenario_04877(self):
        config = {'services': 7, 'ticks': 7, 'traffic': 12, 'capacity': 6, 'seed': 4877, 'policy': 'random', 'failure': 0.2, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_04878(self):
        config = {'services': 8, 'ticks': 8, 'traffic': 13, 'capacity': 7, 'seed': 4878, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 39)

    def test_scenario_04879(self):
        config = {'services': 9, 'ticks': 2, 'traffic': 14, 'capacity': 8, 'seed': 4879, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 56)

    def test_scenario_04880(self):
        config = {'services': 2, 'ticks': 3, 'traffic': 15, 'capacity': 9, 'seed': 4880, 'policy': 'random', 'failure': 0.0, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 15)

    def test_scenario_04881(self):
        config = {'services': 3, 'ticks': 4, 'traffic': 16, 'capacity': 10, 'seed': 4881, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 32)

    def test_scenario_04882(self):
        config = {'services': 4, 'ticks': 5, 'traffic': 17, 'capacity': 11, 'seed': 4882, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 51)

    def test_scenario_04883(self):
        config = {'services': 5, 'ticks': 6, 'traffic': 18, 'capacity': 12, 'seed': 4883, 'policy': 'random', 'failure': 0.3, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 72)

    def test_scenario_04884(self):
        config = {'services': 6, 'ticks': 7, 'traffic': 19, 'capacity': 1, 'seed': 4884, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 19)

    def test_scenario_04885(self):
        config = {'services': 7, 'ticks': 8, 'traffic': 20, 'capacity': 2, 'seed': 4885, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 40)

    def test_scenario_04886(self):
        config = {'services': 8, 'ticks': 2, 'traffic': 21, 'capacity': 3, 'seed': 4886, 'policy': 'random', 'failure': 0.1, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 63)

    def test_scenario_04887(self):
        config = {'services': 9, 'ticks': 3, 'traffic': 22, 'capacity': 4, 'seed': 4887, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 88)

    def test_scenario_04888(self):
        config = {'services': 2, 'ticks': 4, 'traffic': 23, 'capacity': 5, 'seed': 4888, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 23)

    def test_scenario_04889(self):
        config = {'services': 3, 'ticks': 5, 'traffic': 24, 'capacity': 6, 'seed': 4889, 'policy': 'random', 'failure': 0.4, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_04890(self):
        config = {'services': 4, 'ticks': 6, 'traffic': 25, 'capacity': 7, 'seed': 4890, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 75)

    def test_scenario_04891(self):
        config = {'services': 5, 'ticks': 7, 'traffic': 26, 'capacity': 8, 'seed': 4891, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 104)

    def test_scenario_04892(self):
        config = {'services': 6, 'ticks': 8, 'traffic': 27, 'capacity': 9, 'seed': 4892, 'policy': 'random', 'failure': 0.2, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 27)

    def test_scenario_04893(self):
        config = {'services': 7, 'ticks': 2, 'traffic': 28, 'capacity': 10, 'seed': 4893, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 56)

    def test_scenario_04894(self):
        config = {'services': 8, 'ticks': 3, 'traffic': 29, 'capacity': 11, 'seed': 4894, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 87)

    def test_scenario_04895(self):
        config = {'services': 9, 'ticks': 4, 'traffic': 30, 'capacity': 12, 'seed': 4895, 'policy': 'random', 'failure': 0.0, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 120)

    def test_scenario_04896(self):
        config = {'services': 2, 'ticks': 5, 'traffic': 31, 'capacity': 1, 'seed': 4896, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 31)

    def test_scenario_04897(self):
        config = {'services': 3, 'ticks': 6, 'traffic': 32, 'capacity': 2, 'seed': 4897, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 64)

    def test_scenario_04898(self):
        config = {'services': 4, 'ticks': 7, 'traffic': 33, 'capacity': 3, 'seed': 4898, 'policy': 'random', 'failure': 0.3, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 99)

    def test_scenario_04899(self):
        config = {'services': 5, 'ticks': 8, 'traffic': 34, 'capacity': 4, 'seed': 4899, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 136)

    def test_scenario_04900(self):
        config = {'services': 6, 'ticks': 2, 'traffic': 0, 'capacity': 5, 'seed': 4900, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_04901(self):
        config = {'services': 7, 'ticks': 3, 'traffic': 1, 'capacity': 6, 'seed': 4901, 'policy': 'random', 'failure': 0.1, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 2)

    def test_scenario_04902(self):
        config = {'services': 8, 'ticks': 4, 'traffic': 2, 'capacity': 7, 'seed': 4902, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 6)

    def test_scenario_04903(self):
        config = {'services': 9, 'ticks': 5, 'traffic': 3, 'capacity': 8, 'seed': 4903, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_04904(self):
        config = {'services': 2, 'ticks': 6, 'traffic': 4, 'capacity': 9, 'seed': 4904, 'policy': 'random', 'failure': 0.4, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 4)

    def test_scenario_04905(self):
        config = {'services': 3, 'ticks': 7, 'traffic': 5, 'capacity': 10, 'seed': 4905, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 10)

    def test_scenario_04906(self):
        config = {'services': 4, 'ticks': 8, 'traffic': 6, 'capacity': 11, 'seed': 4906, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 18)

    def test_scenario_04907(self):
        config = {'services': 5, 'ticks': 2, 'traffic': 7, 'capacity': 12, 'seed': 4907, 'policy': 'random', 'failure': 0.2, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 28)

    def test_scenario_04908(self):
        config = {'services': 6, 'ticks': 3, 'traffic': 8, 'capacity': 1, 'seed': 4908, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 8)

    def test_scenario_04909(self):
        config = {'services': 7, 'ticks': 4, 'traffic': 9, 'capacity': 2, 'seed': 4909, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 18)

    def test_scenario_04910(self):
        config = {'services': 8, 'ticks': 5, 'traffic': 10, 'capacity': 3, 'seed': 4910, 'policy': 'random', 'failure': 0.0, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 30)

    def test_scenario_04911(self):
        config = {'services': 9, 'ticks': 6, 'traffic': 11, 'capacity': 4, 'seed': 4911, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 44)

    def test_scenario_04912(self):
        config = {'services': 2, 'ticks': 7, 'traffic': 12, 'capacity': 5, 'seed': 4912, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_04913(self):
        config = {'services': 3, 'ticks': 8, 'traffic': 13, 'capacity': 6, 'seed': 4913, 'policy': 'random', 'failure': 0.3, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 26)

    def test_scenario_04914(self):
        config = {'services': 4, 'ticks': 2, 'traffic': 14, 'capacity': 7, 'seed': 4914, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 42)

    def test_scenario_04915(self):
        config = {'services': 5, 'ticks': 3, 'traffic': 15, 'capacity': 8, 'seed': 4915, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 60)

    def test_scenario_04916(self):
        config = {'services': 6, 'ticks': 4, 'traffic': 16, 'capacity': 9, 'seed': 4916, 'policy': 'random', 'failure': 0.1, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 16)

    def test_scenario_04917(self):
        config = {'services': 7, 'ticks': 5, 'traffic': 17, 'capacity': 10, 'seed': 4917, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 34)

    def test_scenario_04918(self):
        config = {'services': 8, 'ticks': 6, 'traffic': 18, 'capacity': 11, 'seed': 4918, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 54)

    def test_scenario_04919(self):
        config = {'services': 9, 'ticks': 7, 'traffic': 19, 'capacity': 12, 'seed': 4919, 'policy': 'random', 'failure': 0.4, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 76)

    def test_scenario_04920(self):
        config = {'services': 2, 'ticks': 8, 'traffic': 20, 'capacity': 1, 'seed': 4920, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 20)

    def test_scenario_04921(self):
        config = {'services': 3, 'ticks': 2, 'traffic': 21, 'capacity': 2, 'seed': 4921, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 42)

    def test_scenario_04922(self):
        config = {'services': 4, 'ticks': 3, 'traffic': 22, 'capacity': 3, 'seed': 4922, 'policy': 'random', 'failure': 0.2, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 66)

    def test_scenario_04923(self):
        config = {'services': 5, 'ticks': 4, 'traffic': 23, 'capacity': 4, 'seed': 4923, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 92)

    def test_scenario_04924(self):
        config = {'services': 6, 'ticks': 5, 'traffic': 24, 'capacity': 5, 'seed': 4924, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_04925(self):
        config = {'services': 7, 'ticks': 6, 'traffic': 25, 'capacity': 6, 'seed': 4925, 'policy': 'random', 'failure': 0.0, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 50)

    def test_scenario_04926(self):
        config = {'services': 8, 'ticks': 7, 'traffic': 26, 'capacity': 7, 'seed': 4926, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 78)

    def test_scenario_04927(self):
        config = {'services': 9, 'ticks': 8, 'traffic': 27, 'capacity': 8, 'seed': 4927, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 108)

    def test_scenario_04928(self):
        config = {'services': 2, 'ticks': 2, 'traffic': 28, 'capacity': 9, 'seed': 4928, 'policy': 'random', 'failure': 0.3, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 28)

    def test_scenario_04929(self):
        config = {'services': 3, 'ticks': 3, 'traffic': 29, 'capacity': 10, 'seed': 4929, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 58)

    def test_scenario_04930(self):
        config = {'services': 4, 'ticks': 4, 'traffic': 30, 'capacity': 11, 'seed': 4930, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 90)

    def test_scenario_04931(self):
        config = {'services': 5, 'ticks': 5, 'traffic': 31, 'capacity': 12, 'seed': 4931, 'policy': 'random', 'failure': 0.1, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 124)

    def test_scenario_04932(self):
        config = {'services': 6, 'ticks': 6, 'traffic': 32, 'capacity': 1, 'seed': 4932, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 32)

    def test_scenario_04933(self):
        config = {'services': 7, 'ticks': 7, 'traffic': 33, 'capacity': 2, 'seed': 4933, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 66)

    def test_scenario_04934(self):
        config = {'services': 8, 'ticks': 8, 'traffic': 34, 'capacity': 3, 'seed': 4934, 'policy': 'random', 'failure': 0.4, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 102)

    def test_scenario_04935(self):
        config = {'services': 9, 'ticks': 2, 'traffic': 0, 'capacity': 4, 'seed': 4935, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_04936(self):
        config = {'services': 2, 'ticks': 3, 'traffic': 1, 'capacity': 5, 'seed': 4936, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 1)

    def test_scenario_04937(self):
        config = {'services': 3, 'ticks': 4, 'traffic': 2, 'capacity': 6, 'seed': 4937, 'policy': 'random', 'failure': 0.2, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 4)

    def test_scenario_04938(self):
        config = {'services': 4, 'ticks': 5, 'traffic': 3, 'capacity': 7, 'seed': 4938, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 9)

    def test_scenario_04939(self):
        config = {'services': 5, 'ticks': 6, 'traffic': 4, 'capacity': 8, 'seed': 4939, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 16)

    def test_scenario_04940(self):
        config = {'services': 6, 'ticks': 7, 'traffic': 5, 'capacity': 9, 'seed': 4940, 'policy': 'random', 'failure': 0.0, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 5)

    def test_scenario_04941(self):
        config = {'services': 7, 'ticks': 8, 'traffic': 6, 'capacity': 10, 'seed': 4941, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_04942(self):
        config = {'services': 8, 'ticks': 2, 'traffic': 7, 'capacity': 11, 'seed': 4942, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 21)

    def test_scenario_04943(self):
        config = {'services': 9, 'ticks': 3, 'traffic': 8, 'capacity': 12, 'seed': 4943, 'policy': 'random', 'failure': 0.3, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 32)

    def test_scenario_04944(self):
        config = {'services': 2, 'ticks': 4, 'traffic': 9, 'capacity': 1, 'seed': 4944, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 9)

    def test_scenario_04945(self):
        config = {'services': 3, 'ticks': 5, 'traffic': 10, 'capacity': 2, 'seed': 4945, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 20)

    def test_scenario_04946(self):
        config = {'services': 4, 'ticks': 6, 'traffic': 11, 'capacity': 3, 'seed': 4946, 'policy': 'random', 'failure': 0.1, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 33)

    def test_scenario_04947(self):
        config = {'services': 5, 'ticks': 7, 'traffic': 12, 'capacity': 4, 'seed': 4947, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_04948(self):
        config = {'services': 6, 'ticks': 8, 'traffic': 13, 'capacity': 5, 'seed': 4948, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 13)

    def test_scenario_04949(self):
        config = {'services': 7, 'ticks': 2, 'traffic': 14, 'capacity': 6, 'seed': 4949, 'policy': 'random', 'failure': 0.4, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 28)

    def test_scenario_04950(self):
        config = {'services': 8, 'ticks': 3, 'traffic': 15, 'capacity': 7, 'seed': 4950, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 45)

    def test_scenario_04951(self):
        config = {'services': 9, 'ticks': 4, 'traffic': 16, 'capacity': 8, 'seed': 4951, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 64)

    def test_scenario_04952(self):
        config = {'services': 2, 'ticks': 5, 'traffic': 17, 'capacity': 9, 'seed': 4952, 'policy': 'random', 'failure': 0.2, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 17)

    def test_scenario_04953(self):
        config = {'services': 3, 'ticks': 6, 'traffic': 18, 'capacity': 10, 'seed': 4953, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 36)

    def test_scenario_04954(self):
        config = {'services': 4, 'ticks': 7, 'traffic': 19, 'capacity': 11, 'seed': 4954, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 57)

    def test_scenario_04955(self):
        config = {'services': 5, 'ticks': 8, 'traffic': 20, 'capacity': 12, 'seed': 4955, 'policy': 'random', 'failure': 0.0, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 80)

    def test_scenario_04956(self):
        config = {'services': 6, 'ticks': 2, 'traffic': 21, 'capacity': 1, 'seed': 4956, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 21)

    def test_scenario_04957(self):
        config = {'services': 7, 'ticks': 3, 'traffic': 22, 'capacity': 2, 'seed': 4957, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 44)

    def test_scenario_04958(self):
        config = {'services': 8, 'ticks': 4, 'traffic': 23, 'capacity': 3, 'seed': 4958, 'policy': 'random', 'failure': 0.3, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 69)

    def test_scenario_04959(self):
        config = {'services': 9, 'ticks': 5, 'traffic': 24, 'capacity': 4, 'seed': 4959, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 96)

    def test_scenario_04960(self):
        config = {'services': 2, 'ticks': 6, 'traffic': 25, 'capacity': 5, 'seed': 4960, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 25)

    def test_scenario_04961(self):
        config = {'services': 3, 'ticks': 7, 'traffic': 26, 'capacity': 6, 'seed': 4961, 'policy': 'random', 'failure': 0.1, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 52)

    def test_scenario_04962(self):
        config = {'services': 4, 'ticks': 8, 'traffic': 27, 'capacity': 7, 'seed': 4962, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 81)

    def test_scenario_04963(self):
        config = {'services': 5, 'ticks': 2, 'traffic': 28, 'capacity': 8, 'seed': 4963, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 112)

    def test_scenario_04964(self):
        config = {'services': 6, 'ticks': 3, 'traffic': 29, 'capacity': 9, 'seed': 4964, 'policy': 'random', 'failure': 0.4, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 29)

    def test_scenario_04965(self):
        config = {'services': 7, 'ticks': 4, 'traffic': 30, 'capacity': 10, 'seed': 4965, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 60)

    def test_scenario_04966(self):
        config = {'services': 8, 'ticks': 5, 'traffic': 31, 'capacity': 11, 'seed': 4966, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 93)

    def test_scenario_04967(self):
        config = {'services': 9, 'ticks': 6, 'traffic': 32, 'capacity': 12, 'seed': 4967, 'policy': 'random', 'failure': 0.2, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 128)

    def test_scenario_04968(self):
        config = {'services': 2, 'ticks': 7, 'traffic': 33, 'capacity': 1, 'seed': 4968, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 33)

    def test_scenario_04969(self):
        config = {'services': 3, 'ticks': 8, 'traffic': 34, 'capacity': 2, 'seed': 4969, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 68)

    def test_scenario_04970(self):
        config = {'services': 4, 'ticks': 2, 'traffic': 0, 'capacity': 3, 'seed': 4970, 'policy': 'random', 'failure': 0.0, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_04971(self):
        config = {'services': 5, 'ticks': 3, 'traffic': 1, 'capacity': 4, 'seed': 4971, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 4)

    def test_scenario_04972(self):
        config = {'services': 6, 'ticks': 4, 'traffic': 2, 'capacity': 5, 'seed': 4972, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 2)

    def test_scenario_04973(self):
        config = {'services': 7, 'ticks': 5, 'traffic': 3, 'capacity': 6, 'seed': 4973, 'policy': 'random', 'failure': 0.3, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 6)

    def test_scenario_04974(self):
        config = {'services': 8, 'ticks': 6, 'traffic': 4, 'capacity': 7, 'seed': 4974, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_04975(self):
        config = {'services': 9, 'ticks': 7, 'traffic': 5, 'capacity': 8, 'seed': 4975, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 20)

    def test_scenario_04976(self):
        config = {'services': 2, 'ticks': 8, 'traffic': 6, 'capacity': 9, 'seed': 4976, 'policy': 'random', 'failure': 0.1, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 6)

    def test_scenario_04977(self):
        config = {'services': 3, 'ticks': 2, 'traffic': 7, 'capacity': 10, 'seed': 4977, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 14)

    def test_scenario_04978(self):
        config = {'services': 4, 'ticks': 3, 'traffic': 8, 'capacity': 11, 'seed': 4978, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_04979(self):
        config = {'services': 5, 'ticks': 4, 'traffic': 9, 'capacity': 12, 'seed': 4979, 'policy': 'random', 'failure': 0.4, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 36)

    def test_scenario_04980(self):
        config = {'services': 6, 'ticks': 5, 'traffic': 10, 'capacity': 1, 'seed': 4980, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 10)

    def test_scenario_04981(self):
        config = {'services': 7, 'ticks': 6, 'traffic': 11, 'capacity': 2, 'seed': 4981, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 22)

    def test_scenario_04982(self):
        config = {'services': 8, 'ticks': 7, 'traffic': 12, 'capacity': 3, 'seed': 4982, 'policy': 'random', 'failure': 0.2, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 36)

    def test_scenario_04983(self):
        config = {'services': 9, 'ticks': 8, 'traffic': 13, 'capacity': 4, 'seed': 4983, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 52)

    def test_scenario_04984(self):
        config = {'services': 2, 'ticks': 2, 'traffic': 14, 'capacity': 5, 'seed': 4984, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 14)

    def test_scenario_04985(self):
        config = {'services': 3, 'ticks': 3, 'traffic': 15, 'capacity': 6, 'seed': 4985, 'policy': 'random', 'failure': 0.0, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 30)

    def test_scenario_04986(self):
        config = {'services': 4, 'ticks': 4, 'traffic': 16, 'capacity': 7, 'seed': 4986, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_04987(self):
        config = {'services': 5, 'ticks': 5, 'traffic': 17, 'capacity': 8, 'seed': 4987, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 68)

    def test_scenario_04988(self):
        config = {'services': 6, 'ticks': 6, 'traffic': 18, 'capacity': 9, 'seed': 4988, 'policy': 'random', 'failure': 0.3, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 18)

    def test_scenario_04989(self):
        config = {'services': 7, 'ticks': 7, 'traffic': 19, 'capacity': 10, 'seed': 4989, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 38)

    def test_scenario_04990(self):
        config = {'services': 8, 'ticks': 8, 'traffic': 20, 'capacity': 11, 'seed': 4990, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 60)

    def test_scenario_04991(self):
        config = {'services': 9, 'ticks': 2, 'traffic': 21, 'capacity': 12, 'seed': 4991, 'policy': 'random', 'failure': 0.1, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 84)

    def test_scenario_04992(self):
        config = {'services': 2, 'ticks': 3, 'traffic': 22, 'capacity': 1, 'seed': 4992, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 22)

    def test_scenario_04993(self):
        config = {'services': 3, 'ticks': 4, 'traffic': 23, 'capacity': 2, 'seed': 4993, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 46)

    def test_scenario_04994(self):
        config = {'services': 4, 'ticks': 5, 'traffic': 24, 'capacity': 3, 'seed': 4994, 'policy': 'random', 'failure': 0.4, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 72)

    def test_scenario_04995(self):
        config = {'services': 5, 'ticks': 6, 'traffic': 25, 'capacity': 4, 'seed': 4995, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 100)

    def test_scenario_04996(self):
        config = {'services': 6, 'ticks': 7, 'traffic': 26, 'capacity': 5, 'seed': 4996, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 26)

    def test_scenario_04997(self):
        config = {'services': 7, 'ticks': 8, 'traffic': 27, 'capacity': 6, 'seed': 4997, 'policy': 'random', 'failure': 0.2, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 54)

    def test_scenario_04998(self):
        config = {'services': 8, 'ticks': 2, 'traffic': 28, 'capacity': 7, 'seed': 4998, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 84)

    def test_scenario_04999(self):
        config = {'services': 9, 'ticks': 3, 'traffic': 29, 'capacity': 8, 'seed': 4999, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 116)
