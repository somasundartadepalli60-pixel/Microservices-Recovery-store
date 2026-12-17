import unittest
from engine import simulate

class Benchmark(unittest.TestCase):

    def test_scenario_01200(self):
        config = {'services': 2, 'ticks': 5, 'traffic': 10, 'capacity': 1, 'seed': 1200, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 10)

    def test_scenario_01201(self):
        config = {'services': 3, 'ticks': 6, 'traffic': 11, 'capacity': 2, 'seed': 1201, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 22)

    def test_scenario_01202(self):
        config = {'services': 4, 'ticks': 7, 'traffic': 12, 'capacity': 3, 'seed': 1202, 'policy': 'random', 'failure': 0.2, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 36)

    def test_scenario_01203(self):
        config = {'services': 5, 'ticks': 8, 'traffic': 13, 'capacity': 4, 'seed': 1203, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 52)

    def test_scenario_01204(self):
        config = {'services': 6, 'ticks': 2, 'traffic': 14, 'capacity': 5, 'seed': 1204, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 14)

    def test_scenario_01205(self):
        config = {'services': 7, 'ticks': 3, 'traffic': 15, 'capacity': 6, 'seed': 1205, 'policy': 'random', 'failure': 0.0, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 30)

    def test_scenario_01206(self):
        config = {'services': 8, 'ticks': 4, 'traffic': 16, 'capacity': 7, 'seed': 1206, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_01207(self):
        config = {'services': 9, 'ticks': 5, 'traffic': 17, 'capacity': 8, 'seed': 1207, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 68)

    def test_scenario_01208(self):
        config = {'services': 2, 'ticks': 6, 'traffic': 18, 'capacity': 9, 'seed': 1208, 'policy': 'random', 'failure': 0.3, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 18)

    def test_scenario_01209(self):
        config = {'services': 3, 'ticks': 7, 'traffic': 19, 'capacity': 10, 'seed': 1209, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 38)

    def test_scenario_01210(self):
        config = {'services': 4, 'ticks': 8, 'traffic': 20, 'capacity': 11, 'seed': 1210, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 60)

    def test_scenario_01211(self):
        config = {'services': 5, 'ticks': 2, 'traffic': 21, 'capacity': 12, 'seed': 1211, 'policy': 'random', 'failure': 0.1, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 84)

    def test_scenario_01212(self):
        config = {'services': 6, 'ticks': 3, 'traffic': 22, 'capacity': 1, 'seed': 1212, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 22)

    def test_scenario_01213(self):
        config = {'services': 7, 'ticks': 4, 'traffic': 23, 'capacity': 2, 'seed': 1213, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 46)

    def test_scenario_01214(self):
        config = {'services': 8, 'ticks': 5, 'traffic': 24, 'capacity': 3, 'seed': 1214, 'policy': 'random', 'failure': 0.4, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 72)

    def test_scenario_01215(self):
        config = {'services': 9, 'ticks': 6, 'traffic': 25, 'capacity': 4, 'seed': 1215, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 100)

    def test_scenario_01216(self):
        config = {'services': 2, 'ticks': 7, 'traffic': 26, 'capacity': 5, 'seed': 1216, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 26)

    def test_scenario_01217(self):
        config = {'services': 3, 'ticks': 8, 'traffic': 27, 'capacity': 6, 'seed': 1217, 'policy': 'random', 'failure': 0.2, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 54)

    def test_scenario_01218(self):
        config = {'services': 4, 'ticks': 2, 'traffic': 28, 'capacity': 7, 'seed': 1218, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 84)

    def test_scenario_01219(self):
        config = {'services': 5, 'ticks': 3, 'traffic': 29, 'capacity': 8, 'seed': 1219, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 116)

    def test_scenario_01220(self):
        config = {'services': 6, 'ticks': 4, 'traffic': 30, 'capacity': 9, 'seed': 1220, 'policy': 'random', 'failure': 0.0, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 30)

    def test_scenario_01221(self):
        config = {'services': 7, 'ticks': 5, 'traffic': 31, 'capacity': 10, 'seed': 1221, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 62)

    def test_scenario_01222(self):
        config = {'services': 8, 'ticks': 6, 'traffic': 32, 'capacity': 11, 'seed': 1222, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 96)

    def test_scenario_01223(self):
        config = {'services': 9, 'ticks': 7, 'traffic': 33, 'capacity': 12, 'seed': 1223, 'policy': 'random', 'failure': 0.3, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 132)

    def test_scenario_01224(self):
        config = {'services': 2, 'ticks': 8, 'traffic': 34, 'capacity': 1, 'seed': 1224, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 34)

    def test_scenario_01225(self):
        config = {'services': 3, 'ticks': 2, 'traffic': 0, 'capacity': 2, 'seed': 1225, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_01226(self):
        config = {'services': 4, 'ticks': 3, 'traffic': 1, 'capacity': 3, 'seed': 1226, 'policy': 'random', 'failure': 0.1, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 3)

    def test_scenario_01227(self):
        config = {'services': 5, 'ticks': 4, 'traffic': 2, 'capacity': 4, 'seed': 1227, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 8)

    def test_scenario_01228(self):
        config = {'services': 6, 'ticks': 5, 'traffic': 3, 'capacity': 5, 'seed': 1228, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 3)

    def test_scenario_01229(self):
        config = {'services': 7, 'ticks': 6, 'traffic': 4, 'capacity': 6, 'seed': 1229, 'policy': 'random', 'failure': 0.4, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 8)

    def test_scenario_01230(self):
        config = {'services': 8, 'ticks': 7, 'traffic': 5, 'capacity': 7, 'seed': 1230, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 15)

    def test_scenario_01231(self):
        config = {'services': 9, 'ticks': 8, 'traffic': 6, 'capacity': 8, 'seed': 1231, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_01232(self):
        config = {'services': 2, 'ticks': 2, 'traffic': 7, 'capacity': 9, 'seed': 1232, 'policy': 'random', 'failure': 0.2, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 7)

    def test_scenario_01233(self):
        config = {'services': 3, 'ticks': 3, 'traffic': 8, 'capacity': 10, 'seed': 1233, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 16)

    def test_scenario_01234(self):
        config = {'services': 4, 'ticks': 4, 'traffic': 9, 'capacity': 11, 'seed': 1234, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 27)

    def test_scenario_01235(self):
        config = {'services': 5, 'ticks': 5, 'traffic': 10, 'capacity': 12, 'seed': 1235, 'policy': 'random', 'failure': 0.0, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 40)

    def test_scenario_01236(self):
        config = {'services': 6, 'ticks': 6, 'traffic': 11, 'capacity': 1, 'seed': 1236, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 11)

    def test_scenario_01237(self):
        config = {'services': 7, 'ticks': 7, 'traffic': 12, 'capacity': 2, 'seed': 1237, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_01238(self):
        config = {'services': 8, 'ticks': 8, 'traffic': 13, 'capacity': 3, 'seed': 1238, 'policy': 'random', 'failure': 0.3, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 39)

    def test_scenario_01239(self):
        config = {'services': 9, 'ticks': 2, 'traffic': 14, 'capacity': 4, 'seed': 1239, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 56)

    def test_scenario_01240(self):
        config = {'services': 2, 'ticks': 3, 'traffic': 15, 'capacity': 5, 'seed': 1240, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 15)

    def test_scenario_01241(self):
        config = {'services': 3, 'ticks': 4, 'traffic': 16, 'capacity': 6, 'seed': 1241, 'policy': 'random', 'failure': 0.1, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 32)

    def test_scenario_01242(self):
        config = {'services': 4, 'ticks': 5, 'traffic': 17, 'capacity': 7, 'seed': 1242, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 51)

    def test_scenario_01243(self):
        config = {'services': 5, 'ticks': 6, 'traffic': 18, 'capacity': 8, 'seed': 1243, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 72)

    def test_scenario_01244(self):
        config = {'services': 6, 'ticks': 7, 'traffic': 19, 'capacity': 9, 'seed': 1244, 'policy': 'random', 'failure': 0.4, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 19)

    def test_scenario_01245(self):
        config = {'services': 7, 'ticks': 8, 'traffic': 20, 'capacity': 10, 'seed': 1245, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 40)

    def test_scenario_01246(self):
        config = {'services': 8, 'ticks': 2, 'traffic': 21, 'capacity': 11, 'seed': 1246, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 63)

    def test_scenario_01247(self):
        config = {'services': 9, 'ticks': 3, 'traffic': 22, 'capacity': 12, 'seed': 1247, 'policy': 'random', 'failure': 0.2, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 88)

    def test_scenario_01248(self):
        config = {'services': 2, 'ticks': 4, 'traffic': 23, 'capacity': 1, 'seed': 1248, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 23)

    def test_scenario_01249(self):
        config = {'services': 3, 'ticks': 5, 'traffic': 24, 'capacity': 2, 'seed': 1249, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_01250(self):
        config = {'services': 4, 'ticks': 6, 'traffic': 25, 'capacity': 3, 'seed': 1250, 'policy': 'random', 'failure': 0.0, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 75)

    def test_scenario_01251(self):
        config = {'services': 5, 'ticks': 7, 'traffic': 26, 'capacity': 4, 'seed': 1251, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 104)

    def test_scenario_01252(self):
        config = {'services': 6, 'ticks': 8, 'traffic': 27, 'capacity': 5, 'seed': 1252, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 27)

    def test_scenario_01253(self):
        config = {'services': 7, 'ticks': 2, 'traffic': 28, 'capacity': 6, 'seed': 1253, 'policy': 'random', 'failure': 0.3, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 56)

    def test_scenario_01254(self):
        config = {'services': 8, 'ticks': 3, 'traffic': 29, 'capacity': 7, 'seed': 1254, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 87)

    def test_scenario_01255(self):
        config = {'services': 9, 'ticks': 4, 'traffic': 30, 'capacity': 8, 'seed': 1255, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 120)

    def test_scenario_01256(self):
        config = {'services': 2, 'ticks': 5, 'traffic': 31, 'capacity': 9, 'seed': 1256, 'policy': 'random', 'failure': 0.1, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 31)

    def test_scenario_01257(self):
        config = {'services': 3, 'ticks': 6, 'traffic': 32, 'capacity': 10, 'seed': 1257, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 64)

    def test_scenario_01258(self):
        config = {'services': 4, 'ticks': 7, 'traffic': 33, 'capacity': 11, 'seed': 1258, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 99)

    def test_scenario_01259(self):
        config = {'services': 5, 'ticks': 8, 'traffic': 34, 'capacity': 12, 'seed': 1259, 'policy': 'random', 'failure': 0.4, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 136)

    def test_scenario_01260(self):
        config = {'services': 6, 'ticks': 2, 'traffic': 0, 'capacity': 1, 'seed': 1260, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_01261(self):
        config = {'services': 7, 'ticks': 3, 'traffic': 1, 'capacity': 2, 'seed': 1261, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 2)

    def test_scenario_01262(self):
        config = {'services': 8, 'ticks': 4, 'traffic': 2, 'capacity': 3, 'seed': 1262, 'policy': 'random', 'failure': 0.2, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 6)

    def test_scenario_01263(self):
        config = {'services': 9, 'ticks': 5, 'traffic': 3, 'capacity': 4, 'seed': 1263, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_01264(self):
        config = {'services': 2, 'ticks': 6, 'traffic': 4, 'capacity': 5, 'seed': 1264, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 4)

    def test_scenario_01265(self):
        config = {'services': 3, 'ticks': 7, 'traffic': 5, 'capacity': 6, 'seed': 1265, 'policy': 'random', 'failure': 0.0, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 10)

    def test_scenario_01266(self):
        config = {'services': 4, 'ticks': 8, 'traffic': 6, 'capacity': 7, 'seed': 1266, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 18)

    def test_scenario_01267(self):
        config = {'services': 5, 'ticks': 2, 'traffic': 7, 'capacity': 8, 'seed': 1267, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 28)

    def test_scenario_01268(self):
        config = {'services': 6, 'ticks': 3, 'traffic': 8, 'capacity': 9, 'seed': 1268, 'policy': 'random', 'failure': 0.3, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 8)

    def test_scenario_01269(self):
        config = {'services': 7, 'ticks': 4, 'traffic': 9, 'capacity': 10, 'seed': 1269, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 18)

    def test_scenario_01270(self):
        config = {'services': 8, 'ticks': 5, 'traffic': 10, 'capacity': 11, 'seed': 1270, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 30)

    def test_scenario_01271(self):
        config = {'services': 9, 'ticks': 6, 'traffic': 11, 'capacity': 12, 'seed': 1271, 'policy': 'random', 'failure': 0.1, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 44)

    def test_scenario_01272(self):
        config = {'services': 2, 'ticks': 7, 'traffic': 12, 'capacity': 1, 'seed': 1272, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_01273(self):
        config = {'services': 3, 'ticks': 8, 'traffic': 13, 'capacity': 2, 'seed': 1273, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 26)

    def test_scenario_01274(self):
        config = {'services': 4, 'ticks': 2, 'traffic': 14, 'capacity': 3, 'seed': 1274, 'policy': 'random', 'failure': 0.4, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 42)

    def test_scenario_01275(self):
        config = {'services': 5, 'ticks': 3, 'traffic': 15, 'capacity': 4, 'seed': 1275, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 60)

    def test_scenario_01276(self):
        config = {'services': 6, 'ticks': 4, 'traffic': 16, 'capacity': 5, 'seed': 1276, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 16)

    def test_scenario_01277(self):
        config = {'services': 7, 'ticks': 5, 'traffic': 17, 'capacity': 6, 'seed': 1277, 'policy': 'random', 'failure': 0.2, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 34)

    def test_scenario_01278(self):
        config = {'services': 8, 'ticks': 6, 'traffic': 18, 'capacity': 7, 'seed': 1278, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 54)

    def test_scenario_01279(self):
        config = {'services': 9, 'ticks': 7, 'traffic': 19, 'capacity': 8, 'seed': 1279, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 76)

    def test_scenario_01280(self):
        config = {'services': 2, 'ticks': 8, 'traffic': 20, 'capacity': 9, 'seed': 1280, 'policy': 'random', 'failure': 0.0, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 20)

    def test_scenario_01281(self):
        config = {'services': 3, 'ticks': 2, 'traffic': 21, 'capacity': 10, 'seed': 1281, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 42)

    def test_scenario_01282(self):
        config = {'services': 4, 'ticks': 3, 'traffic': 22, 'capacity': 11, 'seed': 1282, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 66)

    def test_scenario_01283(self):
        config = {'services': 5, 'ticks': 4, 'traffic': 23, 'capacity': 12, 'seed': 1283, 'policy': 'random', 'failure': 0.3, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 92)

    def test_scenario_01284(self):
        config = {'services': 6, 'ticks': 5, 'traffic': 24, 'capacity': 1, 'seed': 1284, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_01285(self):
        config = {'services': 7, 'ticks': 6, 'traffic': 25, 'capacity': 2, 'seed': 1285, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 50)

    def test_scenario_01286(self):
        config = {'services': 8, 'ticks': 7, 'traffic': 26, 'capacity': 3, 'seed': 1286, 'policy': 'random', 'failure': 0.1, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 78)

    def test_scenario_01287(self):
        config = {'services': 9, 'ticks': 8, 'traffic': 27, 'capacity': 4, 'seed': 1287, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 108)

    def test_scenario_01288(self):
        config = {'services': 2, 'ticks': 2, 'traffic': 28, 'capacity': 5, 'seed': 1288, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 28)

    def test_scenario_01289(self):
        config = {'services': 3, 'ticks': 3, 'traffic': 29, 'capacity': 6, 'seed': 1289, 'policy': 'random', 'failure': 0.4, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 58)

    def test_scenario_01290(self):
        config = {'services': 4, 'ticks': 4, 'traffic': 30, 'capacity': 7, 'seed': 1290, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 90)

    def test_scenario_01291(self):
        config = {'services': 5, 'ticks': 5, 'traffic': 31, 'capacity': 8, 'seed': 1291, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 124)

    def test_scenario_01292(self):
        config = {'services': 6, 'ticks': 6, 'traffic': 32, 'capacity': 9, 'seed': 1292, 'policy': 'random', 'failure': 0.2, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 32)

    def test_scenario_01293(self):
        config = {'services': 7, 'ticks': 7, 'traffic': 33, 'capacity': 10, 'seed': 1293, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 66)

    def test_scenario_01294(self):
        config = {'services': 8, 'ticks': 8, 'traffic': 34, 'capacity': 11, 'seed': 1294, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 102)

    def test_scenario_01295(self):
        config = {'services': 9, 'ticks': 2, 'traffic': 0, 'capacity': 12, 'seed': 1295, 'policy': 'random', 'failure': 0.0, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_01296(self):
        config = {'services': 2, 'ticks': 3, 'traffic': 1, 'capacity': 1, 'seed': 1296, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 1)

    def test_scenario_01297(self):
        config = {'services': 3, 'ticks': 4, 'traffic': 2, 'capacity': 2, 'seed': 1297, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 4)

    def test_scenario_01298(self):
        config = {'services': 4, 'ticks': 5, 'traffic': 3, 'capacity': 3, 'seed': 1298, 'policy': 'random', 'failure': 0.3, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 9)

    def test_scenario_01299(self):
        config = {'services': 5, 'ticks': 6, 'traffic': 4, 'capacity': 4, 'seed': 1299, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 16)

    def test_scenario_01300(self):
        config = {'services': 6, 'ticks': 7, 'traffic': 5, 'capacity': 5, 'seed': 1300, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 5)

    def test_scenario_01301(self):
        config = {'services': 7, 'ticks': 8, 'traffic': 6, 'capacity': 6, 'seed': 1301, 'policy': 'random', 'failure': 0.1, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_01302(self):
        config = {'services': 8, 'ticks': 2, 'traffic': 7, 'capacity': 7, 'seed': 1302, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 21)

    def test_scenario_01303(self):
        config = {'services': 9, 'ticks': 3, 'traffic': 8, 'capacity': 8, 'seed': 1303, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 32)

    def test_scenario_01304(self):
        config = {'services': 2, 'ticks': 4, 'traffic': 9, 'capacity': 9, 'seed': 1304, 'policy': 'random', 'failure': 0.4, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 9)

    def test_scenario_01305(self):
        config = {'services': 3, 'ticks': 5, 'traffic': 10, 'capacity': 10, 'seed': 1305, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 20)

    def test_scenario_01306(self):
        config = {'services': 4, 'ticks': 6, 'traffic': 11, 'capacity': 11, 'seed': 1306, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 33)

    def test_scenario_01307(self):
        config = {'services': 5, 'ticks': 7, 'traffic': 12, 'capacity': 12, 'seed': 1307, 'policy': 'random', 'failure': 0.2, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_01308(self):
        config = {'services': 6, 'ticks': 8, 'traffic': 13, 'capacity': 1, 'seed': 1308, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 13)

    def test_scenario_01309(self):
        config = {'services': 7, 'ticks': 2, 'traffic': 14, 'capacity': 2, 'seed': 1309, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 28)

    def test_scenario_01310(self):
        config = {'services': 8, 'ticks': 3, 'traffic': 15, 'capacity': 3, 'seed': 1310, 'policy': 'random', 'failure': 0.0, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 45)

    def test_scenario_01311(self):
        config = {'services': 9, 'ticks': 4, 'traffic': 16, 'capacity': 4, 'seed': 1311, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 64)

    def test_scenario_01312(self):
        config = {'services': 2, 'ticks': 5, 'traffic': 17, 'capacity': 5, 'seed': 1312, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 17)

    def test_scenario_01313(self):
        config = {'services': 3, 'ticks': 6, 'traffic': 18, 'capacity': 6, 'seed': 1313, 'policy': 'random', 'failure': 0.3, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 36)

    def test_scenario_01314(self):
        config = {'services': 4, 'ticks': 7, 'traffic': 19, 'capacity': 7, 'seed': 1314, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 57)

    def test_scenario_01315(self):
        config = {'services': 5, 'ticks': 8, 'traffic': 20, 'capacity': 8, 'seed': 1315, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 80)

    def test_scenario_01316(self):
        config = {'services': 6, 'ticks': 2, 'traffic': 21, 'capacity': 9, 'seed': 1316, 'policy': 'random', 'failure': 0.1, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 21)

    def test_scenario_01317(self):
        config = {'services': 7, 'ticks': 3, 'traffic': 22, 'capacity': 10, 'seed': 1317, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 44)

    def test_scenario_01318(self):
        config = {'services': 8, 'ticks': 4, 'traffic': 23, 'capacity': 11, 'seed': 1318, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 69)

    def test_scenario_01319(self):
        config = {'services': 9, 'ticks': 5, 'traffic': 24, 'capacity': 12, 'seed': 1319, 'policy': 'random', 'failure': 0.4, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 96)

    def test_scenario_01320(self):
        config = {'services': 2, 'ticks': 6, 'traffic': 25, 'capacity': 1, 'seed': 1320, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 25)

    def test_scenario_01321(self):
        config = {'services': 3, 'ticks': 7, 'traffic': 26, 'capacity': 2, 'seed': 1321, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 52)

    def test_scenario_01322(self):
        config = {'services': 4, 'ticks': 8, 'traffic': 27, 'capacity': 3, 'seed': 1322, 'policy': 'random', 'failure': 0.2, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 81)

    def test_scenario_01323(self):
        config = {'services': 5, 'ticks': 2, 'traffic': 28, 'capacity': 4, 'seed': 1323, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 112)

    def test_scenario_01324(self):
        config = {'services': 6, 'ticks': 3, 'traffic': 29, 'capacity': 5, 'seed': 1324, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 29)

    def test_scenario_01325(self):
        config = {'services': 7, 'ticks': 4, 'traffic': 30, 'capacity': 6, 'seed': 1325, 'policy': 'random', 'failure': 0.0, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 60)

    def test_scenario_01326(self):
        config = {'services': 8, 'ticks': 5, 'traffic': 31, 'capacity': 7, 'seed': 1326, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 93)

    def test_scenario_01327(self):
        config = {'services': 9, 'ticks': 6, 'traffic': 32, 'capacity': 8, 'seed': 1327, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 128)

    def test_scenario_01328(self):
        config = {'services': 2, 'ticks': 7, 'traffic': 33, 'capacity': 9, 'seed': 1328, 'policy': 'random', 'failure': 0.3, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 33)

    def test_scenario_01329(self):
        config = {'services': 3, 'ticks': 8, 'traffic': 34, 'capacity': 10, 'seed': 1329, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 68)

    def test_scenario_01330(self):
        config = {'services': 4, 'ticks': 2, 'traffic': 0, 'capacity': 11, 'seed': 1330, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_01331(self):
        config = {'services': 5, 'ticks': 3, 'traffic': 1, 'capacity': 12, 'seed': 1331, 'policy': 'random', 'failure': 0.1, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 4)

    def test_scenario_01332(self):
        config = {'services': 6, 'ticks': 4, 'traffic': 2, 'capacity': 1, 'seed': 1332, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 2)

    def test_scenario_01333(self):
        config = {'services': 7, 'ticks': 5, 'traffic': 3, 'capacity': 2, 'seed': 1333, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 6)

    def test_scenario_01334(self):
        config = {'services': 8, 'ticks': 6, 'traffic': 4, 'capacity': 3, 'seed': 1334, 'policy': 'random', 'failure': 0.4, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 12)

    def test_scenario_01335(self):
        config = {'services': 9, 'ticks': 7, 'traffic': 5, 'capacity': 4, 'seed': 1335, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 20)

    def test_scenario_01336(self):
        config = {'services': 2, 'ticks': 8, 'traffic': 6, 'capacity': 5, 'seed': 1336, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 6)

    def test_scenario_01337(self):
        config = {'services': 3, 'ticks': 2, 'traffic': 7, 'capacity': 6, 'seed': 1337, 'policy': 'random', 'failure': 0.2, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 14)

    def test_scenario_01338(self):
        config = {'services': 4, 'ticks': 3, 'traffic': 8, 'capacity': 7, 'seed': 1338, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_01339(self):
        config = {'services': 5, 'ticks': 4, 'traffic': 9, 'capacity': 8, 'seed': 1339, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 36)

    def test_scenario_01340(self):
        config = {'services': 6, 'ticks': 5, 'traffic': 10, 'capacity': 9, 'seed': 1340, 'policy': 'random', 'failure': 0.0, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 10)

    def test_scenario_01341(self):
        config = {'services': 7, 'ticks': 6, 'traffic': 11, 'capacity': 10, 'seed': 1341, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 22)

    def test_scenario_01342(self):
        config = {'services': 8, 'ticks': 7, 'traffic': 12, 'capacity': 11, 'seed': 1342, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 36)

    def test_scenario_01343(self):
        config = {'services': 9, 'ticks': 8, 'traffic': 13, 'capacity': 12, 'seed': 1343, 'policy': 'random', 'failure': 0.3, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 52)

    def test_scenario_01344(self):
        config = {'services': 2, 'ticks': 2, 'traffic': 14, 'capacity': 1, 'seed': 1344, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 14)

    def test_scenario_01345(self):
        config = {'services': 3, 'ticks': 3, 'traffic': 15, 'capacity': 2, 'seed': 1345, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 30)

    def test_scenario_01346(self):
        config = {'services': 4, 'ticks': 4, 'traffic': 16, 'capacity': 3, 'seed': 1346, 'policy': 'random', 'failure': 0.1, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_01347(self):
        config = {'services': 5, 'ticks': 5, 'traffic': 17, 'capacity': 4, 'seed': 1347, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 68)

    def test_scenario_01348(self):
        config = {'services': 6, 'ticks': 6, 'traffic': 18, 'capacity': 5, 'seed': 1348, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 18)

    def test_scenario_01349(self):
        config = {'services': 7, 'ticks': 7, 'traffic': 19, 'capacity': 6, 'seed': 1349, 'policy': 'random', 'failure': 0.4, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 38)

    def test_scenario_01350(self):
        config = {'services': 8, 'ticks': 8, 'traffic': 20, 'capacity': 7, 'seed': 1350, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 60)

    def test_scenario_01351(self):
        config = {'services': 9, 'ticks': 2, 'traffic': 21, 'capacity': 8, 'seed': 1351, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 84)

    def test_scenario_01352(self):
        config = {'services': 2, 'ticks': 3, 'traffic': 22, 'capacity': 9, 'seed': 1352, 'policy': 'random', 'failure': 0.2, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 22)

    def test_scenario_01353(self):
        config = {'services': 3, 'ticks': 4, 'traffic': 23, 'capacity': 10, 'seed': 1353, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 46)

    def test_scenario_01354(self):
        config = {'services': 4, 'ticks': 5, 'traffic': 24, 'capacity': 11, 'seed': 1354, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 72)

    def test_scenario_01355(self):
        config = {'services': 5, 'ticks': 6, 'traffic': 25, 'capacity': 12, 'seed': 1355, 'policy': 'random', 'failure': 0.0, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 100)

    def test_scenario_01356(self):
        config = {'services': 6, 'ticks': 7, 'traffic': 26, 'capacity': 1, 'seed': 1356, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 26)

    def test_scenario_01357(self):
        config = {'services': 7, 'ticks': 8, 'traffic': 27, 'capacity': 2, 'seed': 1357, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 54)

    def test_scenario_01358(self):
        config = {'services': 8, 'ticks': 2, 'traffic': 28, 'capacity': 3, 'seed': 1358, 'policy': 'random', 'failure': 0.3, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 84)

    def test_scenario_01359(self):
        config = {'services': 9, 'ticks': 3, 'traffic': 29, 'capacity': 4, 'seed': 1359, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 116)

    def test_scenario_01360(self):
        config = {'services': 2, 'ticks': 4, 'traffic': 30, 'capacity': 5, 'seed': 1360, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 30)

    def test_scenario_01361(self):
        config = {'services': 3, 'ticks': 5, 'traffic': 31, 'capacity': 6, 'seed': 1361, 'policy': 'random', 'failure': 0.1, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 62)

    def test_scenario_01362(self):
        config = {'services': 4, 'ticks': 6, 'traffic': 32, 'capacity': 7, 'seed': 1362, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 96)

    def test_scenario_01363(self):
        config = {'services': 5, 'ticks': 7, 'traffic': 33, 'capacity': 8, 'seed': 1363, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 132)

    def test_scenario_01364(self):
        config = {'services': 6, 'ticks': 8, 'traffic': 34, 'capacity': 9, 'seed': 1364, 'policy': 'random', 'failure': 0.4, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 34)

    def test_scenario_01365(self):
        config = {'services': 7, 'ticks': 2, 'traffic': 0, 'capacity': 10, 'seed': 1365, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 0)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 0)
            self.assertLessEqual(row["attempts"], 0)

    def test_scenario_01366(self):
        config = {'services': 8, 'ticks': 3, 'traffic': 1, 'capacity': 11, 'seed': 1366, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 1)
            self.assertLessEqual(row["attempts"], 3)

    def test_scenario_01367(self):
        config = {'services': 9, 'ticks': 4, 'traffic': 2, 'capacity': 12, 'seed': 1367, 'policy': 'random', 'failure': 0.2, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 8)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 2)
            self.assertLessEqual(row["attempts"], 8)

    def test_scenario_01368(self):
        config = {'services': 2, 'ticks': 5, 'traffic': 3, 'capacity': 1, 'seed': 1368, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 15)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 3)
            self.assertLessEqual(row["attempts"], 3)

    def test_scenario_01369(self):
        config = {'services': 3, 'ticks': 6, 'traffic': 4, 'capacity': 2, 'seed': 1369, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 4)
            self.assertLessEqual(row["attempts"], 8)

    def test_scenario_01370(self):
        config = {'services': 4, 'ticks': 7, 'traffic': 5, 'capacity': 3, 'seed': 1370, 'policy': 'random', 'failure': 0.0, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 35)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 5)
            self.assertLessEqual(row["attempts"], 15)

    def test_scenario_01371(self):
        config = {'services': 5, 'ticks': 8, 'traffic': 6, 'capacity': 4, 'seed': 1371, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 48)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 6)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_01372(self):
        config = {'services': 6, 'ticks': 2, 'traffic': 7, 'capacity': 5, 'seed': 1372, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.0, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 14)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 7)
            self.assertLessEqual(row["attempts"], 7)

    def test_scenario_01373(self):
        config = {'services': 7, 'ticks': 3, 'traffic': 8, 'capacity': 6, 'seed': 1373, 'policy': 'random', 'failure': 0.3, 'recovery': 0.1, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 24)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 8)
            self.assertLessEqual(row["attempts"], 16)

    def test_scenario_01374(self):
        config = {'services': 8, 'ticks': 4, 'traffic': 9, 'capacity': 7, 'seed': 1374, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.2, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 36)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 9)
            self.assertLessEqual(row["attempts"], 27)

    def test_scenario_01375(self):
        config = {'services': 9, 'ticks': 5, 'traffic': 10, 'capacity': 8, 'seed': 1375, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.3, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 50)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 10)
            self.assertLessEqual(row["attempts"], 40)

    def test_scenario_01376(self):
        config = {'services': 2, 'ticks': 6, 'traffic': 11, 'capacity': 9, 'seed': 1376, 'policy': 'random', 'failure': 0.1, 'recovery': 0.4, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 11)
            self.assertLessEqual(row["attempts"], 11)

    def test_scenario_01377(self):
        config = {'services': 3, 'ticks': 7, 'traffic': 12, 'capacity': 10, 'seed': 1377, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.5, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 84)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 12)
            self.assertLessEqual(row["attempts"], 24)

    def test_scenario_01378(self):
        config = {'services': 4, 'ticks': 8, 'traffic': 13, 'capacity': 11, 'seed': 1378, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.6, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 104)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 13)
            self.assertLessEqual(row["attempts"], 39)

    def test_scenario_01379(self):
        config = {'services': 5, 'ticks': 2, 'traffic': 14, 'capacity': 12, 'seed': 1379, 'policy': 'random', 'failure': 0.4, 'recovery': 0.0, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 28)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 14)
            self.assertLessEqual(row["attempts"], 56)

    def test_scenario_01380(self):
        config = {'services': 6, 'ticks': 3, 'traffic': 15, 'capacity': 1, 'seed': 1380, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.1, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 45)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 15)
            self.assertLessEqual(row["attempts"], 15)

    def test_scenario_01381(self):
        config = {'services': 7, 'ticks': 4, 'traffic': 16, 'capacity': 2, 'seed': 1381, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.2, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 64)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 16)
            self.assertLessEqual(row["attempts"], 32)

    def test_scenario_01382(self):
        config = {'services': 8, 'ticks': 5, 'traffic': 17, 'capacity': 3, 'seed': 1382, 'policy': 'random', 'failure': 0.2, 'recovery': 0.3, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 85)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 17)
            self.assertLessEqual(row["attempts"], 51)

    def test_scenario_01383(self):
        config = {'services': 9, 'ticks': 6, 'traffic': 18, 'capacity': 4, 'seed': 1383, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.4, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 108)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 18)
            self.assertLessEqual(row["attempts"], 72)

    def test_scenario_01384(self):
        config = {'services': 2, 'ticks': 7, 'traffic': 19, 'capacity': 5, 'seed': 1384, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.5, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 133)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 19)
            self.assertLessEqual(row["attempts"], 19)

    def test_scenario_01385(self):
        config = {'services': 3, 'ticks': 8, 'traffic': 20, 'capacity': 6, 'seed': 1385, 'policy': 'random', 'failure': 0.0, 'recovery': 0.6, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 160)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 20)
            self.assertLessEqual(row["attempts"], 40)

    def test_scenario_01386(self):
        config = {'services': 4, 'ticks': 2, 'traffic': 21, 'capacity': 7, 'seed': 1386, 'policy': 'round-robin', 'failure': 0.1, 'recovery': 0.0, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 42)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 21)
            self.assertLessEqual(row["attempts"], 63)

    def test_scenario_01387(self):
        config = {'services': 5, 'ticks': 3, 'traffic': 22, 'capacity': 8, 'seed': 1387, 'policy': 'least-load', 'failure': 0.2, 'recovery': 0.1, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 66)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 22)
            self.assertLessEqual(row["attempts"], 88)

    def test_scenario_01388(self):
        config = {'services': 6, 'ticks': 4, 'traffic': 23, 'capacity': 9, 'seed': 1388, 'policy': 'random', 'failure': 0.3, 'recovery': 0.2, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 92)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 9 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 23)
            self.assertLessEqual(row["attempts"], 23)

    def test_scenario_01389(self):
        config = {'services': 7, 'ticks': 5, 'traffic': 24, 'capacity': 10, 'seed': 1389, 'policy': 'round-robin', 'failure': 0.4, 'recovery': 0.3, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 10 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 24)
            self.assertLessEqual(row["attempts"], 48)

    def test_scenario_01390(self):
        config = {'services': 8, 'ticks': 6, 'traffic': 25, 'capacity': 11, 'seed': 1390, 'policy': 'least-load', 'failure': 0.0, 'recovery': 0.4, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 150)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 11 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 25)
            self.assertLessEqual(row["attempts"], 75)

    def test_scenario_01391(self):
        config = {'services': 9, 'ticks': 7, 'traffic': 26, 'capacity': 12, 'seed': 1391, 'policy': 'random', 'failure': 0.1, 'recovery': 0.5, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 182)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 12 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 26)
            self.assertLessEqual(row["attempts"], 104)

    def test_scenario_01392(self):
        config = {'services': 2, 'ticks': 8, 'traffic': 27, 'capacity': 1, 'seed': 1392, 'policy': 'round-robin', 'failure': 0.2, 'recovery': 0.6, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 216)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 1 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 27)
            self.assertLessEqual(row["attempts"], 27)

    def test_scenario_01393(self):
        config = {'services': 3, 'ticks': 2, 'traffic': 28, 'capacity': 2, 'seed': 1393, 'policy': 'least-load', 'failure': 0.3, 'recovery': 0.0, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 56)
        self.assertEqual(len(result["timeline"]), 2)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 2 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 28)
            self.assertLessEqual(row["attempts"], 56)

    def test_scenario_01394(self):
        config = {'services': 4, 'ticks': 3, 'traffic': 29, 'capacity': 3, 'seed': 1394, 'policy': 'random', 'failure': 0.4, 'recovery': 0.1, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 87)
        self.assertEqual(len(result["timeline"]), 3)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 3 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 29)
            self.assertLessEqual(row["attempts"], 87)

    def test_scenario_01395(self):
        config = {'services': 5, 'ticks': 4, 'traffic': 30, 'capacity': 4, 'seed': 1395, 'policy': 'round-robin', 'failure': 0.0, 'recovery': 0.2, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 120)
        self.assertEqual(len(result["timeline"]), 4)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 4 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 30)
            self.assertLessEqual(row["attempts"], 120)

    def test_scenario_01396(self):
        config = {'services': 6, 'ticks': 5, 'traffic': 31, 'capacity': 5, 'seed': 1396, 'policy': 'least-load', 'failure': 0.1, 'recovery': 0.3, 'retries': 0}
        result = simulate(config)
        self.assertEqual(result["total"], 155)
        self.assertEqual(len(result["timeline"]), 5)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 5 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 31)
            self.assertLessEqual(row["attempts"], 31)

    def test_scenario_01397(self):
        config = {'services': 7, 'ticks': 6, 'traffic': 32, 'capacity': 6, 'seed': 1397, 'policy': 'random', 'failure': 0.2, 'recovery': 0.4, 'retries': 1}
        result = simulate(config)
        self.assertEqual(result["total"], 192)
        self.assertEqual(len(result["timeline"]), 6)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 6 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 32)
            self.assertLessEqual(row["attempts"], 64)

    def test_scenario_01398(self):
        config = {'services': 8, 'ticks': 7, 'traffic': 33, 'capacity': 7, 'seed': 1398, 'policy': 'round-robin', 'failure': 0.3, 'recovery': 0.5, 'retries': 2}
        result = simulate(config)
        self.assertEqual(result["total"], 231)
        self.assertEqual(len(result["timeline"]), 7)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 7 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 33)
            self.assertLessEqual(row["attempts"], 99)

    def test_scenario_01399(self):
        config = {'services': 9, 'ticks': 8, 'traffic': 34, 'capacity': 8, 'seed': 1399, 'policy': 'least-load', 'failure': 0.4, 'recovery': 0.6, 'retries': 3}
        result = simulate(config)
        self.assertEqual(result["total"], 272)
        self.assertEqual(len(result["timeline"]), 8)
        self.assertEqual(result["success"] + result["failed"], result["total"])
        for row in result["timeline"]:
            self.assertEqual(sum(row["loads"]), row["success"])
            self.assertTrue(all(0 <= x <= 8 for x in row["loads"]))
            self.assertEqual(row["success"] + row["failed"], 34)
            self.assertLessEqual(row["attempts"], 136)
