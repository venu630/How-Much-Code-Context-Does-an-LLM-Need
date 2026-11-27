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
from decimal import *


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
    def divisor(n):
        res = []
        i = 1
        for i in range(1, int(n ** 0.5) + 1):
            if n % i == 0:
                res.append(i)
                if i != n // i:
                    res.append(n // i)
        return res

    @staticmethod
    def round_up(a, b):
        return -(-a // b)

    @staticmethod
    def is_prime(n):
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


def pop_count(x):
    x = x - ((x >> 1) & 0x5555555555555555)
    x = (x & 0x3333333333333333) + ((x >> 2) & 0x3333333333333333)
    x = (x + (x >> 4)) & 0x0f0f0f0f0f0f0f0f
    x = x + (x >> 8)
    x = x + (x >> 16)
    x = x + (x >> 32)
    return x & 0x0000007f


MOD = int(1e09) + 7
INF = int(1e15)


def solve():
    N = Scanner.int()
    A = Scanner.map_int()
    B = Scanner.map_int()
    C = Scanner.map_int()
    A.sort()
    B.sort()
    C.sort()
    ans = 0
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
    from decimal import *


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
        def divisor(n):
            res = []
            i = 1
            for i in range(1, int(n ** 0.5) + 1):
                if n % i == 0:
                    res.append(i)
                    if i != n // i:
                        res.append(n // i)
            return res

        @staticmethod
        def round_up(a, b):
            return -(-a // b)

        @staticmethod
        def is_prime(n):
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


    def pop_count(x):
        x = x - ((x >> 1) & 0x5555555555555555)
        x = (x & 0x3333333333333333) + ((x >> 2) & 0x3333333333333333)
        x = (x + (x >> 4)) & 0x0f0f0f0f0f0f0f0f
        x = x + (x >> 8)
        x = x + (x >> 16)
        x = x + (x >> 32)
        return x & 0x0000007f


    MOD = int(1e09) + 7
    INF = int(1e15)


    def solve():
        N = Scanner.int()
        A = Scanner.map_int()
        B = Scanner.map_int()
        C = Scanner.map_int()
        A.sort()
        B.sort()
        C.sort()
        ans = 0
        # Precompute for each B[j], the number of A[i] < B[j] and C[k] > B[j]
        # For each B[j], find the count in A (left part) and C (right part)
        # Then multiply and add to ans
        for b in B:
            # Number of elements in A less than b
            a_count = bisect.bisect_left(A, b)
            # Number of elements in C greater than b
            c_count = len(C) - bisect.bisect_right(C, b)
            ans += a_count * c_count
        print(ans)


    def main():
        # sys.stdin = open("sample.txt")
        solve()


    if __name__ == "__main__":
        main()
    print(ans)


def main():
    # sys.stdin = open("sample.txt")
    solve()


if __name__ == "__main__":
    main()
