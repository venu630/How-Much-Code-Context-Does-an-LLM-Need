# -*- coding: utf-8 -*-
import bisect
import heapq
import math
import random
import sys
from collections import Counter, defaultdict, deque
from decimal import ROUND_CEILING, ROUND_HALF_UP, Decimal
from functools import lru_cache, reduce
from itertools import combinations, combinations_with_replacement, product, permutations
from operator import add, mul, sub

sys.setrecursionlimit(100000)
input = sys.stdin.readline
INF = 2**62-1

def read_int():
    return int(input())


def read_int_n():
    return list(map(int, input().split()))


def read_float():
    return float(input())


def read_float_n():
    return list(map(float, input().split()))


def read_str():
    return input().strip()


def read_str_n():
    return list(map(str, input().split()))


def error_print(*args):
    print(*args, file=sys.stderr)


def mt(f):
    import time

    def wrap(*args, **kwargs):
        s = time.time()
        ret = f(*args, **kwargs)
        e = time.time()

        error_print(e - s, 'sec')
        return ret

    return wrap


@mt
def slv(N, M, AB):
    ans = 0
    g = defaultdict(set)
    for a, b in AB:
        g[a].add(b)
        g[b].add(a)

    def f(vs):
        if len(vs) == 4:
            return set([(vs[0], vs[-1])])
        u = vs[-1]
        ans = set()
        for v in g[u]:
            if v not in vs:
                vs.append(v)
                ans |= f(vs)
                vs.pop()
        return ans



    update = True
    ans = 0
    import bisect
    import heapq
    import math
    import random
    import sys
    from collections import Counter, defaultdict, deque
    from decimal import ROUND_CEILING, ROUND_HALF_UP, Decimal
    from functools import lru_cache, reduce
    from itertools import combinations, combinations_with_replacement, product, permutations
    from operator import add, mul, sub

    sys.setrecursionlimit(100000)
    input = sys.stdin.readline
    INF = 2**62-1

    def read_int():
        return int(input())


    def read_int_n():
        return list(map(int, input().split()))


    def read_float():
        return float(input())


    def read_float_n():
        return list(map(float, input().split()))


    def read_str():
        return input().strip()


    def read_str_n():
        return list(map(str, input().split()))


    def error_print(*args):
        print(*args, file=sys.stderr)


    def mt(f):
        import time

        def wrap(*args, **kwargs):
            s = time.time()
            ret = f(*args, **kwargs)
            e = time.time()

            error_print(e - s, 'sec')
            return ret

        return wrap


    @mt
    def slv(N, M, AB):
        ans = 0
        g = defaultdict(set)
        for a, b in AB:
            g[a].add(b)
            g[b].add(a)




















        total = 0
        processed = set()

        for u in range(1, N+1):
            distance1 = g[u]
            distance2 = set()
            for a in distance1:
                distance2.update(g[a] - {u})
            distance3 = set()
            for b in distance2:
                for v in g[b]:
                    if v != u and v not in distance1 and v not in distance2:
                        distance3.add(v)
            total += len(distance3)

        ans = total // 2
        return ans


    def main():
        N, M = read_int_n()
        AB = [read_int_n() for _ in range(M)]
        print(slv(N, M, AB))


    if __name__ == '__main__':
        main()

    return ans


def main():
    N, M = read_int_n()
    AB = [read_int_n() for _ in range(M)]
    print(slv(N, M, AB))


if __name__ == '__main__':
    main()
