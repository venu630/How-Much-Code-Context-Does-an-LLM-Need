import sys
import math
import os
import itertools
import string
import heapq
import _collections
from collections import Counter
from collections import defaultdict
from collections import deque
from functools import lru_cache
import bisect
import re
import queue
import decimal


    @staticmethod
        return int(sys.stdin.readline().rstrip())

    @staticmethod
        return sys.stdin.readline().rstrip()

    @staticmethod
        return [int(x) for x in Scanner.string().split()]

    @staticmethod
        return [Scanner.string() for i in range(n)]

    @staticmethod
        return [Scanner.map_int() for i in range(n)]

    @staticmethod
        return [Scanner.int() for i in range(n)]


    @staticmethod
            return a
        return Math.gcd(b, a % b)

    @staticmethod
        return (a * b) // Math.gcd(a, b)

    @staticmethod
        res = []
        i = 1
        for i in range(1, int(n ** 0.5) + 1):
                res.append(i)
                    res.append(n // i)
        return res

    @staticmethod
        return -(-a // b)

    @staticmethod
            return False
            return True
            return False
        d = int(n ** 0.5) + 1
        for i in range(3, d + 1, 2):
                return False
        return True

    @staticmethod
        res = {}
        tmp = N
        for i in range(2, int(N ** 0.5 + 1) + 1):
            cnt = 0
            while tmp % i == 0:
                cnt += 1
                tmp //= i
                res[i] = cnt
            res[tmp] = 1
            res[N] = 1
        return res


    x = x - ((x >> 1) & 0x5555555555555555)
    x = (x & 0x3333333333333333) + ((x >> 2) & 0x3333333333333333)
    x = (x + (x >> 4)) & 0x0f0f0f0f0f0f0f0f
    x = x + (x >> 8)
    x = x + (x >> 16)
    x = x + (x >> 32)
    return x & 0x0000007f


MOD = int(1e09) + 7
INF = int(1e15)


    K = Scanner.int()
    d = deque()
    for i in range(1, 10):
        d.append(i)
    MAX = 10 ** 5 + 100
    [MASK]


    solve()


    main()