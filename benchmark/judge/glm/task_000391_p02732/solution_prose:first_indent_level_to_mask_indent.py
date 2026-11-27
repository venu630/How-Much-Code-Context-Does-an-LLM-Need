import sys
sys.setrecursionlimit(4100000)

import math

import logging

logging.basicConfig(level=logging.DEBUG)

logger = logging.getLogger(__name__)

from collections import Counter


def resolve():
    # S = [x for x in sys.stdin.readline().split()][0]  # 文字列 一つ
    N = [int(x) for x in sys.stdin.readline().split()][0]  # int 一つ
    # N, D = [int(x) for x in sys.stdin.readline().split()]  # 複数int
    a_list = [int(x) for x in sys.stdin.readline().split()]  # 複数int

    # grid = [list(sys.stdin.readline().split()[0]) for _ in range(N)]  # 文字列grid
    # v_list = [int(sys.stdin.readline().split()[0]) for _ in range(N)]
    # grid = [[int(x) for x in sys.stdin.readline().split()]
    #         for _ in range(N)]  # int grid

    logger.debug('{}'.format([]))

    def cmb(n, r, mod):
        if (r < 0 or r > n):
            return 0
        r = min(r, n - r)
        return g1[n] * g2[r] * g2[n - r] % mod

    mod = 10**12 + 7  #出力の制限
    g1 = [1, 1]  # 元テーブル
    g2 = [1, 1]  #逆元テーブル
    inverse = [0, 1]  #逆元テーブル計算用テーブル

    for i in range(2, N + 1):
        g1.append((g1[-1] * i) % mod)
        inverse.append((-inverse[mod % i] * (mod // i)) % mod)
        g2.append((g2[-1] * inverse[-1]) % mod)

    counts = Counter(a_list)

    d = dict()
    total = 0
    for key in counts:
        cnt = counts[key]
        total += cnt * (cnt - 1) // 2

    ans = [0] * N
    for i in range(N):
        cnt = counts[a_list[i]]
        # The total ways without the k-th ball is:
        # total - (ways that include the k-th ball) 
        # But note: when we remove the k-th ball, the count for a_list[i] becomes cnt-1.
        # So the new total is total - (cnt-1) - (cnt-2) ??? 
        # Actually, the total ways for the entire set is T = sum_{x} C(count_x, 2)
        # When we remove the k-th ball with value v, the new total is:
        # T - C(count_v, 2) + C(count_v - 1, 2)
        # = T - (count_v*(count_v-1)//2) + ((count_v-1)*(count_v-2)//2)
        # = T - ( (count_v^2 - count_v) - (count_v^2 - 3*count_v + 2) ) / 2
        # = T - (2*count_v - 2) / 2
        # = T - (count_v - 1)
        # So, ans[i] = total - (counts[a_list[i]] - 1)
        ans[i] = total - (cnt - 1)

    for num in ans:
        print(num)


if __name__ == "__main__":
    resolve()

# AtCoder Unit Test で自動生成できる, 最後のunittest.main は消す
# python -m unittest template/template.py で実行できる
# pypy3 -m unittest template/template.py で実行できる

import sys
from io import StringIO
import unittest


class TestClass(unittest.TestCase):
    def assertIO(self, input, output):
        stdout, stdin = sys.stdout, sys.stdin
        sys.stdout, sys.stdin = StringIO(), StringIO(input)
        resolve()
        sys.stdout.seek(0)
        out = sys.stdout.read()[:-1]
        sys.stdout, sys.stdin = stdout, stdin
        self.assertEqual(out, output)

    def test_入力例_1(self):
        input = """5
1 1 2 1 2"""
        output = """2
2
3
2
3"""
        self.assertIO(input, output)

    def test_入力例_2(self):
        input = """4
1 2 3 4"""
        output = """0
0
0
0"""
        self.assertIO(input, output)

    def test_入力例_3(self):
        input = """5
3 3 3 3 3"""
        output = """6
6
6
6
6"""
        self.assertIO(input, output)

    def test_入力例_4(self):
        input = """8
1 2 1 4 2 1 4 1"""
        output = """5
7
5
7
7
5
7
5"""
        self.assertIO(input, output)
