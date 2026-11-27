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
    color = [-1] * (N + 1)
    comp = {}  # node -> component representative
    uf = list(range(N + 1))
    rank = [0] * (N + 1)
    is_bipartite = [True] * (N + 1)
    part = [[0, 0] for _ in range(N + 1)]  # count of each color in component

    def find(x):
        while uf[x] != x:
            uf[x] = uf[uf[x]]
            x = uf[x]
        return x

    color[1] = 0
    queue = deque([1])
    part[1][0] = 1

    # BFS to color and find components
    visited = [False] * (N + 1)
    for start in range(1, N + 1):
        if visited[start]:
            continue
        color[start] = 0
        queue = deque([start])
        visited[start] = True
        while queue:
            u = queue.popleft()
            r = find(u)
            part[r][color[u]] += 1
            for v in g[u]:
                if not visited[v]:
                    visited[v] = True
                    color[v] = 1 - color[u]
                    if find(v) != find(u):
                        uf[find(v)] = find(u)
                    queue.append(v)
                else:
                    if color[v] == color[u]:
                        is_bipartite[find(u)] = False

    for r in range(1, N + 1):
        if find(r) == r:
            p, q = part[r]
            if is_bipartite[r]:
                ans += p * q - (p * q)  # already counted in M? No...

    return ans


def main():
    N, M = read_int_n()
    AB = [read_int_n() for _ in range(M)]
    print(slv(N, M, AB))


if __name__ == '__main__':
    main()
