import unittest
from engine import simulate

class Benchmark(unittest.TestCase):

    def test_scenario_00000(self):
        config = {'services': 2, 'ticks': 2, 'traffic': 0, 'capacity': 1, 'seed': 0, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_00001(self):
        config = {'services': 3, 'ticks': 3, 'traffic': 1, 'capacity': 2, 'seed': 1, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 2)

    def test_scenario_00002(self):
        config = {'services': 4, 'ticks': 4, 'traffic': 2, 'capacity': 3, 'seed': 2, 'policy': 'random', 'failure': 0.2, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 6)

    def test_scenario_00003(self):
        config = {'services': 5, 'ticks': 5, 'traffic': 3, 'capacity': 4, 'seed': 3, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_00004(self):
        config = {'services': 6, 'ticks': 6, 'traffic': 4, 'capacity': 5, 'seed': 4, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 4)

    def test_scenario_00005(self):
        config = {'services': 7, 'ticks': 7, 'traffic': 5, 'capacity': 6, 'seed': 5, 'policy': 'random', 'failure': 0.0, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 10)

    def test_scenario_00006(self):
        config = {'services': 8, 'ticks': 8, 'traffic': 6, 'capacity': 7, 'seed': 6, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 18)

    def test_scenario_00007(self):
        config = {'services': 9, 'ticks': 2, 'traffic': 7, 'capacity': 8, 'seed': 7, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 28)

    def test_scenario_00008(self):
        config = {'services': 2, 'ticks': 3, 'traffic': 8, 'capacity': 9, 'seed': 8, 'policy': 'random', 'failure': 0.3, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 8)

    def test_scenario_00009(self):
        config = {'services': 3, 'ticks': 4, 'traffic': 9, 'capacity': 10, 'seed': 9, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 18)

    def test_scenario_00010(self):
        config = {'services': 4, 'ticks': 5, 'traffic': 10, 'capacity': 11, 'seed': 10, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 30)

    def test_scenario_00011(self):
        config = {'services': 5, 'ticks': 6, 'traffic': 11, 'capacity': 12, 'seed': 11, 'policy': 'random', 'failure': 0.1, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 44)

    def test_scenario_00012(self):
        config = {'services': 6, 'ticks': 7, 'traffic': 12, 'capacity': 1, 'seed': 12, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_00013(self):
        config = {'services': 7, 'ticks': 8, 'traffic': 13, 'capacity': 2, 'seed': 13, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 26)

    def test_scenario_00014(self):
        config = {'services': 8, 'ticks': 2, 'traffic': 14, 'capacity': 3, 'seed': 14, 'policy': 'random', 'failure': 0.4, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 42)

    def test_scenario_00015(self):
        config = {'services': 9, 'ticks': 3, 'traffic': 15, 'capacity': 4, 'seed': 15, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 60)

    def test_scenario_00016(self):
        config = {'services': 2, 'ticks': 4, 'traffic': 16, 'capacity': 5, 'seed': 16, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 16)

    def test_scenario_00017(self):
        config = {'services': 3, 'ticks': 5, 'traffic': 17, 'capacity': 6, 'seed': 17, 'policy': 'random', 'failure': 0.2, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 34)

    def test_scenario_00018(self):
        config = {'services': 4, 'ticks': 6, 'traffic': 18, 'capacity': 7, 'seed': 18, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 54)

    def test_scenario_00019(self):
        config = {'services': 5, 'ticks': 7, 'traffic': 19, 'capacity': 8, 'seed': 19, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 76)

    def test_scenario_00020(self):
        config = {'services': 6, 'ticks': 8, 'traffic': 20, 'capacity': 9, 'seed': 20, 'policy': 'random', 'failure': 0.0, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 20)

    def test_scenario_00021(self):
        config = {'services': 7, 'ticks': 2, 'traffic': 21, 'capacity': 10, 'seed': 21, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 42)

    def test_scenario_00022(self):
        config = {'services': 8, 'ticks': 3, 'traffic': 22, 'capacity': 11, 'seed': 22, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 66)

    def test_scenario_00023(self):
        config = {'services': 9, 'ticks': 4, 'traffic': 23, 'capacity': 12, 'seed': 23, 'policy': 'random', 'failure': 0.3, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 92)

    def test_scenario_00024(self):
        config = {'services': 2, 'ticks': 5, 'traffic': 24, 'capacity': 1, 'seed': 24, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_00025(self):
        config = {'services': 3, 'ticks': 6, 'traffic': 25, 'capacity': 2, 'seed': 25, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 50)

    def test_scenario_00026(self):
        config = {'services': 4, 'ticks': 7, 'traffic': 26, 'capacity': 3, 'seed': 26, 'policy': 'random', 'failure': 0.1, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 78)

    def test_scenario_00027(self):
        config = {'services': 5, 'ticks': 8, 'traffic': 27, 'capacity': 4, 'seed': 27, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 108)

    def test_scenario_00028(self):
        config = {'services': 6, 'ticks': 2, 'traffic': 28, 'capacity': 5, 'seed': 28, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 28)

    def test_scenario_00029(self):
        config = {'services': 7, 'ticks': 3, 'traffic': 29, 'capacity': 6, 'seed': 29, 'policy': 'random', 'failure': 0.4, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 58)

    def test_scenario_00030(self):
        config = {'services': 8, 'ticks': 4, 'traffic': 30, 'capacity': 7, 'seed': 30, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 90)

    def test_scenario_00031(self):
        config = {'services': 9, 'ticks': 5, 'traffic': 31, 'capacity': 8, 'seed': 31, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 124)

    def test_scenario_00032(self):
        config = {'services': 2, 'ticks': 6, 'traffic': 32, 'capacity': 9, 'seed': 32, 'policy': 'random', 'failure': 0.2, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 32)

    def test_scenario_00033(self):
        config = {'services': 3, 'ticks': 7, 'traffic': 33, 'capacity': 10, 'seed': 33, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 66)

    def test_scenario_00034(self):
        config = {'services': 4, 'ticks': 8, 'traffic': 34, 'capacity': 11, 'seed': 34, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 102)

    def test_scenario_00035(self):
        config = {'services': 5, 'ticks': 2, 'traffic': 0, 'capacity': 12, 'seed': 35, 'policy': 'random', 'failure': 0.0, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_00036(self):
        config = {'services': 6, 'ticks': 3, 'traffic': 1, 'capacity': 1, 'seed': 36, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 1)

    def test_scenario_00037(self):
        config = {'services': 7, 'ticks': 4, 'traffic': 2, 'capacity': 2, 'seed': 37, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 4)

    def test_scenario_00038(self):
        config = {'services': 8, 'ticks': 5, 'traffic': 3, 'capacity': 3, 'seed': 38, 'policy': 'random', 'failure': 0.3, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 9)

    def test_scenario_00039(self):
        config = {'services': 9, 'ticks': 6, 'traffic': 4, 'capacity': 4, 'seed': 39, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 16)

    def test_scenario_00040(self):
        config = {'services': 2, 'ticks': 7, 'traffic': 5, 'capacity': 5, 'seed': 40, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 5)

    def test_scenario_00041(self):
        config = {'services': 3, 'ticks': 8, 'traffic': 6, 'capacity': 6, 'seed': 41, 'policy': 'random', 'failure': 0.1, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_00042(self):
        config = {'services': 4, 'ticks': 2, 'traffic': 7, 'capacity': 7, 'seed': 42, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 21)

    def test_scenario_00043(self):
        config = {'services': 5, 'ticks': 3, 'traffic': 8, 'capacity': 8, 'seed': 43, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 32)

    def test_scenario_00044(self):
        config = {'services': 6, 'ticks': 4, 'traffic': 9, 'capacity': 9, 'seed': 44, 'policy': 'random', 'failure': 0.4, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 9)

    def test_scenario_00045(self):
        config = {'services': 7, 'ticks': 5, 'traffic': 10, 'capacity': 10, 'seed': 45, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 20)

    def test_scenario_00046(self):
        config = {'services': 8, 'ticks': 6, 'traffic': 11, 'capacity': 11, 'seed': 46, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 33)

    def test_scenario_00047(self):
        config = {'services': 9, 'ticks': 7, 'traffic': 12, 'capacity': 12, 'seed': 47, 'policy': 'random', 'failure': 0.2, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_00048(self):
        config = {'services': 2, 'ticks': 8, 'traffic': 13, 'capacity': 1, 'seed': 48, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 13)

    def test_scenario_00049(self):
        config = {'services': 3, 'ticks': 2, 'traffic': 14, 'capacity': 2, 'seed': 49, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 28)

    def test_scenario_00050(self):
        config = {'services': 4, 'ticks': 3, 'traffic': 15, 'capacity': 3, 'seed': 50, 'policy': 'random', 'failure': 0.0, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 45)

    def test_scenario_00051(self):
        config = {'services': 5, 'ticks': 4, 'traffic': 16, 'capacity': 4, 'seed': 51, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 64)

    def test_scenario_00052(self):
        config = {'services': 6, 'ticks': 5, 'traffic': 17, 'capacity': 5, 'seed': 52, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 17)

    def test_scenario_00053(self):
        config = {'services': 7, 'ticks': 6, 'traffic': 18, 'capacity': 6, 'seed': 53, 'policy': 'random', 'failure': 0.3, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 36)

    def test_scenario_00054(self):
        config = {'services': 8, 'ticks': 7, 'traffic': 19, 'capacity': 7, 'seed': 54, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 57)

    def test_scenario_00055(self):
        config = {'services': 9, 'ticks': 8, 'traffic': 20, 'capacity': 8, 'seed': 55, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 80)

    def test_scenario_00056(self):
        config = {'services': 2, 'ticks': 2, 'traffic': 21, 'capacity': 9, 'seed': 56, 'policy': 'random', 'failure': 0.1, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 21)

    def test_scenario_00057(self):
        config = {'services': 3, 'ticks': 3, 'traffic': 22, 'capacity': 10, 'seed': 57, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 44)

    def test_scenario_00058(self):
        config = {'services': 4, 'ticks': 4, 'traffic': 23, 'capacity': 11, 'seed': 58, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 69)

    def test_scenario_00059(self):
        config = {'services': 5, 'ticks': 5, 'traffic': 24, 'capacity': 12, 'seed': 59, 'policy': 'random', 'failure': 0.4, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 96)

    def test_scenario_00060(self):
        config = {'services': 6, 'ticks': 6, 'traffic': 25, 'capacity': 1, 'seed': 60, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 25)

    def test_scenario_00061(self):
        config = {'services': 7, 'ticks': 7, 'traffic': 26, 'capacity': 2, 'seed': 61, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 52)

    def test_scenario_00062(self):
        config = {'services': 8, 'ticks': 8, 'traffic': 27, 'capacity': 3, 'seed': 62, 'policy': 'random', 'failure': 0.2, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 81)

    def test_scenario_00063(self):
        config = {'services': 9, 'ticks': 2, 'traffic': 28, 'capacity': 4, 'seed': 63, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 112)

    def test_scenario_00064(self):
        config = {'services': 2, 'ticks': 3, 'traffic': 29, 'capacity': 5, 'seed': 64, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 29)

    def test_scenario_00065(self):
        config = {'services': 3, 'ticks': 4, 'traffic': 30, 'capacity': 6, 'seed': 65, 'policy': 'random', 'failure': 0.0, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 60)

    def test_scenario_00066(self):
        config = {'services': 4, 'ticks': 5, 'traffic': 31, 'capacity': 7, 'seed': 66, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 93)

    def test_scenario_00067(self):
        config = {'services': 5, 'ticks': 6, 'traffic': 32, 'capacity': 8, 'seed': 67, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 128)

    def test_scenario_00068(self):
        config = {'services': 6, 'ticks': 7, 'traffic': 33, 'capacity': 9, 'seed': 68, 'policy': 'random', 'failure': 0.3, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 33)

    def test_scenario_00069(self):
        config = {'services': 7, 'ticks': 8, 'traffic': 34, 'capacity': 10, 'seed': 69, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 68)

    def test_scenario_00070(self):
        config = {'services': 8, 'ticks': 2, 'traffic': 0, 'capacity': 11, 'seed': 70, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_00071(self):
        config = {'services': 9, 'ticks': 3, 'traffic': 1, 'capacity': 12, 'seed': 71, 'policy': 'random', 'failure': 0.1, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 4)

    def test_scenario_00072(self):
        config = {'services': 2, 'ticks': 4, 'traffic': 2, 'capacity': 1, 'seed': 72, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 2)

    def test_scenario_00073(self):
        config = {'services': 3, 'ticks': 5, 'traffic': 3, 'capacity': 2, 'seed': 73, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 6)

    def test_scenario_00074(self):
        config = {'services': 4, 'ticks': 6, 'traffic': 4, 'capacity': 3, 'seed': 74, 'policy': 'random', 'failure': 0.4, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_00075(self):
        config = {'services': 5, 'ticks': 7, 'traffic': 5, 'capacity': 4, 'seed': 75, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 20)

    def test_scenario_00076(self):
        config = {'services': 6, 'ticks': 8, 'traffic': 6, 'capacity': 5, 'seed': 76, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 6)

    def test_scenario_00077(self):
        config = {'services': 7, 'ticks': 2, 'traffic': 7, 'capacity': 6, 'seed': 77, 'policy': 'random', 'failure': 0.2, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 14)

    def test_scenario_00078(self):
        config = {'services': 8, 'ticks': 3, 'traffic': 8, 'capacity': 7, 'seed': 78, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_00079(self):
        config = {'services': 9, 'ticks': 4, 'traffic': 9, 'capacity': 8, 'seed': 79, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 36)

    def test_scenario_00080(self):
        config = {'services': 2, 'ticks': 5, 'traffic': 10, 'capacity': 9, 'seed': 80, 'policy': 'random', 'failure': 0.0, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 10)

    def test_scenario_00081(self):
        config = {'services': 3, 'ticks': 6, 'traffic': 11, 'capacity': 10, 'seed': 81, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 22)

    def test_scenario_00082(self):
        config = {'services': 4, 'ticks': 7, 'traffic': 12, 'capacity': 11, 'seed': 82, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 36)

    def test_scenario_00083(self):
        config = {'services': 5, 'ticks': 8, 'traffic': 13, 'capacity': 12, 'seed': 83, 'policy': 'random', 'failure': 0.3, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 52)

    def test_scenario_00084(self):
        config = {'services': 6, 'ticks': 2, 'traffic': 14, 'capacity': 1, 'seed': 84, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 14)

    def test_scenario_00085(self):
        config = {'services': 7, 'ticks': 3, 'traffic': 15, 'capacity': 2, 'seed': 85, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 30)

    def test_scenario_00086(self):
        config = {'services': 8, 'ticks': 4, 'traffic': 16, 'capacity': 3, 'seed': 86, 'policy': 'random', 'failure': 0.1, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_00087(self):
        config = {'services': 9, 'ticks': 5, 'traffic': 17, 'capacity': 4, 'seed': 87, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 68)

    def test_scenario_00088(self):
        config = {'services': 2, 'ticks': 6, 'traffic': 18, 'capacity': 5, 'seed': 88, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 18)

    def test_scenario_00089(self):
        config = {'services': 3, 'ticks': 7, 'traffic': 19, 'capacity': 6, 'seed': 89, 'policy': 'random', 'failure': 0.4, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 38)

    def test_scenario_00090(self):
        config = {'services': 4, 'ticks': 8, 'traffic': 20, 'capacity': 7, 'seed': 90, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 60)

    def test_scenario_00091(self):
        config = {'services': 5, 'ticks': 2, 'traffic': 21, 'capacity': 8, 'seed': 91, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 84)

    def test_scenario_00092(self):
        config = {'services': 6, 'ticks': 3, 'traffic': 22, 'capacity': 9, 'seed': 92, 'policy': 'random', 'failure': 0.2, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 22)

    def test_scenario_00093(self):
        config = {'services': 7, 'ticks': 4, 'traffic': 23, 'capacity': 10, 'seed': 93, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 46)

    def test_scenario_00094(self):
        config = {'services': 8, 'ticks': 5, 'traffic': 24, 'capacity': 11, 'seed': 94, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 72)

    def test_scenario_00095(self):
        config = {'services': 9, 'ticks': 6, 'traffic': 25, 'capacity': 12, 'seed': 95, 'policy': 'random', 'failure': 0.0, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 100)

    def test_scenario_00096(self):
        config = {'services': 2, 'ticks': 7, 'traffic': 26, 'capacity': 1, 'seed': 96, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 26)

    def test_scenario_00097(self):
        config = {'services': 3, 'ticks': 8, 'traffic': 27, 'capacity': 2, 'seed': 97, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 54)

    def test_scenario_00098(self):
        config = {'services': 4, 'ticks': 2, 'traffic': 28, 'capacity': 3, 'seed': 98, 'policy': 'random', 'failure': 0.3, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 84)

    def test_scenario_00099(self):
        config = {'services': 5, 'ticks': 3, 'traffic': 29, 'capacity': 4, 'seed': 99, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 116)

    def test_scenario_00100(self):
        config = {'services': 6, 'ticks': 4, 'traffic': 30, 'capacity': 5, 'seed': 100, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 30)

    def test_scenario_00101(self):
        config = {'services': 7, 'ticks': 5, 'traffic': 31, 'capacity': 6, 'seed': 101, 'policy': 'random', 'failure': 0.1, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 62)

    def test_scenario_00102(self):
        config = {'services': 8, 'ticks': 6, 'traffic': 32, 'capacity': 7, 'seed': 102, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 96)

    def test_scenario_00103(self):
        config = {'services': 9, 'ticks': 7, 'traffic': 33, 'capacity': 8, 'seed': 103, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 132)

    def test_scenario_00104(self):
        config = {'services': 2, 'ticks': 8, 'traffic': 34, 'capacity': 9, 'seed': 104, 'policy': 'random', 'failure': 0.4, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 34)

    def test_scenario_00105(self):
        config = {'services': 3, 'ticks': 2, 'traffic': 0, 'capacity': 10, 'seed': 105, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_00106(self):
        config = {'services': 4, 'ticks': 3, 'traffic': 1, 'capacity': 11, 'seed': 106, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 3)

    def test_scenario_00107(self):
        config = {'services': 5, 'ticks': 4, 'traffic': 2, 'capacity': 12, 'seed': 107, 'policy': 'random', 'failure': 0.2, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 8)

    def test_scenario_00108(self):
        config = {'services': 6, 'ticks': 5, 'traffic': 3, 'capacity': 1, 'seed': 108, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 3)

    def test_scenario_00109(self):
        config = {'services': 7, 'ticks': 6, 'traffic': 4, 'capacity': 2, 'seed': 109, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 8)

    def test_scenario_00110(self):
        config = {'services': 8, 'ticks': 7, 'traffic': 5, 'capacity': 3, 'seed': 110, 'policy': 'random', 'failure': 0.0, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 15)

    def test_scenario_00111(self):
        config = {'services': 9, 'ticks': 8, 'traffic': 6, 'capacity': 4, 'seed': 111, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_00112(self):
        config = {'services': 2, 'ticks': 2, 'traffic': 7, 'capacity': 5, 'seed': 112, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 7)

    def test_scenario_00113(self):
        config = {'services': 3, 'ticks': 3, 'traffic': 8, 'capacity': 6, 'seed': 113, 'policy': 'random', 'failure': 0.3, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 16)

    def test_scenario_00114(self):
        config = {'services': 4, 'ticks': 4, 'traffic': 9, 'capacity': 7, 'seed': 114, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 27)

    def test_scenario_00115(self):
        config = {'services': 5, 'ticks': 5, 'traffic': 10, 'capacity': 8, 'seed': 115, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 40)

    def test_scenario_00116(self):
        config = {'services': 6, 'ticks': 6, 'traffic': 11, 'capacity': 9, 'seed': 116, 'policy': 'random', 'failure': 0.1, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 11)

    def test_scenario_00117(self):
        config = {'services': 7, 'ticks': 7, 'traffic': 12, 'capacity': 10, 'seed': 117, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_00118(self):
        config = {'services': 8, 'ticks': 8, 'traffic': 13, 'capacity': 11, 'seed': 118, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 39)

    def test_scenario_00119(self):
        config = {'services': 9, 'ticks': 2, 'traffic': 14, 'capacity': 12, 'seed': 119, 'policy': 'random', 'failure': 0.4, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 56)

    def test_scenario_00120(self):
        config = {'services': 2, 'ticks': 3, 'traffic': 15, 'capacity': 1, 'seed': 120, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 15)

    def test_scenario_00121(self):
        config = {'services': 3, 'ticks': 4, 'traffic': 16, 'capacity': 2, 'seed': 121, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 32)

    def test_scenario_00122(self):
        config = {'services': 4, 'ticks': 5, 'traffic': 17, 'capacity': 3, 'seed': 122, 'policy': 'random', 'failure': 0.2, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 51)

    def test_scenario_00123(self):
        config = {'services': 5, 'ticks': 6, 'traffic': 18, 'capacity': 4, 'seed': 123, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 72)

    def test_scenario_00124(self):
        config = {'services': 6, 'ticks': 7, 'traffic': 19, 'capacity': 5, 'seed': 124, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 19)

    def test_scenario_00125(self):
        config = {'services': 7, 'ticks': 8, 'traffic': 20, 'capacity': 6, 'seed': 125, 'policy': 'random', 'failure': 0.0, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 40)

    def test_scenario_00126(self):
        config = {'services': 8, 'ticks': 2, 'traffic': 21, 'capacity': 7, 'seed': 126, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 63)

    def test_scenario_00127(self):
        config = {'services': 9, 'ticks': 3, 'traffic': 22, 'capacity': 8, 'seed': 127, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 88)

    def test_scenario_00128(self):
        config = {'services': 2, 'ticks': 4, 'traffic': 23, 'capacity': 9, 'seed': 128, 'policy': 'random', 'failure': 0.3, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 23)

    def test_scenario_00129(self):
        config = {'services': 3, 'ticks': 5, 'traffic': 24, 'capacity': 10, 'seed': 129, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_00130(self):
        config = {'services': 4, 'ticks': 6, 'traffic': 25, 'capacity': 11, 'seed': 130, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 75)

    def test_scenario_00131(self):
        config = {'services': 5, 'ticks': 7, 'traffic': 26, 'capacity': 12, 'seed': 131, 'policy': 'random', 'failure': 0.1, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 104)

    def test_scenario_00132(self):
        config = {'services': 6, 'ticks': 8, 'traffic': 27, 'capacity': 1, 'seed': 132, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 27)

    def test_scenario_00133(self):
        config = {'services': 7, 'ticks': 2, 'traffic': 28, 'capacity': 2, 'seed': 133, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 56)

    def test_scenario_00134(self):
        config = {'services': 8, 'ticks': 3, 'traffic': 29, 'capacity': 3, 'seed': 134, 'policy': 'random', 'failure': 0.4, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 87)

    def test_scenario_00135(self):
        config = {'services': 9, 'ticks': 4, 'traffic': 30, 'capacity': 4, 'seed': 135, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 120)

    def test_scenario_00136(self):
        config = {'services': 2, 'ticks': 5, 'traffic': 31, 'capacity': 5, 'seed': 136, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 31)

    def test_scenario_00137(self):
        config = {'services': 3, 'ticks': 6, 'traffic': 32, 'capacity': 6, 'seed': 137, 'policy': 'random', 'failure': 0.2, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 64)

    def test_scenario_00138(self):
        config = {'services': 4, 'ticks': 7, 'traffic': 33, 'capacity': 7, 'seed': 138, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 99)

    def test_scenario_00139(self):
        config = {'services': 5, 'ticks': 8, 'traffic': 34, 'capacity': 8, 'seed': 139, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 136)

    def test_scenario_00140(self):
        config = {'services': 6, 'ticks': 2, 'traffic': 0, 'capacity': 9, 'seed': 140, 'policy': 'random', 'failure': 0.0, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_00141(self):
        config = {'services': 7, 'ticks': 3, 'traffic': 1, 'capacity': 10, 'seed': 141, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 2)

    def test_scenario_00142(self):
        config = {'services': 8, 'ticks': 4, 'traffic': 2, 'capacity': 11, 'seed': 142, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 6)

    def test_scenario_00143(self):
        config = {'services': 9, 'ticks': 5, 'traffic': 3, 'capacity': 12, 'seed': 143, 'policy': 'random', 'failure': 0.3, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_00144(self):
        config = {'services': 2, 'ticks': 6, 'traffic': 4, 'capacity': 1, 'seed': 144, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 4)

    def test_scenario_00145(self):
        config = {'services': 3, 'ticks': 7, 'traffic': 5, 'capacity': 2, 'seed': 145, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 10)

    def test_scenario_00146(self):
        config = {'services': 4, 'ticks': 8, 'traffic': 6, 'capacity': 3, 'seed': 146, 'policy': 'random', 'failure': 0.1, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 18)

    def test_scenario_00147(self):
        config = {'services': 5, 'ticks': 2, 'traffic': 7, 'capacity': 4, 'seed': 147, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 28)

    def test_scenario_00148(self):
        config = {'services': 6, 'ticks': 3, 'traffic': 8, 'capacity': 5, 'seed': 148, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 8)

    def test_scenario_00149(self):
        config = {'services': 7, 'ticks': 4, 'traffic': 9, 'capacity': 6, 'seed': 149, 'policy': 'random', 'failure': 0.4, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 18)

    def test_scenario_00150(self):
        config = {'services': 8, 'ticks': 5, 'traffic': 10, 'capacity': 7, 'seed': 150, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 30)

    def test_scenario_00151(self):
        config = {'services': 9, 'ticks': 6, 'traffic': 11, 'capacity': 8, 'seed': 151, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 44)

    def test_scenario_00152(self):
        config = {'services': 2, 'ticks': 7, 'traffic': 12, 'capacity': 9, 'seed': 152, 'policy': 'random', 'failure': 0.2, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_00153(self):
        config = {'services': 3, 'ticks': 8, 'traffic': 13, 'capacity': 10, 'seed': 153, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 26)

    def test_scenario_00154(self):
        config = {'services': 4, 'ticks': 2, 'traffic': 14, 'capacity': 11, 'seed': 154, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 42)

    def test_scenario_00155(self):
        config = {'services': 5, 'ticks': 3, 'traffic': 15, 'capacity': 12, 'seed': 155, 'policy': 'random', 'failure': 0.0, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 60)

    def test_scenario_00156(self):
        config = {'services': 6, 'ticks': 4, 'traffic': 16, 'capacity': 1, 'seed': 156, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 16)

    def test_scenario_00157(self):
        config = {'services': 7, 'ticks': 5, 'traffic': 17, 'capacity': 2, 'seed': 157, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 34)

    def test_scenario_00158(self):
        config = {'services': 8, 'ticks': 6, 'traffic': 18, 'capacity': 3, 'seed': 158, 'policy': 'random', 'failure': 0.3, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 54)

    def test_scenario_00159(self):
        config = {'services': 9, 'ticks': 7, 'traffic': 19, 'capacity': 4, 'seed': 159, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 76)

    def test_scenario_00160(self):
        config = {'services': 2, 'ticks': 8, 'traffic': 20, 'capacity': 5, 'seed': 160, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 20)

    def test_scenario_00161(self):
        config = {'services': 3, 'ticks': 2, 'traffic': 21, 'capacity': 6, 'seed': 161, 'policy': 'random', 'failure': 0.1, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 42)

    def test_scenario_00162(self):
        config = {'services': 4, 'ticks': 3, 'traffic': 22, 'capacity': 7, 'seed': 162, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 66)

    def test_scenario_00163(self):
        config = {'services': 5, 'ticks': 4, 'traffic': 23, 'capacity': 8, 'seed': 163, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 92)

    def test_scenario_00164(self):
        config = {'services': 6, 'ticks': 5, 'traffic': 24, 'capacity': 9, 'seed': 164, 'policy': 'random', 'failure': 0.4, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_00165(self):
        config = {'services': 7, 'ticks': 6, 'traffic': 25, 'capacity': 10, 'seed': 165, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 50)

    def test_scenario_00166(self):
        config = {'services': 8, 'ticks': 7, 'traffic': 26, 'capacity': 11, 'seed': 166, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 78)

    def test_scenario_00167(self):
        config = {'services': 9, 'ticks': 8, 'traffic': 27, 'capacity': 12, 'seed': 167, 'policy': 'random', 'failure': 0.2, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 108)

    def test_scenario_00168(self):
        config = {'services': 2, 'ticks': 2, 'traffic': 28, 'capacity': 1, 'seed': 168, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 28)

    def test_scenario_00169(self):
        config = {'services': 3, 'ticks': 3, 'traffic': 29, 'capacity': 2, 'seed': 169, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 58)

    def test_scenario_00170(self):
        config = {'services': 4, 'ticks': 4, 'traffic': 30, 'capacity': 3, 'seed': 170, 'policy': 'random', 'failure': 0.0, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 90)

    def test_scenario_00171(self):
        config = {'services': 5, 'ticks': 5, 'traffic': 31, 'capacity': 4, 'seed': 171, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 124)

    def test_scenario_00172(self):
        config = {'services': 6, 'ticks': 6, 'traffic': 32, 'capacity': 5, 'seed': 172, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 32)

    def test_scenario_00173(self):
        config = {'services': 7, 'ticks': 7, 'traffic': 33, 'capacity': 6, 'seed': 173, 'policy': 'random', 'failure': 0.3, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 66)

    def test_scenario_00174(self):
        config = {'services': 8, 'ticks': 8, 'traffic': 34, 'capacity': 7, 'seed': 174, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 102)

    def test_scenario_00175(self):
        config = {'services': 9, 'ticks': 2, 'traffic': 0, 'capacity': 8, 'seed': 175, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_00176(self):
        config = {'services': 2, 'ticks': 3, 'traffic': 1, 'capacity': 9, 'seed': 176, 'policy': 'random', 'failure': 0.1, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 1)

    def test_scenario_00177(self):
        config = {'services': 3, 'ticks': 4, 'traffic': 2, 'capacity': 10, 'seed': 177, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 4)

    def test_scenario_00178(self):
        config = {'services': 4, 'ticks': 5, 'traffic': 3, 'capacity': 11, 'seed': 178, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 9)

    def test_scenario_00179(self):
        config = {'services': 5, 'ticks': 6, 'traffic': 4, 'capacity': 12, 'seed': 179, 'policy': 'random', 'failure': 0.4, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 16)

    def test_scenario_00180(self):
        config = {'services': 6, 'ticks': 7, 'traffic': 5, 'capacity': 1, 'seed': 180, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 5)

    def test_scenario_00181(self):
        config = {'services': 7, 'ticks': 8, 'traffic': 6, 'capacity': 2, 'seed': 181, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_00182(self):
        config = {'services': 8, 'ticks': 2, 'traffic': 7, 'capacity': 3, 'seed': 182, 'policy': 'random', 'failure': 0.2, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 21)

    def test_scenario_00183(self):
        config = {'services': 9, 'ticks': 3, 'traffic': 8, 'capacity': 4, 'seed': 183, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 32)

    def test_scenario_00184(self):
        config = {'services': 2, 'ticks': 4, 'traffic': 9, 'capacity': 5, 'seed': 184, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 9)

    def test_scenario_00185(self):
        config = {'services': 3, 'ticks': 5, 'traffic': 10, 'capacity': 6, 'seed': 185, 'policy': 'random', 'failure': 0.0, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 20)

    def test_scenario_00186(self):
        config = {'services': 4, 'ticks': 6, 'traffic': 11, 'capacity': 7, 'seed': 186, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 33)

    def test_scenario_00187(self):
        config = {'services': 5, 'ticks': 7, 'traffic': 12, 'capacity': 8, 'seed': 187, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_00188(self):
        config = {'services': 6, 'ticks': 8, 'traffic': 13, 'capacity': 9, 'seed': 188, 'policy': 'random', 'failure': 0.3, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 13)

    def test_scenario_00189(self):
        config = {'services': 7, 'ticks': 2, 'traffic': 14, 'capacity': 10, 'seed': 189, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 28)

    def test_scenario_00190(self):
        config = {'services': 8, 'ticks': 3, 'traffic': 15, 'capacity': 11, 'seed': 190, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 45)

    def test_scenario_00191(self):
        config = {'services': 9, 'ticks': 4, 'traffic': 16, 'capacity': 12, 'seed': 191, 'policy': 'random', 'failure': 0.1, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 64)

    def test_scenario_00192(self):
        config = {'services': 2, 'ticks': 5, 'traffic': 17, 'capacity': 1, 'seed': 192, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 17)

    def test_scenario_00193(self):
        config = {'services': 3, 'ticks': 6, 'traffic': 18, 'capacity': 2, 'seed': 193, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 36)

    def test_scenario_00194(self):
        config = {'services': 4, 'ticks': 7, 'traffic': 19, 'capacity': 3, 'seed': 194, 'policy': 'random', 'failure': 0.4, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 57)

    def test_scenario_00195(self):
        config = {'services': 5, 'ticks': 8, 'traffic': 20, 'capacity': 4, 'seed': 195, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 80)

    def test_scenario_00196(self):
        config = {'services': 6, 'ticks': 2, 'traffic': 21, 'capacity': 5, 'seed': 196, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 21)

    def test_scenario_00197(self):
        config = {'services': 7, 'ticks': 3, 'traffic': 22, 'capacity': 6, 'seed': 197, 'policy': 'random', 'failure': 0.2, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 44)

    def test_scenario_00198(self):
        config = {'services': 8, 'ticks': 4, 'traffic': 23, 'capacity': 7, 'seed': 198, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 69)

    def test_scenario_00199(self):
        config = {'services': 9, 'ticks': 5, 'traffic': 24, 'capacity': 8, 'seed': 199, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 96)
