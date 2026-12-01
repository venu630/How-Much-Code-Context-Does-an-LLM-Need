# -*- coding: utf-8 -*-
import sys
import math
import os
import itertools
import string
import heapq
import _collections
from collections import Counter
from collections import defaultdict
from functools import lru_cache
import bisect
import re
import queue


class Scanner():
    @staticmethod
    def int():
        return int(sys.stdin.readline().rstrip())

    @staticmethod
    def string():
        return sys.stdin.readline().rstrip()

    @staticmethod
    def map_int():
        return [int(x) for x in Scanner.string().split()]

    @staticmethod
    def string_list(n):
        return [input() for i in range(n)]

    @staticmethod
    def int_list_list(n):
        return [Scanner.map_int() for i in range(n)]

    @staticmethod
    def int_cols_list(n):
        return [int(input()) for i in range(n)]


class Math():
    @staticmethod
    def gcd(a, b):
        if b == 0:
            return a
        return Math.gcd(b, a % b)

    @staticmethod
    def lcm(a, b):
        return (a * b) // Math.gcd(a, b)

    @staticmethod
    def roundUp(a, b):
        return -(-a // b)

    @staticmethod
    def toUpperMultiple(a, x):
        return Math.roundUp(a, x) * x

    @staticmethod
    def toLowerMultiple(a, x):
        return (a // x) * x

    @staticmethod
    def nearPow2(n):
        if n <= 0:
            return 0
        if n & (n - 1) == 0:
            return n
        ret = 1
        while(n > 0):
            ret <<= 1
            n >>= 1
        return ret

    @staticmethod
    def sign(n):
        if n == 0:
            return 0
        if n < 0:
            return -1
        return 1

    @staticmethod
    def isPrime(n):
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        d = int(n ** 0.5) + 1
        for i in range(3, d + 1, 2):
            if n % i == 0:
                return False
        return True


class PriorityQueue:
    def __init__(self, l=[]):
        self.__q = l
        heapq.heapify(self.__q)
        return

    def push(self, n):
        heapq.heappush(self.__q, n)
        return

    def pop(self):
        return heapq.heappop(self.__q)


MOD = int(1e09) + 7
INF = int(1e15)


def calc(N):
    return sum(int(x) for x in str(N))


def main():
    # sys.stdin = open("sample.txt")
    N, K = Scanner.map_int()
    # Count numbers in [1, N] with remainder r when divided by K
    count = [0] * K
    for r in range(K):
        # First number with remainder r is r (if r > 0) or K (if r == 0)
        # But since we want positive integers, for r=0, numbers are K, 2K, ...
        # For r>0, numbers are r, r+K, r+2K, ...
        if r == 0:
            # Numbers: K, 2K, 3K, ... <= N
            count[r] = N // K
        else:
            # Numbers: r, r+K, r+2K, ... <= N
            if r > N:
                count[r] = 0
            else:
                count[r] = (N - r) // K + 1

    ans = 0
    # For condition: a+b ≡ 0 (mod K), b+c ≡ 0 (mod K), c+a ≡ 0 (mod K)
    # From a+b ≡ 0 and b+c ≡ 0, we get a ≡ c (mod K)
    # From a+b ≡ 0 and c+a ≡ 0, we get b ≡ c (mod K)
    # So a ≡ b ≡ c (mod K), and then a+b ≡ 2a ≡ 0 (mod K)
    # So we need 2a ≡ 0 (mod K), i.e., a ≡ 0 (mod K/gcd(2,K))
    
    # Alternatively, we can derive: 
    # a ≡ -b (mod K)
    # b ≡ -c (mod K)
    # c ≡ -a (mod K)
    # So a ≡ -b ≡ c (mod K), and c ≡ -a (mod K) => a ≡ -a (mod K) => 2a ≡ 0 (mod K)
    # So a must satisfy 2a ≡ 0 (mod K), similarly for b and c.
    
    # Let's find all residues r such that 2r ≡ 0 (mod K)
    # This means K | 2r, so r must be a multiple of K / gcd(2, K)
    # Specifically, r = 0, K/gcd(2,K), 2K/gcd(2,K), ... < K
    
    g = math.gcd(2, K)
    step = K // g
    
    for r in range(0, K, step):
        # For residue r, we need a ≡ r (mod K), b ≡ r (mod K), c ≡ r (mod K)
        # Check: a+b ≡ 2r ≡ 0 (mod K) since 2r is multiple of K by construction
        ans += count[r] ** 3
    
    print(ans)
    return


if __name__ == "__main__":
    main()
