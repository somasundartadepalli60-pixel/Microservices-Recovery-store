import unittest
from engine import simulate

class Benchmark(unittest.TestCase):

    def test_scenario_04600(self):
        config = {'services': 2, 'ticks': 3, 'traffic': 15, 'capacity': 5, 'seed': 4600, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 15)

    def test_scenario_04601(self):
        config = {'services': 3, 'ticks': 4, 'traffic': 16, 'capacity': 6, 'seed': 4601, 'policy': 'random', 'failure': 0.1, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 32)

    def test_scenario_04602(self):
        config = {'services': 4, 'ticks': 5, 'traffic': 17, 'capacity': 7, 'seed': 4602, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 51)

    def test_scenario_04603(self):
        config = {'services': 5, 'ticks': 6, 'traffic': 18, 'capacity': 8, 'seed': 4603, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 72)

    def test_scenario_04604(self):
        config = {'services': 6, 'ticks': 7, 'traffic': 19, 'capacity': 9, 'seed': 4604, 'policy': 'random', 'failure': 0.4, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 19)

    def test_scenario_04605(self):
        config = {'services': 7, 'ticks': 8, 'traffic': 20, 'capacity': 10, 'seed': 4605, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 40)

    def test_scenario_04606(self):
        config = {'services': 8, 'ticks': 2, 'traffic': 21, 'capacity': 11, 'seed': 4606, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 63)

    def test_scenario_04607(self):
        config = {'services': 9, 'ticks': 3, 'traffic': 22, 'capacity': 12, 'seed': 4607, 'policy': 'random', 'failure': 0.2, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 88)

    def test_scenario_04608(self):
        config = {'services': 2, 'ticks': 4, 'traffic': 23, 'capacity': 1, 'seed': 4608, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 23)

    def test_scenario_04609(self):
        config = {'services': 3, 'ticks': 5, 'traffic': 24, 'capacity': 2, 'seed': 4609, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_04610(self):
        config = {'services': 4, 'ticks': 6, 'traffic': 25, 'capacity': 3, 'seed': 4610, 'policy': 'random', 'failure': 0.0, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 75)

    def test_scenario_04611(self):
        config = {'services': 5, 'ticks': 7, 'traffic': 26, 'capacity': 4, 'seed': 4611, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 104)

    def test_scenario_04612(self):
        config = {'services': 6, 'ticks': 8, 'traffic': 27, 'capacity': 5, 'seed': 4612, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 27)

    def test_scenario_04613(self):
        config = {'services': 7, 'ticks': 2, 'traffic': 28, 'capacity': 6, 'seed': 4613, 'policy': 'random', 'failure': 0.3, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 56)

    def test_scenario_04614(self):
        config = {'services': 8, 'ticks': 3, 'traffic': 29, 'capacity': 7, 'seed': 4614, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 87)

    def test_scenario_04615(self):
        config = {'services': 9, 'ticks': 4, 'traffic': 30, 'capacity': 8, 'seed': 4615, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 120)

    def test_scenario_04616(self):
        config = {'services': 2, 'ticks': 5, 'traffic': 31, 'capacity': 9, 'seed': 4616, 'policy': 'random', 'failure': 0.1, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 31)

    def test_scenario_04617(self):
        config = {'services': 3, 'ticks': 6, 'traffic': 32, 'capacity': 10, 'seed': 4617, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 64)

    def test_scenario_04618(self):
        config = {'services': 4, 'ticks': 7, 'traffic': 33, 'capacity': 11, 'seed': 4618, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 99)

    def test_scenario_04619(self):
        config = {'services': 5, 'ticks': 8, 'traffic': 34, 'capacity': 12, 'seed': 4619, 'policy': 'random', 'failure': 0.4, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 136)

    def test_scenario_04620(self):
        config = {'services': 6, 'ticks': 2, 'traffic': 0, 'capacity': 1, 'seed': 4620, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_04621(self):
        config = {'services': 7, 'ticks': 3, 'traffic': 1, 'capacity': 2, 'seed': 4621, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 2)

    def test_scenario_04622(self):
        config = {'services': 8, 'ticks': 4, 'traffic': 2, 'capacity': 3, 'seed': 4622, 'policy': 'random', 'failure': 0.2, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 6)

    def test_scenario_04623(self):
        config = {'services': 9, 'ticks': 5, 'traffic': 3, 'capacity': 4, 'seed': 4623, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_04624(self):
        config = {'services': 2, 'ticks': 6, 'traffic': 4, 'capacity': 5, 'seed': 4624, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 4)

    def test_scenario_04625(self):
        config = {'services': 3, 'ticks': 7, 'traffic': 5, 'capacity': 6, 'seed': 4625, 'policy': 'random', 'failure': 0.0, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 10)

    def test_scenario_04626(self):
        config = {'services': 4, 'ticks': 8, 'traffic': 6, 'capacity': 7, 'seed': 4626, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 18)

    def test_scenario_04627(self):
        config = {'services': 5, 'ticks': 2, 'traffic': 7, 'capacity': 8, 'seed': 4627, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 28)

    def test_scenario_04628(self):
        config = {'services': 6, 'ticks': 3, 'traffic': 8, 'capacity': 9, 'seed': 4628, 'policy': 'random', 'failure': 0.3, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 8)

    def test_scenario_04629(self):
        config = {'services': 7, 'ticks': 4, 'traffic': 9, 'capacity': 10, 'seed': 4629, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 18)

    def test_scenario_04630(self):
        config = {'services': 8, 'ticks': 5, 'traffic': 10, 'capacity': 11, 'seed': 4630, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 30)

    def test_scenario_04631(self):
        config = {'services': 9, 'ticks': 6, 'traffic': 11, 'capacity': 12, 'seed': 4631, 'policy': 'random', 'failure': 0.1, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 44)

    def test_scenario_04632(self):
        config = {'services': 2, 'ticks': 7, 'traffic': 12, 'capacity': 1, 'seed': 4632, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_04633(self):
        config = {'services': 3, 'ticks': 8, 'traffic': 13, 'capacity': 2, 'seed': 4633, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 26)

    def test_scenario_04634(self):
        config = {'services': 4, 'ticks': 2, 'traffic': 14, 'capacity': 3, 'seed': 4634, 'policy': 'random', 'failure': 0.4, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 42)

    def test_scenario_04635(self):
        config = {'services': 5, 'ticks': 3, 'traffic': 15, 'capacity': 4, 'seed': 4635, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 60)

    def test_scenario_04636(self):
        config = {'services': 6, 'ticks': 4, 'traffic': 16, 'capacity': 5, 'seed': 4636, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 16)

    def test_scenario_04637(self):
        config = {'services': 7, 'ticks': 5, 'traffic': 17, 'capacity': 6, 'seed': 4637, 'policy': 'random', 'failure': 0.2, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 34)

    def test_scenario_04638(self):
        config = {'services': 8, 'ticks': 6, 'traffic': 18, 'capacity': 7, 'seed': 4638, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 54)

    def test_scenario_04639(self):
        config = {'services': 9, 'ticks': 7, 'traffic': 19, 'capacity': 8, 'seed': 4639, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 76)

    def test_scenario_04640(self):
        config = {'services': 2, 'ticks': 8, 'traffic': 20, 'capacity': 9, 'seed': 4640, 'policy': 'random', 'failure': 0.0, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 20)

    def test_scenario_04641(self):
        config = {'services': 3, 'ticks': 2, 'traffic': 21, 'capacity': 10, 'seed': 4641, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 42)

    def test_scenario_04642(self):
        config = {'services': 4, 'ticks': 3, 'traffic': 22, 'capacity': 11, 'seed': 4642, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 66)

    def test_scenario_04643(self):
        config = {'services': 5, 'ticks': 4, 'traffic': 23, 'capacity': 12, 'seed': 4643, 'policy': 'random', 'failure': 0.3, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 92)

    def test_scenario_04644(self):
        config = {'services': 6, 'ticks': 5, 'traffic': 24, 'capacity': 1, 'seed': 4644, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_04645(self):
        config = {'services': 7, 'ticks': 6, 'traffic': 25, 'capacity': 2, 'seed': 4645, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 50)

    def test_scenario_04646(self):
        config = {'services': 8, 'ticks': 7, 'traffic': 26, 'capacity': 3, 'seed': 4646, 'policy': 'random', 'failure': 0.1, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 78)

    def test_scenario_04647(self):
        config = {'services': 9, 'ticks': 8, 'traffic': 27, 'capacity': 4, 'seed': 4647, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 108)

    def test_scenario_04648(self):
        config = {'services': 2, 'ticks': 2, 'traffic': 28, 'capacity': 5, 'seed': 4648, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 28)

    def test_scenario_04649(self):
        config = {'services': 3, 'ticks': 3, 'traffic': 29, 'capacity': 6, 'seed': 4649, 'policy': 'random', 'failure': 0.4, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 58)

    def test_scenario_04650(self):
        config = {'services': 4, 'ticks': 4, 'traffic': 30, 'capacity': 7, 'seed': 4650, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 90)

    def test_scenario_04651(self):
        config = {'services': 5, 'ticks': 5, 'traffic': 31, 'capacity': 8, 'seed': 4651, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 124)

    def test_scenario_04652(self):
        config = {'services': 6, 'ticks': 6, 'traffic': 32, 'capacity': 9, 'seed': 4652, 'policy': 'random', 'failure': 0.2, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 32)

    def test_scenario_04653(self):
        config = {'services': 7, 'ticks': 7, 'traffic': 33, 'capacity': 10, 'seed': 4653, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 66)

    def test_scenario_04654(self):
        config = {'services': 8, 'ticks': 8, 'traffic': 34, 'capacity': 11, 'seed': 4654, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 102)

    def test_scenario_04655(self):
        config = {'services': 9, 'ticks': 2, 'traffic': 0, 'capacity': 12, 'seed': 4655, 'policy': 'random', 'failure': 0.0, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_04656(self):
        config = {'services': 2, 'ticks': 3, 'traffic': 1, 'capacity': 1, 'seed': 4656, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 1)

    def test_scenario_04657(self):
        config = {'services': 3, 'ticks': 4, 'traffic': 2, 'capacity': 2, 'seed': 4657, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 4)

    def test_scenario_04658(self):
        config = {'services': 4, 'ticks': 5, 'traffic': 3, 'capacity': 3, 'seed': 4658, 'policy': 'random', 'failure': 0.3, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 9)

    def test_scenario_04659(self):
        config = {'services': 5, 'ticks': 6, 'traffic': 4, 'capacity': 4, 'seed': 4659, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 16)

    def test_scenario_04660(self):
        config = {'services': 6, 'ticks': 7, 'traffic': 5, 'capacity': 5, 'seed': 4660, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 5)

    def test_scenario_04661(self):
        config = {'services': 7, 'ticks': 8, 'traffic': 6, 'capacity': 6, 'seed': 4661, 'policy': 'random', 'failure': 0.1, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_04662(self):
        config = {'services': 8, 'ticks': 2, 'traffic': 7, 'capacity': 7, 'seed': 4662, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 21)

    def test_scenario_04663(self):
        config = {'services': 9, 'ticks': 3, 'traffic': 8, 'capacity': 8, 'seed': 4663, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 32)

    def test_scenario_04664(self):
        config = {'services': 2, 'ticks': 4, 'traffic': 9, 'capacity': 9, 'seed': 4664, 'policy': 'random', 'failure': 0.4, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 9)

    def test_scenario_04665(self):
        config = {'services': 3, 'ticks': 5, 'traffic': 10, 'capacity': 10, 'seed': 4665, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 20)

    def test_scenario_04666(self):
        config = {'services': 4, 'ticks': 6, 'traffic': 11, 'capacity': 11, 'seed': 4666, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 33)

    def test_scenario_04667(self):
        config = {'services': 5, 'ticks': 7, 'traffic': 12, 'capacity': 12, 'seed': 4667, 'policy': 'random', 'failure': 0.2, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_04668(self):
        config = {'services': 6, 'ticks': 8, 'traffic': 13, 'capacity': 1, 'seed': 4668, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 13)

    def test_scenario_04669(self):
        config = {'services': 7, 'ticks': 2, 'traffic': 14, 'capacity': 2, 'seed': 4669, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 28)

    def test_scenario_04670(self):
        config = {'services': 8, 'ticks': 3, 'traffic': 15, 'capacity': 3, 'seed': 4670, 'policy': 'random', 'failure': 0.0, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 45)

    def test_scenario_04671(self):
        config = {'services': 9, 'ticks': 4, 'traffic': 16, 'capacity': 4, 'seed': 4671, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 64)

    def test_scenario_04672(self):
        config = {'services': 2, 'ticks': 5, 'traffic': 17, 'capacity': 5, 'seed': 4672, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 17)

    def test_scenario_04673(self):
        config = {'services': 3, 'ticks': 6, 'traffic': 18, 'capacity': 6, 'seed': 4673, 'policy': 'random', 'failure': 0.3, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 36)

    def test_scenario_04674(self):
        config = {'services': 4, 'ticks': 7, 'traffic': 19, 'capacity': 7, 'seed': 4674, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 57)

    def test_scenario_04675(self):
        config = {'services': 5, 'ticks': 8, 'traffic': 20, 'capacity': 8, 'seed': 4675, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 80)

    def test_scenario_04676(self):
        config = {'services': 6, 'ticks': 2, 'traffic': 21, 'capacity': 9, 'seed': 4676, 'policy': 'random', 'failure': 0.1, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 21)

    def test_scenario_04677(self):
        config = {'services': 7, 'ticks': 3, 'traffic': 22, 'capacity': 10, 'seed': 4677, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 44)

    def test_scenario_04678(self):
        config = {'services': 8, 'ticks': 4, 'traffic': 23, 'capacity': 11, 'seed': 4678, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 69)

    def test_scenario_04679(self):
        config = {'services': 9, 'ticks': 5, 'traffic': 24, 'capacity': 12, 'seed': 4679, 'policy': 'random', 'failure': 0.4, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 96)

    def test_scenario_04680(self):
        config = {'services': 2, 'ticks': 6, 'traffic': 25, 'capacity': 1, 'seed': 4680, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 25)

    def test_scenario_04681(self):
        config = {'services': 3, 'ticks': 7, 'traffic': 26, 'capacity': 2, 'seed': 4681, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 52)

    def test_scenario_04682(self):
        config = {'services': 4, 'ticks': 8, 'traffic': 27, 'capacity': 3, 'seed': 4682, 'policy': 'random', 'failure': 0.2, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 81)

    def test_scenario_04683(self):
        config = {'services': 5, 'ticks': 2, 'traffic': 28, 'capacity': 4, 'seed': 4683, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 112)

    def test_scenario_04684(self):
        config = {'services': 6, 'ticks': 3, 'traffic': 29, 'capacity': 5, 'seed': 4684, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 29)

    def test_scenario_04685(self):
        config = {'services': 7, 'ticks': 4, 'traffic': 30, 'capacity': 6, 'seed': 4685, 'policy': 'random', 'failure': 0.0, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 60)

    def test_scenario_04686(self):
        config = {'services': 8, 'ticks': 5, 'traffic': 31, 'capacity': 7, 'seed': 4686, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 93)

    def test_scenario_04687(self):
        config = {'services': 9, 'ticks': 6, 'traffic': 32, 'capacity': 8, 'seed': 4687, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 128)

    def test_scenario_04688(self):
        config = {'services': 2, 'ticks': 7, 'traffic': 33, 'capacity': 9, 'seed': 4688, 'policy': 'random', 'failure': 0.3, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 33)

    def test_scenario_04689(self):
        config = {'services': 3, 'ticks': 8, 'traffic': 34, 'capacity': 10, 'seed': 4689, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 68)

    def test_scenario_04690(self):
        config = {'services': 4, 'ticks': 2, 'traffic': 0, 'capacity': 11, 'seed': 4690, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_04691(self):
        config = {'services': 5, 'ticks': 3, 'traffic': 1, 'capacity': 12, 'seed': 4691, 'policy': 'random', 'failure': 0.1, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 4)

    def test_scenario_04692(self):
        config = {'services': 6, 'ticks': 4, 'traffic': 2, 'capacity': 1, 'seed': 4692, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 2)

    def test_scenario_04693(self):
        config = {'services': 7, 'ticks': 5, 'traffic': 3, 'capacity': 2, 'seed': 4693, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 6)

    def test_scenario_04694(self):
        config = {'services': 8, 'ticks': 6, 'traffic': 4, 'capacity': 3, 'seed': 4694, 'policy': 'random', 'failure': 0.4, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_04695(self):
        config = {'services': 9, 'ticks': 7, 'traffic': 5, 'capacity': 4, 'seed': 4695, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 20)

    def test_scenario_04696(self):
        config = {'services': 2, 'ticks': 8, 'traffic': 6, 'capacity': 5, 'seed': 4696, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 6)

    def test_scenario_04697(self):
        config = {'services': 3, 'ticks': 2, 'traffic': 7, 'capacity': 6, 'seed': 4697, 'policy': 'random', 'failure': 0.2, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 14)

    def test_scenario_04698(self):
        config = {'services': 4, 'ticks': 3, 'traffic': 8, 'capacity': 7, 'seed': 4698, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_04699(self):
        config = {'services': 5, 'ticks': 4, 'traffic': 9, 'capacity': 8, 'seed': 4699, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 36)

    def test_scenario_04700(self):
        config = {'services': 6, 'ticks': 5, 'traffic': 10, 'capacity': 9, 'seed': 4700, 'policy': 'random', 'failure': 0.0, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 10)

    def test_scenario_04701(self):
        config = {'services': 7, 'ticks': 6, 'traffic': 11, 'capacity': 10, 'seed': 4701, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 22)

    def test_scenario_04702(self):
        config = {'services': 8, 'ticks': 7, 'traffic': 12, 'capacity': 11, 'seed': 4702, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 36)

    def test_scenario_04703(self):
        config = {'services': 9, 'ticks': 8, 'traffic': 13, 'capacity': 12, 'seed': 4703, 'policy': 'random', 'failure': 0.3, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 52)

    def test_scenario_04704(self):
        config = {'services': 2, 'ticks': 2, 'traffic': 14, 'capacity': 1, 'seed': 4704, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 14)

    def test_scenario_04705(self):
        config = {'services': 3, 'ticks': 3, 'traffic': 15, 'capacity': 2, 'seed': 4705, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 30)

    def test_scenario_04706(self):
        config = {'services': 4, 'ticks': 4, 'traffic': 16, 'capacity': 3, 'seed': 4706, 'policy': 'random', 'failure': 0.1, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_04707(self):
        config = {'services': 5, 'ticks': 5, 'traffic': 17, 'capacity': 4, 'seed': 4707, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 68)

    def test_scenario_04708(self):
        config = {'services': 6, 'ticks': 6, 'traffic': 18, 'capacity': 5, 'seed': 4708, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 18)

    def test_scenario_04709(self):
        config = {'services': 7, 'ticks': 7, 'traffic': 19, 'capacity': 6, 'seed': 4709, 'policy': 'random', 'failure': 0.4, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 38)

    def test_scenario_04710(self):
        config = {'services': 8, 'ticks': 8, 'traffic': 20, 'capacity': 7, 'seed': 4710, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 60)

    def test_scenario_04711(self):
        config = {'services': 9, 'ticks': 2, 'traffic': 21, 'capacity': 8, 'seed': 4711, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 84)

    def test_scenario_04712(self):
        config = {'services': 2, 'ticks': 3, 'traffic': 22, 'capacity': 9, 'seed': 4712, 'policy': 'random', 'failure': 0.2, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 22)

    def test_scenario_04713(self):
        config = {'services': 3, 'ticks': 4, 'traffic': 23, 'capacity': 10, 'seed': 4713, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 46)

    def test_scenario_04714(self):
        config = {'services': 4, 'ticks': 5, 'traffic': 24, 'capacity': 11, 'seed': 4714, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 72)

    def test_scenario_04715(self):
        config = {'services': 5, 'ticks': 6, 'traffic': 25, 'capacity': 12, 'seed': 4715, 'policy': 'random', 'failure': 0.0, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 100)

    def test_scenario_04716(self):
        config = {'services': 6, 'ticks': 7, 'traffic': 26, 'capacity': 1, 'seed': 4716, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 26)

    def test_scenario_04717(self):
        config = {'services': 7, 'ticks': 8, 'traffic': 27, 'capacity': 2, 'seed': 4717, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 54)

    def test_scenario_04718(self):
        config = {'services': 8, 'ticks': 2, 'traffic': 28, 'capacity': 3, 'seed': 4718, 'policy': 'random', 'failure': 0.3, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 84)

    def test_scenario_04719(self):
        config = {'services': 9, 'ticks': 3, 'traffic': 29, 'capacity': 4, 'seed': 4719, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 116)

    def test_scenario_04720(self):
        config = {'services': 2, 'ticks': 4, 'traffic': 30, 'capacity': 5, 'seed': 4720, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 30)

    def test_scenario_04721(self):
        config = {'services': 3, 'ticks': 5, 'traffic': 31, 'capacity': 6, 'seed': 4721, 'policy': 'random', 'failure': 0.1, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 62)

    def test_scenario_04722(self):
        config = {'services': 4, 'ticks': 6, 'traffic': 32, 'capacity': 7, 'seed': 4722, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 96)

    def test_scenario_04723(self):
        config = {'services': 5, 'ticks': 7, 'traffic': 33, 'capacity': 8, 'seed': 4723, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 132)

    def test_scenario_04724(self):
        config = {'services': 6, 'ticks': 8, 'traffic': 34, 'capacity': 9, 'seed': 4724, 'policy': 'random', 'failure': 0.4, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 34)

    def test_scenario_04725(self):
        config = {'services': 7, 'ticks': 2, 'traffic': 0, 'capacity': 10, 'seed': 4725, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_04726(self):
        config = {'services': 8, 'ticks': 3, 'traffic': 1, 'capacity': 11, 'seed': 4726, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 3)

    def test_scenario_04727(self):
        config = {'services': 9, 'ticks': 4, 'traffic': 2, 'capacity': 12, 'seed': 4727, 'policy': 'random', 'failure': 0.2, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 8)

    def test_scenario_04728(self):
        config = {'services': 2, 'ticks': 5, 'traffic': 3, 'capacity': 1, 'seed': 4728, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 3)

    def test_scenario_04729(self):
        config = {'services': 3, 'ticks': 6, 'traffic': 4, 'capacity': 2, 'seed': 4729, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 8)

    def test_scenario_04730(self):
        config = {'services': 4, 'ticks': 7, 'traffic': 5, 'capacity': 3, 'seed': 4730, 'policy': 'random', 'failure': 0.0, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 15)

    def test_scenario_04731(self):
        config = {'services': 5, 'ticks': 8, 'traffic': 6, 'capacity': 4, 'seed': 4731, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_04732(self):
        config = {'services': 6, 'ticks': 2, 'traffic': 7, 'capacity': 5, 'seed': 4732, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 7)

    def test_scenario_04733(self):
        config = {'services': 7, 'ticks': 3, 'traffic': 8, 'capacity': 6, 'seed': 4733, 'policy': 'random', 'failure': 0.3, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 16)

    def test_scenario_04734(self):
        config = {'services': 8, 'ticks': 4, 'traffic': 9, 'capacity': 7, 'seed': 4734, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 27)

    def test_scenario_04735(self):
        config = {'services': 9, 'ticks': 5, 'traffic': 10, 'capacity': 8, 'seed': 4735, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 40)

    def test_scenario_04736(self):
        config = {'services': 2, 'ticks': 6, 'traffic': 11, 'capacity': 9, 'seed': 4736, 'policy': 'random', 'failure': 0.1, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 11)

    def test_scenario_04737(self):
        config = {'services': 3, 'ticks': 7, 'traffic': 12, 'capacity': 10, 'seed': 4737, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_04738(self):
        config = {'services': 4, 'ticks': 8, 'traffic': 13, 'capacity': 11, 'seed': 4738, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 39)

    def test_scenario_04739(self):
        config = {'services': 5, 'ticks': 2, 'traffic': 14, 'capacity': 12, 'seed': 4739, 'policy': 'random', 'failure': 0.4, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 56)

    def test_scenario_04740(self):
        config = {'services': 6, 'ticks': 3, 'traffic': 15, 'capacity': 1, 'seed': 4740, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 15)

    def test_scenario_04741(self):
        config = {'services': 7, 'ticks': 4, 'traffic': 16, 'capacity': 2, 'seed': 4741, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 32)

    def test_scenario_04742(self):
        config = {'services': 8, 'ticks': 5, 'traffic': 17, 'capacity': 3, 'seed': 4742, 'policy': 'random', 'failure': 0.2, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 51)

    def test_scenario_04743(self):
        config = {'services': 9, 'ticks': 6, 'traffic': 18, 'capacity': 4, 'seed': 4743, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 72)

    def test_scenario_04744(self):
        config = {'services': 2, 'ticks': 7, 'traffic': 19, 'capacity': 5, 'seed': 4744, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 19)

    def test_scenario_04745(self):
        config = {'services': 3, 'ticks': 8, 'traffic': 20, 'capacity': 6, 'seed': 4745, 'policy': 'random', 'failure': 0.0, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 40)

    def test_scenario_04746(self):
        config = {'services': 4, 'ticks': 2, 'traffic': 21, 'capacity': 7, 'seed': 4746, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 63)

    def test_scenario_04747(self):
        config = {'services': 5, 'ticks': 3, 'traffic': 22, 'capacity': 8, 'seed': 4747, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 88)

    def test_scenario_04748(self):
        config = {'services': 6, 'ticks': 4, 'traffic': 23, 'capacity': 9, 'seed': 4748, 'policy': 'random', 'failure': 0.3, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 23)

    def test_scenario_04749(self):
        config = {'services': 7, 'ticks': 5, 'traffic': 24, 'capacity': 10, 'seed': 4749, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_04750(self):
        config = {'services': 8, 'ticks': 6, 'traffic': 25, 'capacity': 11, 'seed': 4750, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 75)

    def test_scenario_04751(self):
        config = {'services': 9, 'ticks': 7, 'traffic': 26, 'capacity': 12, 'seed': 4751, 'policy': 'random', 'failure': 0.1, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 104)

    def test_scenario_04752(self):
        config = {'services': 2, 'ticks': 8, 'traffic': 27, 'capacity': 1, 'seed': 4752, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 27)

    def test_scenario_04753(self):
        config = {'services': 3, 'ticks': 2, 'traffic': 28, 'capacity': 2, 'seed': 4753, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 56)

    def test_scenario_04754(self):
        config = {'services': 4, 'ticks': 3, 'traffic': 29, 'capacity': 3, 'seed': 4754, 'policy': 'random', 'failure': 0.4, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 87)

    def test_scenario_04755(self):
        config = {'services': 5, 'ticks': 4, 'traffic': 30, 'capacity': 4, 'seed': 4755, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 120)

    def test_scenario_04756(self):
        config = {'services': 6, 'ticks': 5, 'traffic': 31, 'capacity': 5, 'seed': 4756, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 31)

    def test_scenario_04757(self):
        config = {'services': 7, 'ticks': 6, 'traffic': 32, 'capacity': 6, 'seed': 4757, 'policy': 'random', 'failure': 0.2, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 64)

    def test_scenario_04758(self):
        config = {'services': 8, 'ticks': 7, 'traffic': 33, 'capacity': 7, 'seed': 4758, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 99)

    def test_scenario_04759(self):
        config = {'services': 9, 'ticks': 8, 'traffic': 34, 'capacity': 8, 'seed': 4759, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 136)

    def test_scenario_04760(self):
        config = {'services': 2, 'ticks': 2, 'traffic': 0, 'capacity': 9, 'seed': 4760, 'policy': 'random', 'failure': 0.0, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_04761(self):
        config = {'services': 3, 'ticks': 3, 'traffic': 1, 'capacity': 10, 'seed': 4761, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 2)

    def test_scenario_04762(self):
        config = {'services': 4, 'ticks': 4, 'traffic': 2, 'capacity': 11, 'seed': 4762, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 6)

    def test_scenario_04763(self):
        config = {'services': 5, 'ticks': 5, 'traffic': 3, 'capacity': 12, 'seed': 4763, 'policy': 'random', 'failure': 0.3, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_04764(self):
        config = {'services': 6, 'ticks': 6, 'traffic': 4, 'capacity': 1, 'seed': 4764, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 4)

    def test_scenario_04765(self):
        config = {'services': 7, 'ticks': 7, 'traffic': 5, 'capacity': 2, 'seed': 4765, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 10)

    def test_scenario_04766(self):
        config = {'services': 8, 'ticks': 8, 'traffic': 6, 'capacity': 3, 'seed': 4766, 'policy': 'random', 'failure': 0.1, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 18)

    def test_scenario_04767(self):
        config = {'services': 9, 'ticks': 2, 'traffic': 7, 'capacity': 4, 'seed': 4767, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 28)

    def test_scenario_04768(self):
        config = {'services': 2, 'ticks': 3, 'traffic': 8, 'capacity': 5, 'seed': 4768, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 8)

    def test_scenario_04769(self):
        config = {'services': 3, 'ticks': 4, 'traffic': 9, 'capacity': 6, 'seed': 4769, 'policy': 'random', 'failure': 0.4, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 18)

    def test_scenario_04770(self):
        config = {'services': 4, 'ticks': 5, 'traffic': 10, 'capacity': 7, 'seed': 4770, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 30)

    def test_scenario_04771(self):
        config = {'services': 5, 'ticks': 6, 'traffic': 11, 'capacity': 8, 'seed': 4771, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 44)

    def test_scenario_04772(self):
        config = {'services': 6, 'ticks': 7, 'traffic': 12, 'capacity': 9, 'seed': 4772, 'policy': 'random', 'failure': 0.2, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_04773(self):
        config = {'services': 7, 'ticks': 8, 'traffic': 13, 'capacity': 10, 'seed': 4773, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 26)

    def test_scenario_04774(self):
        config = {'services': 8, 'ticks': 2, 'traffic': 14, 'capacity': 11, 'seed': 4774, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 42)

    def test_scenario_04775(self):
        config = {'services': 9, 'ticks': 3, 'traffic': 15, 'capacity': 12, 'seed': 4775, 'policy': 'random', 'failure': 0.0, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 60)

    def test_scenario_04776(self):
        config = {'services': 2, 'ticks': 4, 'traffic': 16, 'capacity': 1, 'seed': 4776, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 16)

    def test_scenario_04777(self):
        config = {'services': 3, 'ticks': 5, 'traffic': 17, 'capacity': 2, 'seed': 4777, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 34)

    def test_scenario_04778(self):
        config = {'services': 4, 'ticks': 6, 'traffic': 18, 'capacity': 3, 'seed': 4778, 'policy': 'random', 'failure': 0.3, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 54)

    def test_scenario_04779(self):
        config = {'services': 5, 'ticks': 7, 'traffic': 19, 'capacity': 4, 'seed': 4779, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 76)

    def test_scenario_04780(self):
        config = {'services': 6, 'ticks': 8, 'traffic': 20, 'capacity': 5, 'seed': 4780, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 20)

    def test_scenario_04781(self):
        config = {'services': 7, 'ticks': 2, 'traffic': 21, 'capacity': 6, 'seed': 4781, 'policy': 'random', 'failure': 0.1, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 42)

    def test_scenario_04782(self):
        config = {'services': 8, 'ticks': 3, 'traffic': 22, 'capacity': 7, 'seed': 4782, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 66)

    def test_scenario_04783(self):
        config = {'services': 9, 'ticks': 4, 'traffic': 23, 'capacity': 8, 'seed': 4783, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 92)

    def test_scenario_04784(self):
        config = {'services': 2, 'ticks': 5, 'traffic': 24, 'capacity': 9, 'seed': 4784, 'policy': 'random', 'failure': 0.4, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_04785(self):
        config = {'services': 3, 'ticks': 6, 'traffic': 25, 'capacity': 10, 'seed': 4785, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 50)

    def test_scenario_04786(self):
        config = {'services': 4, 'ticks': 7, 'traffic': 26, 'capacity': 11, 'seed': 4786, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 78)

    def test_scenario_04787(self):
        config = {'services': 5, 'ticks': 8, 'traffic': 27, 'capacity': 12, 'seed': 4787, 'policy': 'random', 'failure': 0.2, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 108)

    def test_scenario_04788(self):
        config = {'services': 6, 'ticks': 2, 'traffic': 28, 'capacity': 1, 'seed': 4788, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 28)

    def test_scenario_04789(self):
        config = {'services': 7, 'ticks': 3, 'traffic': 29, 'capacity': 2, 'seed': 4789, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 58)

    def test_scenario_04790(self):
        config = {'services': 8, 'ticks': 4, 'traffic': 30, 'capacity': 3, 'seed': 4790, 'policy': 'random', 'failure': 0.0, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 90)

    def test_scenario_04791(self):
        config = {'services': 9, 'ticks': 5, 'traffic': 31, 'capacity': 4, 'seed': 4791, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 124)

    def test_scenario_04792(self):
        config = {'services': 2, 'ticks': 6, 'traffic': 32, 'capacity': 5, 'seed': 4792, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 32)

    def test_scenario_04793(self):
        config = {'services': 3, 'ticks': 7, 'traffic': 33, 'capacity': 6, 'seed': 4793, 'policy': 'random', 'failure': 0.3, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 66)

    def test_scenario_04794(self):
        config = {'services': 4, 'ticks': 8, 'traffic': 34, 'capacity': 7, 'seed': 4794, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 102)

    def test_scenario_04795(self):
        config = {'services': 5, 'ticks': 2, 'traffic': 0, 'capacity': 8, 'seed': 4795, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_04796(self):
        config = {'services': 6, 'ticks': 3, 'traffic': 1, 'capacity': 9, 'seed': 4796, 'policy': 'random', 'failure': 0.1, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 1)

    def test_scenario_04797(self):
        config = {'services': 7, 'ticks': 4, 'traffic': 2, 'capacity': 10, 'seed': 4797, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 4)

    def test_scenario_04798(self):
        config = {'services': 8, 'ticks': 5, 'traffic': 3, 'capacity': 11, 'seed': 4798, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 9)

    def test_scenario_04799(self):
        config = {'services': 9, 'ticks': 6, 'traffic': 4, 'capacity': 12, 'seed': 4799, 'policy': 'random', 'failure': 0.4, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 16)
