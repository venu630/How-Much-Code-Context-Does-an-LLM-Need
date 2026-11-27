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
    while left < right:
        mid = (left + right + 1) // 2
        x = cand[mid]
        # Transform array: +1 if a[i] >= x, else -1
        b = [1 if ai >= x else -1 for ai in a]
        # Compute prefix sums
        prefix = [0]
        for bi in b:
            prefix.append(prefix[-1] + bi)
        # Count number of pairs (l, r) with l < r and prefix[l] <= prefix[r]
        # Use BIT to count inversions-like
        sorted_prefix = sorted(set(prefix))
        comp = {v: i+1 for i, v in enumerate(sorted_prefix)}
        bit = Bit(len(sorted_prefix))
        count = 0
        for p in prefix:
            idx = comp[p]
            count += bit.sum(idx)
            bit.add(idx, 1)
        # Total number of subarrays is N*(N+1)//2
        total = N * (N + 1) // 2
        # We want median of m, which is the ceil(total/2)-th smallest element in m
        # So we need count of subarrays with median >= x to be at least ceil(total/2)
        # count = number of subarrays with median >= x
        # Because: subarray has median >= x iff at least half of its elements are >= x
        # Which is equivalent to sum of transformed array >= 0
        needed = (total + 1) // 2
        if count >= needed:
            left = mid
        else:
            right = mid - 1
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
