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


    @staticmethod
        return int(sys.stdin.readline().rstrip())

    @staticmethod
        return sys.stdin.readline().rstrip()

    @staticmethod
        return [int(x) for x in Scanner.string().split()]

    @staticmethod
        return [input() for i in range(n)]

    @staticmethod
        return [Scanner.map_int() for i in range(n)]

    @staticmethod
        return [int(input()) for i in range(n)]


    @staticmethod
        if b == 0:
            return a
        return Math.gcd(b, a % b)

    @staticmethod
        return (a * b) // Math.gcd(a, b)

    @staticmethod
        return -(-a // b)

    @staticmethod
        return Math.roundUp(a, x) * x

    @staticmethod
        return (a // x) * x

    @staticmethod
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
        if n == 0:
            return 0
        if n < 0:
            return -1
        return 1

    @staticmethod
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


        self.__q = l
        heapq.heapify(self.__q)
        return

        heapq.heappush(self.__q, n)
        return

        return heapq.heappop(self.__q)


MOD = int(1e09) + 7
INF = int(1e15)


    return sum(int(x) for x in str(N))


    # sys.stdin = open("sample.txt")
    N, K = Scanner.map_int()
    [MASK]
    return


if __name__ == "__main__":
    main()