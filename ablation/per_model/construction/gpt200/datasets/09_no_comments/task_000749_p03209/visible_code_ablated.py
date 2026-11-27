import sys
from io import StringIO
import unittest
import os

sys.setrecursionlimit(999999999)

burger_cnt_list = []
patty_cnt_list = []


def rec(n, x) -> int:
    global burger_cnt_list
    global patty_cnt_list
    ans = 0

    x -= 1
    if x <= 0:
        return ans

    [MASK]

    if x <= 0:
        return ans

    x -= 1
    ans += 1

    if x <= 0:
        return ans

    if n == 0:
        x == 0
        ans += 1
    elif burger_cnt_list[n - 1] <= x:
        ans += patty_cnt_list[n - 1]
        x -= burger_cnt_list[n - 1]
    else:
        ans += rec(n - 1, x)

    x -= 1
    if x <= 0:
        return ans

    return ans


def resolve():
    global burger_cnt_list
    global patty_cnt_list



    n, x = map(int, input().split())

    burger_cnt_list.append(1)
    patty_cnt_list.append(1)
    for i in range(1, 51, 1):
        burger_cnt_list.append(3 + burger_cnt_list[i - 1] * 2)
        patty_cnt_list.append(1 + patty_cnt_list[i - 1] * 2)

    print(rec(n, x))


class TestClass(unittest.TestCase):
    def assertIO(self, assert_input, output):
        stdout, sat_in = sys.stdout, sys.stdin
        sys.stdout, sys.stdin = StringIO(), StringIO(assert_input)
        resolve()
        sys.stdout.seek(0)
        out = sys.stdout.read()[:-1]
        sys.stdout, sys.stdin = stdout, sat_in
        self.assertEqual(out, output)

    def test_input_1(self):
        test_input = """2 7"""
        output = """4"""
        self.assertIO(test_input, output)

    def test_input_2(self):
        test_input = """1 1"""
        output = """0"""
        self.assertIO(test_input, output)

    def test_input_3(self):
        test_input = """50 4321098765432109"""
        output = """2160549382716056"""
        self.assertIO(test_input, output)

    def tes_t_1original_1(self):
        test_input = """データ"""
        output = """データ"""
        self.assertIO(test_input, output)


if __name__ == "__main__":
    if os.environ.get("USERNAME") is None:
        resolve()

    else:
        unittest.main()