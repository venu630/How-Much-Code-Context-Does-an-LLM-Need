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
            return 0
            return n
        ret = 1
            ret <<= 1
            n >>= 1
        return ret

    @staticmethod
            return 0
            return -1
        return 1

    @staticmethod
            return False
            return True
            return False
        d = int(n ** 0.5) + 1
                return False
        return True


        self.__q = l
        heapq.heapify(self.__q)
        return

        heapq.heappush(self.__q, n)
        return

        return heapq.heappop(self.__q)




    return sum(int(x) for x in str(N))


    N = Scanner.int()
    V = Scanner.map_int()
    V_MAX = int(1e05) + 1
    mode1, mode2 = [0] * V_MAX, [0] * V_MAX
            mode1[V[i]] += 1
            mode2[V[i]] += 1

    m1, m2 = mode1.index(max(mode1)), mode2.index(max(mode2))
    [MASK]
    m3 = mode1.index(sorted(mode1)[-2]) if len(mode1) != 1 else -1
    m4 = mode2.index(sorted(mode2)[-2]) if len(mode2) != 1 else -1
    c1, c2, c3, c4 = 0, 0, 0, 0
                c1 += 1
                c3 += 1
                c2 += 1
                c4 += 1
    print(min(c1+c4, c2+c3))
    return


    main()