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
    while update:
        update = False
        paths = []
        visited = set()
        for u in range(1, N+1):
            if u in visited:
                continue
            for v in g[u]:
                if v not in visited and u != v:
                    # Try to find a path from u to v using BFS
                    queue = deque([(u, [u])])
                    visited_local = {u}
                    found = False
                    while queue and not found:
                        node, path = queue.popleft()
                        if node == v:
                            # Found a path from u to v
                            for node_in_path in path:
                                visited.add(node_in_path)
                            paths.append(path)
                            found = True
                            update = True
                            break
                        for neighbor in g[node]:
                            if neighbor not in visited_local and neighbor not in visited:
                                visited_local.add(neighbor)
                                queue.append((neighbor, path + [neighbor]))
                    if found:
                        break
        ans = len(paths)

    return ans


def main():
    N, M = read_int_n()
    AB = [read_int_n() for _ in range(M)]
    print(slv(N, M, AB))


if __name__ == '__main__':
    main()
