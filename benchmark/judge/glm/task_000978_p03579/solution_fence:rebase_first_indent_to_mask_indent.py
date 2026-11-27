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

        # We need to find all pairs (u, v) such that the shortest path between u and v is exactly 3, and there's no edge between them.
        # The maximum possible edges is the count of such pairs.

        # To optimize, we can for each node u, find all nodes at distance 3, then check if the edge (u, v) exists.
        # However, BFS for each node is O(N^2) in worst case, which is not feasible for N=1e5.
        # So we need a smarter approach.

        # The key observation is that the graph is connected. The maximum number of edges in a graph is N(N-1)/2.
        # The answer is (N(N-1)/2 - M) minus the number of pairs at distance 1 or 2 (since those edges already exist or would be added in steps).
        # But this is not directly helpful.

        # Alternative approach: For each node u, the nodes at distance 3 are those reachable via a path u -> a -> b -> v, where u, a, b, v are distinct.
        # So for each u, we can look for all a adjacent to u, then for each a, look for b adjacent to a (b != u), then for each b, look for v adjacent to b (v != a and v != u).
        # Then, the pair (u, v) is a candidate if there's no edge between u and v.

        # However, this is O(M * average degree^2), which could be O(M * D^2). For sparse graphs (D is small), this is acceptable.
        # For dense graphs, D could be up to N, leading to O(M*N^2) time, which is not feasible.

        # So we need to find a way to limit the number of such checks.

        # Another observation: The answer is the number of pairs (u, v) with distance exactly 3, minus the number of such pairs that already have an edge.
        # But since the graph is connected and initially has no multiple edges, the number of such pairs with existing edges is zero.
        # So the answer is simply the number of pairs (u, v) with distance exactly 3.

        # But how to compute this efficiently?

        # We can use BFS for each node, but only up to depth 3. For each node u, during BFS, we can mark nodes at distance 1, 2, and 3.
        # Then, the number of nodes at distance 3 is the count for u.
        # Summing this over all u and dividing by 2 (since each pair is counted twice) gives the total number of such pairs.

        # However, BFS for each node is O(N*(N+M)), which is O(N^2) for dense graphs. Not feasible for N=1e5.

        # So we need a different approach.

        # Let's think about the graph's properties. The maximum number of edges is N(N-1)/2. The initial edges are M.
        # The answer is the number of pairs (u, v) with distance 3.

        # For a tree, the number of pairs at distance 3 can be computed by considering all paths of length 3.
        # For a general graph, it's more complicated.

        # Another idea: For each node u, the number of nodes at distance 3 is the number of nodes v such that there exists a path u-a-b-v, and no shorter path exists.
        # So for each u, we can find all nodes at distance 3 by:
        # 1. Find all neighbors of u (distance 1).
        # 2. For each neighbor a, find all neighbors of a except u (distance 2).
        # 3. For each such b, find all neighbors of b except a (distance 3).
        # Then, the nodes v in step 3 that are not in the distance 1 or 2 sets of u are the nodes at distance 3.

        # So for each u, we can:
        # - Collect all nodes at distance 1 (g[u]).
        # - Collect all nodes at distance 2: for each a in g[u], collect g[a] - {u}.
        # - Collect all nodes at distance 3: for each b in distance 2, collect g[b] - {a} (where a is the node in distance 1 leading to b).
        # Then, the nodes at distance 3 are those in the third set that are not in the first or second sets.

        # This approach is O(M * D^2), where D is the average degree. For sparse graphs, this is acceptable.

        # So the plan is:
        # For each u in 1..N:
        #   distance1 = g[u]
        #   distance2 = set()
        #   for a in distance1:
        #       distance2.update(g[a] - {u})
        #   distance3 = set()
        #   for b in distance2:
        #       for v in g[b]:
        #           if v != u and v not in distance1 and v not in distance2:
        #               distance3.add(v)
        #   ans += len(distance3)
        # But this counts each pair (u, v) and (v, u), so the total is ans / 2.

        # However, this approach may be too slow for large N and M if the graph is dense.
        # But given the constraints, we need to try.

        # Let's proceed with this approach and see if it passes the sample cases.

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
