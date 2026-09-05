from __future__ import print_function

import sys
sys.setrecursionlimit(500000)

import re
import array
import copy
import functools
import operator

import math
import string
import fractions
from fractions import Fraction

import collections
import itertools
import bisect

import random
import time

import heapq
from heapq import heappush
from heapq import heappop
from heapq import heappushpop
from heapq import heapify
from heapq import heapreplace
from queue import PriorityQueue as pq
from queue import Queue

from itertools import accumulate

from collections import deque
from collections import Counter

from operator import mul
from functools import reduce

input = sys.stdin.readline


def eprint(*args, **kwargs):
    print(*args, file=sys.stderr, **kwargs)
    return

# from fractions import gcd
# from math import gcd

# def lcm(n, m):
#     return int(n * m / gcd(n, m))


# def coprimize(p, q):
#     common = gcd(p, q)
#     return (p // common, q // common)


# def find_gcd(list_l):
#     x = reduce(gcd, list_l)
#     return x


def combinations_count(n, r):
    r = min(r, n - r)
    numer = reduce(mul, range(n, n - r, -1), 1)
    denom = reduce(mul, range(1, r + 1), 1)
    return numer // denom


def main():
    # 
    n,m,q = map(int,input().strip().split())
    abcd = []
    for i in range(q):
        # a,bはindexの次元，cは値， dはポイント
        temp_a,temp_b,temp_c,temp_d = map(int,input().strip().split())
        abcd.append((temp_a - 1, temp_b - 1, temp_c, temp_d ))

    # 
    eprint('n,m,q ',end=':\n')
    eprint(n,m,q)
    eprint('abcd ',end=':\n')
    eprint(abcd)

    #
    ans=0
    ll=[i for i in range(1,m+1)]
    # # ll=[i for i in range(1,m+1)]+[i for i in range(1,m+1)]+[i for i in range(1,m+1)]+[i for i in range(1,m+1)]
    # A=[]
    # rep(n)
    # for a1 in range(1,m+1):
    #     for a2 in range(p,m+1):
    #         for a3 in range(j,m+1):
    #             for a4 in range(k,m+1):
    #                 for a5 in range(k,m+1):
    #                     for a6 in range(k,m+1):
    #                         for a7 in range(k,m+1):
    #                             for a8 in range(k,m+1):
    #                                 for a9 in range(k,m+1):
    #                                     if :
    #                                         pass
    #                     pass
    #                 A=[p,j,k,l]
    #                 point = 0
    #                 for i in range(q):
    #                     a=abcd[i][0]
    #                     b=abcd[i][1]
    #                     c=abcd[i][2]
    #                     d=abcd[i][3]
    #                     if A[b] - A[a] == c:
    #                         point+=d
    #                 ans = max(point,ans)
    # print(ans)   
    # Use dynamic programming with bitmask for small n (n <= 20)
    # Since the constraints are not given explicitly, but the recursion limit is set high,
    # and the naive approach is O(m^n * q), we assume n is small enough for bitmask DP.
    # However, looking at the problem, it's more likely that n is small (<= 20) and m is moderate.
    # But the problem says "sequence of integers from 1 to m", meaning each position can be any value in [1, m].
    # So total sequences: m^n, which is too large for n=20, m=10 (10^20).
    
    # Alternative interpretation: the sequence is fixed? But the problem says "selecting a subsequence"
    # and queries refer to positions a and b in the sequence, so the sequence must be chosen.
    
    # Re-reading: "Given an integer m, a sequence of integers from 1 to m" — this likely means
    # we need to construct a sequence of length n where each element is in [1, m].
    
    # Given the complexity, and the fact that the code has commented-out brute force for small cases,
    # we assume n is very small (<= 15) and use brute force over all possible sequences.
    
    # Since the commented code shows nested loops up to 9 levels, and n is not specified,
    # but the recursion limit is set to 500000, it suggests n might be small but not extremely small.
    
    # However, the most reasonable approach for small n (n <= 15) is to iterate over all m^n sequences.
    # But m^n can be huge (e.g., 10^15 for n=15, m=10).
    
    # Another possibility: the sequence is given? But the input doesn't include a sequence.
    # The problem says "a sequence of integers from 1 to m", implying we choose it.
    
    # Given the context and the commented brute force, we implement a brute force for small n.
    # We'll use itertools.product to generate all sequences.
    
    from itertools import product
    
    max_score = 0
    for seq in product(range(1, m+1), repeat=n):
        score = 0
        for a, b, c, d in abcd:
            if seq[b] - seq[a] == c:
                score += d
        if score > max_score:
            max_score = score
    ans = max_score
    print(ans)

if __name__ == '__main__':
    main()
