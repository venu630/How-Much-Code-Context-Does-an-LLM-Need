import os
import sys

import numpy as np
from scipy.misc import comb

if os.getenv("LOCAL"):
    sys.stdin = open("_in.txt", "r")

sys.setrecursionlimit(10 ** 9)
INF = float("inf")
IINF = 10 ** 18
# MOD = 10 ** 9 + 7
MOD = 998244353


def get_factorials(max, mod=None):
    """
    階乗 0!, 1!, 2!, ..., max!
    :param int max:
    :param int mod:
    :return:
    """
    ret = [1]
    n = 1
    if mod:
        for i in range(1, max + 1):
            n *= i
            n %= mod
            ret.append(n)
    else:
        for i in range(1, max + 1):
            n *= i
            ret.append(n)
    return ret


def mod_invs(max, mod):
    """
    逆元のリスト 0 から max まで
    :param int max:
    :param int mod:
    """
    invs = [1] * (max + 1)
    for x in range(2, max + 1):
        invs[x] = (-(mod // x) * invs[mod % x]) % mod
    return invs


def factorial_invs(max, mod):
    """
    階乗 0!, 1!, 2!, ..., max! の逆元
    :param int max:
    :param int mod:
    """
    ret = []
    r = 1
    for inv in mod_invs(max, mod):
        r = r * inv % mod
        ret.append(r)
    return ret


class Combination:
    def __init__(self, max, mod):
        """
        :param int max:
        :param int mod: 3 以上の素数であること
        """
        self._factorials = get_factorials(max, mod)
        self._finvs = factorial_invs(max, mod)
        self._mod = mod

    def ncr(self, n, r):
        """
        :param int n:
        :param int r:
        :rtype: int
        """
        if n < r:
            return 0
        return self._factorials[n] * self._finvs[r] % self._mod * self._finvs[n - r] % self._mod


S = list(map(int, list(sys.stdin.readline().rstrip())))
N = len(S)

# dp[i][c]: i まで決めた、使えるけど使ってない青が j 個余ってるパターン数
dp = np.zeros((N + 1, N + 10), dtype=int)
dp[0][0] = 1

for i in range(N):
    if S[i] == 2:
        # 青を使う
        dp[i + 1][1:] += dp[i][:-1]
        # 赤を使う
        dp[i + 1][2:i + 2] += dp[i][:i]
    if S[i] == 1:
        # 青を使う
        dp[i + 1] += dp[i]
        # 赤を使う
        dp[i + 1][1:] += dp[i][:-1]
    if S[i] == 0:
        # 青を使う
        dp[i + 1][:-1] += dp[i][1:]
        # 赤を使う
        dp[i + 1] += dp[i]
    dp[i + 1] %= MOD

comb = Combination(max=N, mod=MOD)
ans = 0
for c, cnt in enumerate(dp[-1]):
    # N から c 個選ぶ
    ans += comb.ncr(N, c) * cnt
    ans %= MOD
    # print(N, c, cnt)

print(ans)
