#!/usr/bin/env python3
import sys
from itertools import accumulate
import math

INF = float("inf")


class Bit:
    def __init__(self, n):
        self.size = n
        self.tree = [0] * (n + 1)

    def sum(self, i):
        s = 0
        while i > 0:
            s += self.tree[i]
            i -= i & -i
        return s

    def add(self, i, x):
        while i <= self.size:
            self.tree[i] += x
            i += i & -i


def ordered(a):
    "順序通りの数を求める"
    d = {av: i+1 for i, av in enumerate(sorted(a))}
    b = Bit(len(a))
    ans = 0
    for i, av in enumerate(a):
        b.add(d[av], 1)
        ans += b.sum(d[av])
    return ans


def solve(N: int, a: "List[int]"):

    # print(N)
    # print(*a)
    # print("")
    cand = sorted(a)
    # 2分探索
    left = 0
    right = len(a)
    counter = 0
    left = 0
    right = len(a)
    counter = 0
    total_subsequences = N * (N + 1) // 2
    target_count = (total_subsequences + 1) // 2

    while left < right:
        mid = (left + right) // 2
        transformed = [1 if num >= cand[mid] else -1 for num in a]
        prefix_sums = [0] * (N + 1)
        for i in range(1, N + 1):
            prefix_sums[i] = prefix_sums[i - 1] + transformed[i - 1]

        sorted_sums = sorted(prefix_sums)
        rank = {v: i + 1 for i, v in enumerate(sorted(sorted_sums))}
        bit = Bit(len(rank))
        count = 0
        for s in reversed(prefix_sums):
            count += bit.sum(rank[s])
            bit.add(rank[s], 1)

        if count >= target_count:
            left = mid + 1
        else:
            right = mid
    print(cand[left])
    return


def main():

    def iterate_tokens():
        for line in sys.stdin:
            for word in line.split():
                yield word
    tokens = iterate_tokens()
    N = int(next(tokens))  # type: int
    a = [int(next(tokens)) for _ in range(N)]  # type: "List[int]"
    solve(N, a)


if __name__ == '__main__':
    main()


# BITでやればいいって、びびっときました

# あるxに対して、数列bの各要素を置き換える。
# 要素がx以上なら+1へ。そうでないなら-1へ。
# そうしてできた数列をaとする。
# aの連続部分列 a[l, r] (1<=l<=r<=N)のうち、
# 要素の総和が0以上のものはいくつか

# あるxに対して、数列bの各要素を置き換える。
# 要素がx以上なら+1へ。そうでないなら-1へ。
# そうしてできた数列をaとする。
# aの先頭から要素iまでの累積和からなる数列をSとする
# (l, r) (1<=l<=r<=N)のうち、S[l]<=S[r]を満たすものの数が、
# math.ceil(((N+1)*N/2)/2)よりも大きいものの中で最大のx
