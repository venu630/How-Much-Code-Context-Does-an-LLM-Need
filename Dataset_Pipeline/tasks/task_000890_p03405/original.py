#!/usr/bin/env python3

import array
import heapq


class UnionFind():
    def __init__(self, size):
        self.table = [-1] * size

    def find(self, x):
        while 0 <= self.table[x]:
            x = self.table[x]
        return x

    def unite(self, x, y):
        rx = self.find(x)
        ry = self.find(y)
        if rx != ry:
            dx = -self.table[rx]
            dy = -self.table[ry]
            if dx != dy:
                if dx < dy:
                    self.table[rx] = ry
                else:
                    self.table[ry] = rx
            else:
                self.table[rx] -= 1
                self.table[ry] = rx
        return


M = 10 ** 9 + 7
INF = 2 ** 31 - 1


def prim(n, adj_list, e):
    pred = [-1] * n
    weights = [INF] * n

    w1, u0, u1 = e

    weights[u0] = 0
    pred[u1] = u0
    weights[u1] = 0

    pq = [(weights[v], v) for v in range(n)]
    heapq.heapify(pq)

    in_pq = array.array('B', (True for _ in range(n)))
    in_pq[u0] = in_pq[u1] = False
    for u in [u0, u1]:
        for v, w in adj_list[u]:
            if in_pq[v]:
                if w < weights[v]:
                    pred[v] = u
                    weights[v] = w
                    heapq.heappush(pq, (w, v))
                    in_pq[v] = True

    while pq:
        _, u = heapq.heappop(pq)
        in_pq[u] = False
        for v, w in adj_list[u]:
            if in_pq[v]:
                if w < weights[v]:
                    pred[v] = u
                    weights[v] = w
                    heapq.heappush(pq, (w, v))
                    in_pq[v] = True

    return sum(weights) + w1


def solve(n, m, x, edges, adj_list):
#    uf = UnionFind(m)
#    used = array.array('B', (False for _ in range(m)))

#    edges.sort()

    s = 0
    t = 0
    for (i, e) in enumerate(edges):
        y = prim(n, adj_list, e)
        if y < x:
            s += 1
        elif y == x:
            t += 1


    pow2 = array.array('I', (0 for _ in range(m + 1)))

    if t == 0:
        return 0
    else:
        r = 1
        for i in range(max(t, m - s - t + 1) + 1):
            pow2[i] = r
            r *= 2
            r %= M
        if s == 0:
            ans = (pow2[t] - 2) * pow2[m - t]
        else:
            ans = (pow2[t] - 1) * pow2[m - s - t + 1]
        return ans % M


def main():
    n, m = input().split()
    n = int(n)
    m = int(m)
    x = input()
    x = int(x)
    edges = []
    adj_list = [[] for _ in range(n)]
    for _ in range(m):
        u, v, w = input().split()
        u = int(u) - 1
        v = int(v) - 1
        w = int(w)
        edges.append((w, u, v))
        adj_list[u].append((v, w))
        adj_list[v].append((u, w))


    print(solve(n, m, x, edges, adj_list))


if __name__ == '__main__':
    main()

