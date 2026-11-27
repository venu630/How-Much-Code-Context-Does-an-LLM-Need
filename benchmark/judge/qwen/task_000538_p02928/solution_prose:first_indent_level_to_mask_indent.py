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
    A = Scanner.map_int()
    ans = 0
    # Calculate inversion count within one copy of A
    inv_single = 0
    for i in range(N):
        for j in range(i + 1, N):
            if A[i] > A[j]:
                inv_single += 1
    
    # Calculate for each element, how many elements to its right in the same copy are smaller
    # This will help compute inversions between different copies
    smaller_count = [0] * N
    for i in range(N):
        for j in range(i + 1, N):
            if A[j] < A[i]:
                smaller_count[i] += 1
    
    # Total inversions = inversions within same copy * K + inversions across different copies
    # For inversions across copies: consider copy p and copy q where p < q
    # In copy p at position i and copy q at position j: A[i] > A[j] contributes
    # For each element A[i] in an earlier copy, it forms inversions with all elements A[j] in later copies where A[j] < A[i]
    # Number of later copies = (K - 1) + (K - 2) + ... + 0 = K*(K-1)//2
    # For each element A[i], it contributes smaller_count[i] * (K*(K-1)//2) inversions across copies
    
    cross_copy_inversions = 0
    for i in range(N):
        cross_copy_inversions = (cross_copy_inversions + smaller_count[i]) % MOD
    
    # Multiply by number of copy pairs: K*(K-1)//2
    cross_copy_inversions = cross_copy_inversions * (K * (K - 1) // 2) % MOD
    
    # Within-copy inversions: each copy contributes inv_single, total K copies
    within_copy_inversions = inv_single * K % MOD
    
    ans = (within_copy_inversions + cross_copy_inversions) % MOD
    print(ans)
    return


if __name__ == "__main__":
    main()
