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
    vis = [False] * (N + 1)
    for s in range(1, N + 1):
        if vis[s]:
            continue
        q = deque([s])
        vis[s] = True
        comp = [s]
        while q:
            v = q.popleft()
            for to in g[v]:
                if not vis[to]:
                    vis[to] = True
                    q.append(to)
                    comp.append(to)

        if len(comp) <= 1:
            continue

        # Build a spanning tree of the component
        parent = {s: 0}
        order = [s]
        q = deque([s])
        while q:
            v = q.popleft()
            for to in g[v]:
                if to not in parent:
                    parent[to] = v
                    order.append(to)
                    q.append(to)

        tree = defaultdict(list)
        for v in order[1:]:
            p = parent[v]
            tree[p].append(v)
            tree[v].append(p)

        # Count pairs at distance exactly 3 in the tree.
        # Since the graph is connected and we only need the maximum number of
        # edges that can be added, this is equivalent to counting all unordered
        # pairs of vertices at distance 3 in the current graph.
        cnt = 0
        for u in comp:
            dist = {u: 0}
            dq = deque([u])
            while dq:
                v = dq.popleft()
                if dist[v] == 3:
                    continue
                for to in tree[v]:
                    if to not in dist:
                        dist[to] = dist[v] + 1
                        dq.append(to)
            for v, d in dist.items():
                if d == 3 and u < v and v not in g[u]:
                    cnt += 1
        ans += cnt

    return ans


def main():
    N, M = read_int_n()
    AB = [read_int_n() for _ in range(M)]
    print(slv(N, M, AB))


if __name__ == '__main__':
    main()
