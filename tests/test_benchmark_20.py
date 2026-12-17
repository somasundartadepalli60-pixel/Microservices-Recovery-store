import unittest
from engine import simulate

class Benchmark(unittest.TestCase):

    def test_scenario_04000(self):
        config = {'services': 2, 'ticks': 5, 'traffic': 10, 'capacity': 5, 'seed': 4000, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 10)

    def test_scenario_04001(self):
        config = {'services': 3, 'ticks': 6, 'traffic': 11, 'capacity': 6, 'seed': 4001, 'policy': 'random', 'failure': 0.1, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 22)

    def test_scenario_04002(self):
        config = {'services': 4, 'ticks': 7, 'traffic': 12, 'capacity': 7, 'seed': 4002, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 36)

    def test_scenario_04003(self):
        config = {'services': 5, 'ticks': 8, 'traffic': 13, 'capacity': 8, 'seed': 4003, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 52)

    def test_scenario_04004(self):
        config = {'services': 6, 'ticks': 2, 'traffic': 14, 'capacity': 9, 'seed': 4004, 'policy': 'random', 'failure': 0.4, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 14)

    def test_scenario_04005(self):
        config = {'services': 7, 'ticks': 3, 'traffic': 15, 'capacity': 10, 'seed': 4005, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 30)

    def test_scenario_04006(self):
        config = {'services': 8, 'ticks': 4, 'traffic': 16, 'capacity': 11, 'seed': 4006, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_04007(self):
        config = {'services': 9, 'ticks': 5, 'traffic': 17, 'capacity': 12, 'seed': 4007, 'policy': 'random', 'failure': 0.2, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 68)

    def test_scenario_04008(self):
        config = {'services': 2, 'ticks': 6, 'traffic': 18, 'capacity': 1, 'seed': 4008, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 18)

    def test_scenario_04009(self):
        config = {'services': 3, 'ticks': 7, 'traffic': 19, 'capacity': 2, 'seed': 4009, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 38)

    def test_scenario_04010(self):
        config = {'services': 4, 'ticks': 8, 'traffic': 20, 'capacity': 3, 'seed': 4010, 'policy': 'random', 'failure': 0.0, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 60)

    def test_scenario_04011(self):
        config = {'services': 5, 'ticks': 2, 'traffic': 21, 'capacity': 4, 'seed': 4011, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 84)

    def test_scenario_04012(self):
        config = {'services': 6, 'ticks': 3, 'traffic': 22, 'capacity': 5, 'seed': 4012, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 22)

    def test_scenario_04013(self):
        config = {'services': 7, 'ticks': 4, 'traffic': 23, 'capacity': 6, 'seed': 4013, 'policy': 'random', 'failure': 0.3, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 46)

    def test_scenario_04014(self):
        config = {'services': 8, 'ticks': 5, 'traffic': 24, 'capacity': 7, 'seed': 4014, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 72)

    def test_scenario_04015(self):
        config = {'services': 9, 'ticks': 6, 'traffic': 25, 'capacity': 8, 'seed': 4015, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 100)

    def test_scenario_04016(self):
        config = {'services': 2, 'ticks': 7, 'traffic': 26, 'capacity': 9, 'seed': 4016, 'policy': 'random', 'failure': 0.1, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 26)

    def test_scenario_04017(self):
        config = {'services': 3, 'ticks': 8, 'traffic': 27, 'capacity': 10, 'seed': 4017, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 54)

    def test_scenario_04018(self):
        config = {'services': 4, 'ticks': 2, 'traffic': 28, 'capacity': 11, 'seed': 4018, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 84)

    def test_scenario_04019(self):
        config = {'services': 5, 'ticks': 3, 'traffic': 29, 'capacity': 12, 'seed': 4019, 'policy': 'random', 'failure': 0.4, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 116)

    def test_scenario_04020(self):
        config = {'services': 6, 'ticks': 4, 'traffic': 30, 'capacity': 1, 'seed': 4020, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 30)

    def test_scenario_04021(self):
        config = {'services': 7, 'ticks': 5, 'traffic': 31, 'capacity': 2, 'seed': 4021, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 62)

    def test_scenario_04022(self):
        config = {'services': 8, 'ticks': 6, 'traffic': 32, 'capacity': 3, 'seed': 4022, 'policy': 'random', 'failure': 0.2, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 96)

    def test_scenario_04023(self):
        config = {'services': 9, 'ticks': 7, 'traffic': 33, 'capacity': 4, 'seed': 4023, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 132)

    def test_scenario_04024(self):
        config = {'services': 2, 'ticks': 8, 'traffic': 34, 'capacity': 5, 'seed': 4024, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 34)

    def test_scenario_04025(self):
        config = {'services': 3, 'ticks': 2, 'traffic': 0, 'capacity': 6, 'seed': 4025, 'policy': 'random', 'failure': 0.0, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_04026(self):
        config = {'services': 4, 'ticks': 3, 'traffic': 1, 'capacity': 7, 'seed': 4026, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 3)

    def test_scenario_04027(self):
        config = {'services': 5, 'ticks': 4, 'traffic': 2, 'capacity': 8, 'seed': 4027, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 8)

    def test_scenario_04028(self):
        config = {'services': 6, 'ticks': 5, 'traffic': 3, 'capacity': 9, 'seed': 4028, 'policy': 'random', 'failure': 0.3, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 3)

    def test_scenario_04029(self):
        config = {'services': 7, 'ticks': 6, 'traffic': 4, 'capacity': 10, 'seed': 4029, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 8)

    def test_scenario_04030(self):
        config = {'services': 8, 'ticks': 7, 'traffic': 5, 'capacity': 11, 'seed': 4030, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 15)

    def test_scenario_04031(self):
        config = {'services': 9, 'ticks': 8, 'traffic': 6, 'capacity': 12, 'seed': 4031, 'policy': 'random', 'failure': 0.1, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_04032(self):
        config = {'services': 2, 'ticks': 2, 'traffic': 7, 'capacity': 1, 'seed': 4032, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 7)

    def test_scenario_04033(self):
        config = {'services': 3, 'ticks': 3, 'traffic': 8, 'capacity': 2, 'seed': 4033, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 16)

    def test_scenario_04034(self):
        config = {'services': 4, 'ticks': 4, 'traffic': 9, 'capacity': 3, 'seed': 4034, 'policy': 'random', 'failure': 0.4, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 27)

    def test_scenario_04035(self):
        config = {'services': 5, 'ticks': 5, 'traffic': 10, 'capacity': 4, 'seed': 4035, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 40)

    def test_scenario_04036(self):
        config = {'services': 6, 'ticks': 6, 'traffic': 11, 'capacity': 5, 'seed': 4036, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 11)

    def test_scenario_04037(self):
        config = {'services': 7, 'ticks': 7, 'traffic': 12, 'capacity': 6, 'seed': 4037, 'policy': 'random', 'failure': 0.2, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_04038(self):
        config = {'services': 8, 'ticks': 8, 'traffic': 13, 'capacity': 7, 'seed': 4038, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 39)

    def test_scenario_04039(self):
        config = {'services': 9, 'ticks': 2, 'traffic': 14, 'capacity': 8, 'seed': 4039, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 56)

    def test_scenario_04040(self):
        config = {'services': 2, 'ticks': 3, 'traffic': 15, 'capacity': 9, 'seed': 4040, 'policy': 'random', 'failure': 0.0, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 15)

    def test_scenario_04041(self):
        config = {'services': 3, 'ticks': 4, 'traffic': 16, 'capacity': 10, 'seed': 4041, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 32)

    def test_scenario_04042(self):
        config = {'services': 4, 'ticks': 5, 'traffic': 17, 'capacity': 11, 'seed': 4042, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 51)

    def test_scenario_04043(self):
        config = {'services': 5, 'ticks': 6, 'traffic': 18, 'capacity': 12, 'seed': 4043, 'policy': 'random', 'failure': 0.3, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 72)

    def test_scenario_04044(self):
        config = {'services': 6, 'ticks': 7, 'traffic': 19, 'capacity': 1, 'seed': 4044, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 19)

    def test_scenario_04045(self):
        config = {'services': 7, 'ticks': 8, 'traffic': 20, 'capacity': 2, 'seed': 4045, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 40)

    def test_scenario_04046(self):
        config = {'services': 8, 'ticks': 2, 'traffic': 21, 'capacity': 3, 'seed': 4046, 'policy': 'random', 'failure': 0.1, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 63)

    def test_scenario_04047(self):
        config = {'services': 9, 'ticks': 3, 'traffic': 22, 'capacity': 4, 'seed': 4047, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 88)

    def test_scenario_04048(self):
        config = {'services': 2, 'ticks': 4, 'traffic': 23, 'capacity': 5, 'seed': 4048, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 23)

    def test_scenario_04049(self):
        config = {'services': 3, 'ticks': 5, 'traffic': 24, 'capacity': 6, 'seed': 4049, 'policy': 'random', 'failure': 0.4, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_04050(self):
        config = {'services': 4, 'ticks': 6, 'traffic': 25, 'capacity': 7, 'seed': 4050, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 75)

    def test_scenario_04051(self):
        config = {'services': 5, 'ticks': 7, 'traffic': 26, 'capacity': 8, 'seed': 4051, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 104)

    def test_scenario_04052(self):
        config = {'services': 6, 'ticks': 8, 'traffic': 27, 'capacity': 9, 'seed': 4052, 'policy': 'random', 'failure': 0.2, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 27)

    def test_scenario_04053(self):
        config = {'services': 7, 'ticks': 2, 'traffic': 28, 'capacity': 10, 'seed': 4053, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 56)

    def test_scenario_04054(self):
        config = {'services': 8, 'ticks': 3, 'traffic': 29, 'capacity': 11, 'seed': 4054, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 87)

    def test_scenario_04055(self):
        config = {'services': 9, 'ticks': 4, 'traffic': 30, 'capacity': 12, 'seed': 4055, 'policy': 'random', 'failure': 0.0, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 120)

    def test_scenario_04056(self):
        config = {'services': 2, 'ticks': 5, 'traffic': 31, 'capacity': 1, 'seed': 4056, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 31)

    def test_scenario_04057(self):
        config = {'services': 3, 'ticks': 6, 'traffic': 32, 'capacity': 2, 'seed': 4057, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 64)

    def test_scenario_04058(self):
        config = {'services': 4, 'ticks': 7, 'traffic': 33, 'capacity': 3, 'seed': 4058, 'policy': 'random', 'failure': 0.3, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 99)

    def test_scenario_04059(self):
        config = {'services': 5, 'ticks': 8, 'traffic': 34, 'capacity': 4, 'seed': 4059, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 136)

    def test_scenario_04060(self):
        config = {'services': 6, 'ticks': 2, 'traffic': 0, 'capacity': 5, 'seed': 4060, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_04061(self):
        config = {'services': 7, 'ticks': 3, 'traffic': 1, 'capacity': 6, 'seed': 4061, 'policy': 'random', 'failure': 0.1, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 2)

    def test_scenario_04062(self):
        config = {'services': 8, 'ticks': 4, 'traffic': 2, 'capacity': 7, 'seed': 4062, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 6)

    def test_scenario_04063(self):
        config = {'services': 9, 'ticks': 5, 'traffic': 3, 'capacity': 8, 'seed': 4063, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_04064(self):
        config = {'services': 2, 'ticks': 6, 'traffic': 4, 'capacity': 9, 'seed': 4064, 'policy': 'random', 'failure': 0.4, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 4)

    def test_scenario_04065(self):
        config = {'services': 3, 'ticks': 7, 'traffic': 5, 'capacity': 10, 'seed': 4065, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 10)

    def test_scenario_04066(self):
        config = {'services': 4, 'ticks': 8, 'traffic': 6, 'capacity': 11, 'seed': 4066, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 18)

    def test_scenario_04067(self):
        config = {'services': 5, 'ticks': 2, 'traffic': 7, 'capacity': 12, 'seed': 4067, 'policy': 'random', 'failure': 0.2, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 28)

    def test_scenario_04068(self):
        config = {'services': 6, 'ticks': 3, 'traffic': 8, 'capacity': 1, 'seed': 4068, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 8)

    def test_scenario_04069(self):
        config = {'services': 7, 'ticks': 4, 'traffic': 9, 'capacity': 2, 'seed': 4069, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 18)

    def test_scenario_04070(self):
        config = {'services': 8, 'ticks': 5, 'traffic': 10, 'capacity': 3, 'seed': 4070, 'policy': 'random', 'failure': 0.0, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 30)

    def test_scenario_04071(self):
        config = {'services': 9, 'ticks': 6, 'traffic': 11, 'capacity': 4, 'seed': 4071, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 44)

    def test_scenario_04072(self):
        config = {'services': 2, 'ticks': 7, 'traffic': 12, 'capacity': 5, 'seed': 4072, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_04073(self):
        config = {'services': 3, 'ticks': 8, 'traffic': 13, 'capacity': 6, 'seed': 4073, 'policy': 'random', 'failure': 0.3, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 26)

    def test_scenario_04074(self):
        config = {'services': 4, 'ticks': 2, 'traffic': 14, 'capacity': 7, 'seed': 4074, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 42)

    def test_scenario_04075(self):
        config = {'services': 5, 'ticks': 3, 'traffic': 15, 'capacity': 8, 'seed': 4075, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 60)

    def test_scenario_04076(self):
        config = {'services': 6, 'ticks': 4, 'traffic': 16, 'capacity': 9, 'seed': 4076, 'policy': 'random', 'failure': 0.1, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 16)

    def test_scenario_04077(self):
        config = {'services': 7, 'ticks': 5, 'traffic': 17, 'capacity': 10, 'seed': 4077, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 34)

    def test_scenario_04078(self):
        config = {'services': 8, 'ticks': 6, 'traffic': 18, 'capacity': 11, 'seed': 4078, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 54)

    def test_scenario_04079(self):
        config = {'services': 9, 'ticks': 7, 'traffic': 19, 'capacity': 12, 'seed': 4079, 'policy': 'random', 'failure': 0.4, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 76)

    def test_scenario_04080(self):
        config = {'services': 2, 'ticks': 8, 'traffic': 20, 'capacity': 1, 'seed': 4080, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 20)

    def test_scenario_04081(self):
        config = {'services': 3, 'ticks': 2, 'traffic': 21, 'capacity': 2, 'seed': 4081, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 42)

    def test_scenario_04082(self):
        config = {'services': 4, 'ticks': 3, 'traffic': 22, 'capacity': 3, 'seed': 4082, 'policy': 'random', 'failure': 0.2, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 66)

    def test_scenario_04083(self):
        config = {'services': 5, 'ticks': 4, 'traffic': 23, 'capacity': 4, 'seed': 4083, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 92)

    def test_scenario_04084(self):
        config = {'services': 6, 'ticks': 5, 'traffic': 24, 'capacity': 5, 'seed': 4084, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_04085(self):
        config = {'services': 7, 'ticks': 6, 'traffic': 25, 'capacity': 6, 'seed': 4085, 'policy': 'random', 'failure': 0.0, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 50)

    def test_scenario_04086(self):
        config = {'services': 8, 'ticks': 7, 'traffic': 26, 'capacity': 7, 'seed': 4086, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 78)

    def test_scenario_04087(self):
        config = {'services': 9, 'ticks': 8, 'traffic': 27, 'capacity': 8, 'seed': 4087, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 108)

    def test_scenario_04088(self):
        config = {'services': 2, 'ticks': 2, 'traffic': 28, 'capacity': 9, 'seed': 4088, 'policy': 'random', 'failure': 0.3, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 28)

    def test_scenario_04089(self):
        config = {'services': 3, 'ticks': 3, 'traffic': 29, 'capacity': 10, 'seed': 4089, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 58)

    def test_scenario_04090(self):
        config = {'services': 4, 'ticks': 4, 'traffic': 30, 'capacity': 11, 'seed': 4090, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 90)

    def test_scenario_04091(self):
        config = {'services': 5, 'ticks': 5, 'traffic': 31, 'capacity': 12, 'seed': 4091, 'policy': 'random', 'failure': 0.1, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 124)

    def test_scenario_04092(self):
        config = {'services': 6, 'ticks': 6, 'traffic': 32, 'capacity': 1, 'seed': 4092, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 32)

    def test_scenario_04093(self):
        config = {'services': 7, 'ticks': 7, 'traffic': 33, 'capacity': 2, 'seed': 4093, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 66)

    def test_scenario_04094(self):
        config = {'services': 8, 'ticks': 8, 'traffic': 34, 'capacity': 3, 'seed': 4094, 'policy': 'random', 'failure': 0.4, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 102)

    def test_scenario_04095(self):
        config = {'services': 9, 'ticks': 2, 'traffic': 0, 'capacity': 4, 'seed': 4095, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_04096(self):
        config = {'services': 2, 'ticks': 3, 'traffic': 1, 'capacity': 5, 'seed': 4096, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 1)

    def test_scenario_04097(self):
        config = {'services': 3, 'ticks': 4, 'traffic': 2, 'capacity': 6, 'seed': 4097, 'policy': 'random', 'failure': 0.2, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 4)

    def test_scenario_04098(self):
        config = {'services': 4, 'ticks': 5, 'traffic': 3, 'capacity': 7, 'seed': 4098, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 9)

    def test_scenario_04099(self):
        config = {'services': 5, 'ticks': 6, 'traffic': 4, 'capacity': 8, 'seed': 4099, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 16)

    def test_scenario_04100(self):
        config = {'services': 6, 'ticks': 7, 'traffic': 5, 'capacity': 9, 'seed': 4100, 'policy': 'random', 'failure': 0.0, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 5)

    def test_scenario_04101(self):
        config = {'services': 7, 'ticks': 8, 'traffic': 6, 'capacity': 10, 'seed': 4101, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_04102(self):
        config = {'services': 8, 'ticks': 2, 'traffic': 7, 'capacity': 11, 'seed': 4102, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 21)

    def test_scenario_04103(self):
        config = {'services': 9, 'ticks': 3, 'traffic': 8, 'capacity': 12, 'seed': 4103, 'policy': 'random', 'failure': 0.3, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 32)

    def test_scenario_04104(self):
        config = {'services': 2, 'ticks': 4, 'traffic': 9, 'capacity': 1, 'seed': 4104, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 9)

    def test_scenario_04105(self):
        config = {'services': 3, 'ticks': 5, 'traffic': 10, 'capacity': 2, 'seed': 4105, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 20)

    def test_scenario_04106(self):
        config = {'services': 4, 'ticks': 6, 'traffic': 11, 'capacity': 3, 'seed': 4106, 'policy': 'random', 'failure': 0.1, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 33)

    def test_scenario_04107(self):
        config = {'services': 5, 'ticks': 7, 'traffic': 12, 'capacity': 4, 'seed': 4107, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_04108(self):
        config = {'services': 6, 'ticks': 8, 'traffic': 13, 'capacity': 5, 'seed': 4108, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 13)

    def test_scenario_04109(self):
        config = {'services': 7, 'ticks': 2, 'traffic': 14, 'capacity': 6, 'seed': 4109, 'policy': 'random', 'failure': 0.4, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 28)

    def test_scenario_04110(self):
        config = {'services': 8, 'ticks': 3, 'traffic': 15, 'capacity': 7, 'seed': 4110, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 45)

    def test_scenario_04111(self):
        config = {'services': 9, 'ticks': 4, 'traffic': 16, 'capacity': 8, 'seed': 4111, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 64)

    def test_scenario_04112(self):
        config = {'services': 2, 'ticks': 5, 'traffic': 17, 'capacity': 9, 'seed': 4112, 'policy': 'random', 'failure': 0.2, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 17)

    def test_scenario_04113(self):
        config = {'services': 3, 'ticks': 6, 'traffic': 18, 'capacity': 10, 'seed': 4113, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 36)

    def test_scenario_04114(self):
        config = {'services': 4, 'ticks': 7, 'traffic': 19, 'capacity': 11, 'seed': 4114, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 57)

    def test_scenario_04115(self):
        config = {'services': 5, 'ticks': 8, 'traffic': 20, 'capacity': 12, 'seed': 4115, 'policy': 'random', 'failure': 0.0, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 80)

    def test_scenario_04116(self):
        config = {'services': 6, 'ticks': 2, 'traffic': 21, 'capacity': 1, 'seed': 4116, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 21)

    def test_scenario_04117(self):
        config = {'services': 7, 'ticks': 3, 'traffic': 22, 'capacity': 2, 'seed': 4117, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 44)

    def test_scenario_04118(self):
        config = {'services': 8, 'ticks': 4, 'traffic': 23, 'capacity': 3, 'seed': 4118, 'policy': 'random', 'failure': 0.3, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 69)

    def test_scenario_04119(self):
        config = {'services': 9, 'ticks': 5, 'traffic': 24, 'capacity': 4, 'seed': 4119, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 96)

    def test_scenario_04120(self):
        config = {'services': 2, 'ticks': 6, 'traffic': 25, 'capacity': 5, 'seed': 4120, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 25)

    def test_scenario_04121(self):
        config = {'services': 3, 'ticks': 7, 'traffic': 26, 'capacity': 6, 'seed': 4121, 'policy': 'random', 'failure': 0.1, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 52)

    def test_scenario_04122(self):
        config = {'services': 4, 'ticks': 8, 'traffic': 27, 'capacity': 7, 'seed': 4122, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 81)

    def test_scenario_04123(self):
        config = {'services': 5, 'ticks': 2, 'traffic': 28, 'capacity': 8, 'seed': 4123, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 112)

    def test_scenario_04124(self):
        config = {'services': 6, 'ticks': 3, 'traffic': 29, 'capacity': 9, 'seed': 4124, 'policy': 'random', 'failure': 0.4, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 29)

    def test_scenario_04125(self):
        config = {'services': 7, 'ticks': 4, 'traffic': 30, 'capacity': 10, 'seed': 4125, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 60)

    def test_scenario_04126(self):
        config = {'services': 8, 'ticks': 5, 'traffic': 31, 'capacity': 11, 'seed': 4126, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 93)

    def test_scenario_04127(self):
        config = {'services': 9, 'ticks': 6, 'traffic': 32, 'capacity': 12, 'seed': 4127, 'policy': 'random', 'failure': 0.2, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 128)

    def test_scenario_04128(self):
        config = {'services': 2, 'ticks': 7, 'traffic': 33, 'capacity': 1, 'seed': 4128, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 33)

    def test_scenario_04129(self):
        config = {'services': 3, 'ticks': 8, 'traffic': 34, 'capacity': 2, 'seed': 4129, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 68)

    def test_scenario_04130(self):
        config = {'services': 4, 'ticks': 2, 'traffic': 0, 'capacity': 3, 'seed': 4130, 'policy': 'random', 'failure': 0.0, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_04131(self):
        config = {'services': 5, 'ticks': 3, 'traffic': 1, 'capacity': 4, 'seed': 4131, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 4)

    def test_scenario_04132(self):
        config = {'services': 6, 'ticks': 4, 'traffic': 2, 'capacity': 5, 'seed': 4132, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 2)

    def test_scenario_04133(self):
        config = {'services': 7, 'ticks': 5, 'traffic': 3, 'capacity': 6, 'seed': 4133, 'policy': 'random', 'failure': 0.3, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 6)

    def test_scenario_04134(self):
        config = {'services': 8, 'ticks': 6, 'traffic': 4, 'capacity': 7, 'seed': 4134, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_04135(self):
        config = {'services': 9, 'ticks': 7, 'traffic': 5, 'capacity': 8, 'seed': 4135, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 20)

    def test_scenario_04136(self):
        config = {'services': 2, 'ticks': 8, 'traffic': 6, 'capacity': 9, 'seed': 4136, 'policy': 'random', 'failure': 0.1, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 6)

    def test_scenario_04137(self):
        config = {'services': 3, 'ticks': 2, 'traffic': 7, 'capacity': 10, 'seed': 4137, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 14)

    def test_scenario_04138(self):
        config = {'services': 4, 'ticks': 3, 'traffic': 8, 'capacity': 11, 'seed': 4138, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_04139(self):
        config = {'services': 5, 'ticks': 4, 'traffic': 9, 'capacity': 12, 'seed': 4139, 'policy': 'random', 'failure': 0.4, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 36)

    def test_scenario_04140(self):
        config = {'services': 6, 'ticks': 5, 'traffic': 10, 'capacity': 1, 'seed': 4140, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 10)

    def test_scenario_04141(self):
        config = {'services': 7, 'ticks': 6, 'traffic': 11, 'capacity': 2, 'seed': 4141, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 22)

    def test_scenario_04142(self):
        config = {'services': 8, 'ticks': 7, 'traffic': 12, 'capacity': 3, 'seed': 4142, 'policy': 'random', 'failure': 0.2, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 36)

    def test_scenario_04143(self):
        config = {'services': 9, 'ticks': 8, 'traffic': 13, 'capacity': 4, 'seed': 4143, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 52)

    def test_scenario_04144(self):
        config = {'services': 2, 'ticks': 2, 'traffic': 14, 'capacity': 5, 'seed': 4144, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 14)

    def test_scenario_04145(self):
        config = {'services': 3, 'ticks': 3, 'traffic': 15, 'capacity': 6, 'seed': 4145, 'policy': 'random', 'failure': 0.0, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 30)

    def test_scenario_04146(self):
        config = {'services': 4, 'ticks': 4, 'traffic': 16, 'capacity': 7, 'seed': 4146, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_04147(self):
        config = {'services': 5, 'ticks': 5, 'traffic': 17, 'capacity': 8, 'seed': 4147, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 68)

    def test_scenario_04148(self):
        config = {'services': 6, 'ticks': 6, 'traffic': 18, 'capacity': 9, 'seed': 4148, 'policy': 'random', 'failure': 0.3, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 18)

    def test_scenario_04149(self):
        config = {'services': 7, 'ticks': 7, 'traffic': 19, 'capacity': 10, 'seed': 4149, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 38)

    def test_scenario_04150(self):
        config = {'services': 8, 'ticks': 8, 'traffic': 20, 'capacity': 11, 'seed': 4150, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 60)

    def test_scenario_04151(self):
        config = {'services': 9, 'ticks': 2, 'traffic': 21, 'capacity': 12, 'seed': 4151, 'policy': 'random', 'failure': 0.1, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 84)

    def test_scenario_04152(self):
        config = {'services': 2, 'ticks': 3, 'traffic': 22, 'capacity': 1, 'seed': 4152, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 22)

    def test_scenario_04153(self):
        config = {'services': 3, 'ticks': 4, 'traffic': 23, 'capacity': 2, 'seed': 4153, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 46)

    def test_scenario_04154(self):
        config = {'services': 4, 'ticks': 5, 'traffic': 24, 'capacity': 3, 'seed': 4154, 'policy': 'random', 'failure': 0.4, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 72)

    def test_scenario_04155(self):
        config = {'services': 5, 'ticks': 6, 'traffic': 25, 'capacity': 4, 'seed': 4155, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 100)

    def test_scenario_04156(self):
        config = {'services': 6, 'ticks': 7, 'traffic': 26, 'capacity': 5, 'seed': 4156, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 26)

    def test_scenario_04157(self):
        config = {'services': 7, 'ticks': 8, 'traffic': 27, 'capacity': 6, 'seed': 4157, 'policy': 'random', 'failure': 0.2, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 54)

    def test_scenario_04158(self):
        config = {'services': 8, 'ticks': 2, 'traffic': 28, 'capacity': 7, 'seed': 4158, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 84)

    def test_scenario_04159(self):
        config = {'services': 9, 'ticks': 3, 'traffic': 29, 'capacity': 8, 'seed': 4159, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 116)

    def test_scenario_04160(self):
        config = {'services': 2, 'ticks': 4, 'traffic': 30, 'capacity': 9, 'seed': 4160, 'policy': 'random', 'failure': 0.0, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 30)

    def test_scenario_04161(self):
        config = {'services': 3, 'ticks': 5, 'traffic': 31, 'capacity': 10, 'seed': 4161, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 62)

    def test_scenario_04162(self):
        config = {'services': 4, 'ticks': 6, 'traffic': 32, 'capacity': 11, 'seed': 4162, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 96)

    def test_scenario_04163(self):
        config = {'services': 5, 'ticks': 7, 'traffic': 33, 'capacity': 12, 'seed': 4163, 'policy': 'random', 'failure': 0.3, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 132)

    def test_scenario_04164(self):
        config = {'services': 6, 'ticks': 8, 'traffic': 34, 'capacity': 1, 'seed': 4164, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 34)

    def test_scenario_04165(self):
        config = {'services': 7, 'ticks': 2, 'traffic': 0, 'capacity': 2, 'seed': 4165, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_04166(self):
        config = {'services': 8, 'ticks': 3, 'traffic': 1, 'capacity': 3, 'seed': 4166, 'policy': 'random', 'failure': 0.1, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 3)

    def test_scenario_04167(self):
        config = {'services': 9, 'ticks': 4, 'traffic': 2, 'capacity': 4, 'seed': 4167, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 8)

    def test_scenario_04168(self):
        config = {'services': 2, 'ticks': 5, 'traffic': 3, 'capacity': 5, 'seed': 4168, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 3)

    def test_scenario_04169(self):
        config = {'services': 3, 'ticks': 6, 'traffic': 4, 'capacity': 6, 'seed': 4169, 'policy': 'random', 'failure': 0.4, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 8)

    def test_scenario_04170(self):
        config = {'services': 4, 'ticks': 7, 'traffic': 5, 'capacity': 7, 'seed': 4170, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 15)

    def test_scenario_04171(self):
        config = {'services': 5, 'ticks': 8, 'traffic': 6, 'capacity': 8, 'seed': 4171, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_04172(self):
        config = {'services': 6, 'ticks': 2, 'traffic': 7, 'capacity': 9, 'seed': 4172, 'policy': 'random', 'failure': 0.2, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 7)

    def test_scenario_04173(self):
        config = {'services': 7, 'ticks': 3, 'traffic': 8, 'capacity': 10, 'seed': 4173, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 16)

    def test_scenario_04174(self):
        config = {'services': 8, 'ticks': 4, 'traffic': 9, 'capacity': 11, 'seed': 4174, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 27)

    def test_scenario_04175(self):
        config = {'services': 9, 'ticks': 5, 'traffic': 10, 'capacity': 12, 'seed': 4175, 'policy': 'random', 'failure': 0.0, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 40)

    def test_scenario_04176(self):
        config = {'services': 2, 'ticks': 6, 'traffic': 11, 'capacity': 1, 'seed': 4176, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 11)

    def test_scenario_04177(self):
        config = {'services': 3, 'ticks': 7, 'traffic': 12, 'capacity': 2, 'seed': 4177, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_04178(self):
        config = {'services': 4, 'ticks': 8, 'traffic': 13, 'capacity': 3, 'seed': 4178, 'policy': 'random', 'failure': 0.3, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 39)

    def test_scenario_04179(self):
        config = {'services': 5, 'ticks': 2, 'traffic': 14, 'capacity': 4, 'seed': 4179, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 56)

    def test_scenario_04180(self):
        config = {'services': 6, 'ticks': 3, 'traffic': 15, 'capacity': 5, 'seed': 4180, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 15)

    def test_scenario_04181(self):
        config = {'services': 7, 'ticks': 4, 'traffic': 16, 'capacity': 6, 'seed': 4181, 'policy': 'random', 'failure': 0.1, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 32)

    def test_scenario_04182(self):
        config = {'services': 8, 'ticks': 5, 'traffic': 17, 'capacity': 7, 'seed': 4182, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 51)

    def test_scenario_04183(self):
        config = {'services': 9, 'ticks': 6, 'traffic': 18, 'capacity': 8, 'seed': 4183, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 72)

    def test_scenario_04184(self):
        config = {'services': 2, 'ticks': 7, 'traffic': 19, 'capacity': 9, 'seed': 4184, 'policy': 'random', 'failure': 0.4, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 19)

    def test_scenario_04185(self):
        config = {'services': 3, 'ticks': 8, 'traffic': 20, 'capacity': 10, 'seed': 4185, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 40)

    def test_scenario_04186(self):
        config = {'services': 4, 'ticks': 2, 'traffic': 21, 'capacity': 11, 'seed': 4186, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 63)

    def test_scenario_04187(self):
        config = {'services': 5, 'ticks': 3, 'traffic': 22, 'capacity': 12, 'seed': 4187, 'policy': 'random', 'failure': 0.2, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 88)

    def test_scenario_04188(self):
        config = {'services': 6, 'ticks': 4, 'traffic': 23, 'capacity': 1, 'seed': 4188, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 23)

    def test_scenario_04189(self):
        config = {'services': 7, 'ticks': 5, 'traffic': 24, 'capacity': 2, 'seed': 4189, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_04190(self):
        config = {'services': 8, 'ticks': 6, 'traffic': 25, 'capacity': 3, 'seed': 4190, 'policy': 'random', 'failure': 0.0, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 75)

    def test_scenario_04191(self):
        config = {'services': 9, 'ticks': 7, 'traffic': 26, 'capacity': 4, 'seed': 4191, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 104)

    def test_scenario_04192(self):
        config = {'services': 2, 'ticks': 8, 'traffic': 27, 'capacity': 5, 'seed': 4192, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 27)

    def test_scenario_04193(self):
        config = {'services': 3, 'ticks': 2, 'traffic': 28, 'capacity': 6, 'seed': 4193, 'policy': 'random', 'failure': 0.3, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 56)

    def test_scenario_04194(self):
        config = {'services': 4, 'ticks': 3, 'traffic': 29, 'capacity': 7, 'seed': 4194, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 87)

    def test_scenario_04195(self):
        config = {'services': 5, 'ticks': 4, 'traffic': 30, 'capacity': 8, 'seed': 4195, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 120)

    def test_scenario_04196(self):
        config = {'services': 6, 'ticks': 5, 'traffic': 31, 'capacity': 9, 'seed': 4196, 'policy': 'random', 'failure': 0.1, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 31)

    def test_scenario_04197(self):
        config = {'services': 7, 'ticks': 6, 'traffic': 32, 'capacity': 10, 'seed': 4197, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 64)

    def test_scenario_04198(self):
        config = {'services': 8, 'ticks': 7, 'traffic': 33, 'capacity': 11, 'seed': 4198, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 99)

    def test_scenario_04199(self):
        config = {'services': 9, 'ticks': 8, 'traffic': 34, 'capacity': 12, 'seed': 4199, 'policy': 'random', 'failure': 0.4, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 136)
