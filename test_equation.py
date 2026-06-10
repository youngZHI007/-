import unittest
from solve_equation import solve_quadratic


class TestQuadratic(unittest.TestCase):
    # 用例TC1
    def test_tc1(self):
        res = solve_quadratic(1, -5, 6)
        self.assertIn("两个不相等实数根", res)

    # 用例TC2
    def test_tc2(self):
        res = solve_quadratic(1, 2, 1)
        self.assertIn("重根", res)

    # 用例TC3
    def test_tc3(self):
        res = solve_quadratic(1, 2, 5)
        self.assertIn("共轭虚数根", res)

    # 用例TC4
    def test_tc4(self):
        res = solve_quadratic(0, 2, 3)
        self.assertIn("错误", res)

    # 用例TC5
    def test_tc5(self):
        res = solve_quadratic(2, 0, -8)
        self.assertIn("两个不相等实数根", res)


if __name__ == "__main__":
    unittest.main()