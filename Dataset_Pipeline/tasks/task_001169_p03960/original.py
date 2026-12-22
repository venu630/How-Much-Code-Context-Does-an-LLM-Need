import itertools
import os
import sys

import numpy as np

if os.getenv("LOCAL"):
    sys.stdin = open("_in.txt", "r")

sys.setrecursionlimit(10 ** 9)
INF = float("inf")
IINF = 10 ** 18
MOD = 10 ** 9 + 7
# MOD = 998244353

H, W = list(map(int, sys.stdin.buffer.readline().split()))
C = [list(map(ord, sys.stdin.buffer.readline().decode().rstrip())) for _ in range(H)]
C = np.array(C, dtype='int').T


# @debug
def solve(left_w):
    # 隣り合う2個の最小コストが分かれば、いい感じに沈めていけばそれらの和を全体のコストにできる
    # left_w と left_w + 1 の列の最小コストを求めます
    s1 = C[left_w]
    s2 = C[left_w + 1]

    cum1 = []  # cum1[i]: s1 が i 沈んでる
    cum2 = []  # cum2[i]: s2 が i 沈んでる
    for h in range(H + 1):
        cum = [0]
        s = 0
        for c1, c2 in zip(s1, s2[h:]):
            s += c1 == c2
            cum.append(s)
        cum1.append(cum)
        cum = [0]
        s = 0
        for c1, c2 in zip(s1[h:], s2):
            s += c1 == c2
            cum.append(s)
        cum2.append(cum)

    # cums[i]:  s1 が i 沈んでる
    # cums[-i]: s2 が i 沈んでる
    cums = cum1 + cum2[1:][::-1]

    # costs[i][j]: s1 を i 回、s2 を j 回沈めている状態の次のコスト
    costs = [[0] * (H + 1) for _ in range(H + 1)]
    for i, j in itertools.product(range(H + 1), range(H + 1)):
        cum = cums[i - j]
        costs[i][j] = cum[~min(i, j)]

    # dp[i][j]: s1をi回、s2をj回沈めたときのコストの最小値
    dp = [[INF] * (H + 1) for _ in range(H + 1)]
    dp[0][0] = 0
    for i, j in itertools.product(range(H + 1), range(H + 1)):
        if i + 1 <= H:
            # i を沈める
            dp[i + 1][j] = min(dp[i + 1][j], dp[i][j] + costs[i][j])
        if j + 1 <= H:
            # j を沈める
            dp[i][j + 1] = min(dp[i][j + 1], dp[i][j] + costs[i][j])
    return dp[H][H]


hs = np.arange(H + 1, dtype=int)


def solve_np(left_w):
    s1 = C[left_w]
    s2 = C[left_w + 1]

    # cums[i]:  s1 が i 沈んでる
    # cums[-i]: s2 が i 沈んでる
    cums = np.zeros((H * 2 + 1, H + 1), dtype=int)
    cums[0, 1:] = (s1 == s2).cumsum()
    for h in range(1, H):
        cums[h][h + 1:] = (s1[:-h] == s2[h:]).cumsum()
        cums[-h][h + 1:] = (s1[h:] == s2[:-h]).cumsum()

    # costs[i][j]: s1 を i 回、s2 を j 回沈めている状態の次のコスト
    costs = cums[np.subtract.outer(hs, hs), ~np.minimum.outer(hs, hs)]

    # dp[i][j]: s1をi回、s2をj回沈めたときのコストの最小値
    dp = np.full((H + 2, H + 2), 100, dtype=int)
    dp[0][0] = 0
    for i in range(H * 2):
        idx = hs[max(0, i - H):i + 1]
        dp[idx, idx[::-1] + 1] = np.minimum(
            dp[idx, idx[::-1] + 1],
            dp[idx, idx[::-1]] + costs[idx, idx[::-1]]
        )
        dp[idx + 1, idx[::-1]] = np.minimum(
            dp[idx + 1, idx[::-1]],
            dp[idx, idx[::-1]] + costs[idx, idx[::-1]]
        )
        # print(i, idx)
        # print(dp)
    return dp[H][H]


ans = 0
for w in range(W - 1):
    # ans += solve(w)
    ans += solve_np(w)
print(ans)
