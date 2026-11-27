from collections import defaultdict, Counter
from itertools import product, groupby, count, permutations, combinations
from math import pi, sqrt
from collections import deque
from bisect import bisect, bisect_left, bisect_right
from string import ascii_lowercase
from functools import lru_cache
import sys
sys.setrecursionlimit(10000)
INF = float("inf")
YES, Yes, yes, NO, No, no = "YES", "Yes", "yes", "NO", "No", "no"
dy4, dx4 = [0, 1, 0, -1], [1, 0, -1, 0]
dy8, dx8 = [0, -1, 0, 1, 1, -1, -1, 1], [1, 0, -1, 0, 1, 1, -1, -1]


def inside(y, x, H, W):
    return 0 <= y < H and 0 <= x < W


def ceil(a, b):
    return (a + b - 1) // b


# aとbの最大公約数
def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)


# aとbの最小公倍数
def lcm(a, b):
    g = gcd(a, b)
    return a / g * b

class BisectWrapper:
    from typing import List
    from bisect import bisect, bisect_left, bisect_right

    def __init__(self):
        pass

    # aにxが存在するか
    @staticmethod
    def exist(a: List, x: int):
        i = bisect_left(a, x)
        if i != len(a) and a[i] == x:
            return True
        return False

    # xのindex(なければ-1)
    @staticmethod
    def index(a: List, x: int):
        i = bisect_left(a, x)
        if i != len(a) and a[i] == x:
            return i
        return -1

    # y < xのようなyの中でもっとも右のindex
    @staticmethod
    def index_lt(a: List, x: int):
        i = bisect_left(a, x)
        if i:
            return i - 1
        return -1

    # y < xのようなyの個数
    @staticmethod
    def num_lt(a: List, x: int):
        return bisect_left(a, x)

    # y <= xのようなyの中でもっとも右のindex
    @staticmethod
    def index_lte(a: List, x: int):
        i = bisect_right(a, x)
        if i:
            return i - 1
        return -1

    # y < xのようなyの個数
    @staticmethod
    def num_lte(a: List, x: int):
        return bisect_right(a, x)

    # y > xのようなyの中でもっとも左のindex
    @staticmethod
    def index_gt(a: List, x: int):
        i = bisect_right(a, x)
        if i != len(a):
            return i
        return -1

    # y > xのようなyの個数
    @staticmethod
    def num_gt(a: List, x: int):
        return len(a) - bisect_right(a, x)

    # y >= xのようなyの中でもっとも左のindex
    @staticmethod
    def index_gte(a: List, x: int):
        i = bisect_left(a, x)
        if i != len(a):
            return i
        return -1

    # y >= xのようなyの個数
    @staticmethod
    def num_gte(a: List, x: int):
        return len(a) - bisect_left(a, x)


def main():
    A, B, Q = map(int, input().split())
    S = list(sorted([int(input()) for _ in range(A)]))
    T = list(sorted([int(input()) for _ in range(B)]))

    for _ in range(Q):
        x = int(input())

        s_l = BisectWrapper.index_lte(S, x)
        s_r = BisectWrapper.index_gte(S, x)

        t_l = BisectWrapper.index_lte(T, x)
        t_r = BisectWrapper.index_gte(T, x)

        ans = INF
        # Consider all combinations of nearby shrines and temples
        for shrine in [s_l, s_r]:
            if shrine == -1:
                continue
            for temple in [t_l, t_r]:
                if temple == -1:
                    continue
                # Case 1: visit shrine first, then temple
                d1 = abs(S[shrine] - x) + abs(T[temple] - S[shrine])
                # Case 2: visit temple first, then shrine
                d2 = abs(T[temple] - x) + abs(S[shrine] - T[temple])
                ans = min(ans, d1, d2)

        # If there are no shrines or temples to one side, we must go to the other side first
        # For example, if s_l is -1, we must go to s_r first
        if s_l == -1 and t_l == -1:
            # Only option: go to the rightmost shrine and then the rightmost temple (or vice versa)
            d1 = abs(S[s_r] - x) + abs(T[t_r] - S[s_r])
            d2 = abs(T[t_r] - x) + abs(S[s_r] - T[t_r])
            ans = min(ans, d1, d2)
        elif s_l == -1:
            # No shrines to the left, must go to a shrine on the right first
            # Then choose the best temple (left or right of the shrine)
            shrine = s_r
            # Temple to the left of shrine (if exists)
            if t_l != -1:
                d1 = abs(S[shrine] - x) + abs(T[t_l] - S[shrine])
                d2 = abs(T[t_l] - x) + abs(S[shrine] - T[t_l])
                ans = min(ans, d1, d2)
            # Temple to the right of shrine (if exists)
            if t_r != -1:
                d1 = abs(S[shrine] - x) + abs(T[t_r] - S[shrine])
                d2 = abs(T[t_r] - x) + abs(S[shrine] - T[t_r])
                ans = min(ans, d1, d2)
        elif t_l == -1:
            # No temples to the left, must go to a temple on the right first
            temple = t_r
            # Shrine to the left of temple (if exists)
            if s_l != -1:
                d1 = abs(S[s_l] - x) + abs(T[temple] - S[s_l])
                d2 = abs(T[temple] - x) + abs(S[s_l] - T[temple])
                ans = min(ans, d1, d2)
            # Shrine to the right of temple (if exists)
            if s_r != -1:
                d1 = abs(S[s_r] - x) + abs(T[temple] - S[s_r])
                d2 = abs(T[temple] - x) + abs(S[s_r] - T[temple])
                ans = min(ans, d1, d2)
        elif s_r == -1 and t_r == -1:
            # Only option: go to the leftmost shrine and then the leftmost temple (or vice versa)
            d1 = abs(S[s_l] - x) + abs(T[t_l] - S[s_l])
            d2 = abs(T[t_l] - x) + abs(S[s_l] - T[t_l])
            ans = min(ans, d1, d2)
        elif s_r == -1:
            # No shrines to the right, must go to a shrine on the left first
            shrine = s_l
            # Temple to the left of shrine (if exists)
            if t_l != -1:
                d1 = abs(S[shrine] - x) + abs(T[t_l] - S[shrine])
                d2 = abs(T[t_l] - x) + abs(S[shrine] - T[t_l])
                ans = min(ans, d1, d2)
            # Temple to the right of shrine (if exists)
            if t_r != -1:
                d1 = abs(S[shrine] - x) + abs(T[t_r] - S[shrine])
                d2 = abs(T[t_r] - x) + abs(S[shrine] - T[t_r])
                ans = min(ans, d1, d2)
        elif t_r == -1:
            # No temples to the right, must go to a temple on the left first
            temple = t_l
            # Shrine to the left of temple (if exists)
            if s_l != -1:
                d1 = abs(S[s_l] - x) + abs(T[temple] - S[s_l])
                d2 = abs(T[temple] - x) + abs(S[s_l] - T[temple])
                ans = min(ans, d1, d2)
            # Shrine to the right of temple (if exists)
            if s_r != -1:
                d1 = abs(S[s_r] - x) + abs(T[temple] - S[s_r])
                d2 = abs(T[temple] - x) + abs(S[s_r] - T[temple])
                ans = min(ans, d1, d2)
            
        print(ans)


if __name__ == '__main__':
    main()
