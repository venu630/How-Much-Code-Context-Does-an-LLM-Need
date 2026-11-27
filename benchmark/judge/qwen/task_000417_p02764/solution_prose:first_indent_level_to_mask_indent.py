#!usr/bin/env python3
from collections import defaultdict,deque
from heapq import heappush, heappop
from itertools import permutations
import sys
import math
import bisect
def LI(): return [int(x) for x in sys.stdin.readline().split()]
def I(): return int(sys.stdin.readline())
def LS():return [list(x) for x in sys.stdin.readline().split()]
def S():
    res = list(sys.stdin.readline())
    if res[-1] == "\n":
        return res[:-1]
    return res
def IR(n):
    return [I() for i in range(n)]
def LIR(n):
    return [LI() for i in range(n)]
def SR(n):
    return [S() for i in range(n)]
def LSR(n):
    return [LS() for i in range(n)]

sys.setrecursionlimit(1000000)
mod = 1000000007

def solve():
    def d(i,j):
        return ((p[i][0]-p[j][0])**2+(p[i][1]-p[j][1])**2)**0.5

    def check(i,j,t):
        ri = t/p[i][2]
        rj = t/p[j][2]
        dij = d(i,j)
        if dij <= ri+rj or dij <= abs(ri-rj):
            return 1
        else:
            return 0

    def bit_count(n):
          return bin(n).count("1")

    def MaximumIndependentSet(n,v):
        mid = n>>1
        k = mid
        l = 1<<k
        f = [1]*l #sが独立集合であるかどうか (i < mid)
        for i in range(mid):
          for j in range(i+1,mid):
              if v[i][j]:
                  f[(1<<i)|(1<<j)] = 0
        for s in range(l):
          if not f[s]:
              for i in range(k):
                  ns = s|(1<<i)
                  f[ns] = 0

        dp = [bit_count(s) if f[s] else 0 for s in range(l)] #独立集合の要素数 (i < mid)

        k_ = n-mid
        l_ = 1<<k_
        f_ = [1]*l_ #sが独立集合であるかどうか (i >= mid)
        for i in range(mid,n):
          x = i-mid
          for j in range(i+1,n):
              if v[i][j]:
                  y = j-mid
                  f_[(1<<x)|(1<<y)] = 0
        for s in range(l_):
          if not f_[s]:
              for i in range(k_):
                  ns = s|(1<<i)
                  f_[ns] = 0

        dp_ = [bit_count(s) if f_[s] else 0 for s in range(l_)] #部分集合の独立集合の要素数の最大値 (i >= mid)
        for s in range(l_):
          for i in range(k_):
              ns = s|(1<<i)
              if dp_[ns] < dp_[s]:
                  dp_[ns] = dp_[s]

        se = [l_-1]*l #sの頂点と辺で結ばれていない要素数最大の集合U
        for i in range(k):
          s = 1<<i
          for j in range(mid,n):
              if v[i][j]:
                  se[s] ^= (1<<(j-mid))
        for s in range(l):
          for i in range(k):
              bi = 1<<i
              if s&bi:continue
              se[s|bi] = se[s]&se[bi]

        res = 0
        for s in range(l):
          res = max(res, dp[s]+dp_[se[s]])
        return res

    n,k = LI()
    p = LIR(n)
    l = 0
    r = 1000000
    while r - l > 1e-8:
        mid = (l + r) / 2
        # Build graph: connect i and j if they can be ready within 'mid' time simultaneously
        # i.e., c_i * dist(i, heat) <= mid AND c_j * dist(j, heat) <= mid for some heat location
        # This is equivalent to: the two circles (centered at p[i] with radius mid/c[i], and at p[j] with radius mid/c[j]) intersect
        # So we create a graph where edge (i,j) exists if circles i and j intersect (or one contains the other)
        v = [[0]*n for _ in range(n)]
        for i in range(n):
            for j in range(i+1, n):
                if not check(i, j, mid):
                    v[i][j] = 1
                    v[j][i] = 1
        
        # Maximum clique in the complement graph = Maximum set of meats that can be ready simultaneously within 'mid' time
        # But note: our graph v has edge (i,j) if they CANNOT be ready simultaneously within 'mid' time
        # So we want maximum independent set in graph v (no edges between selected nodes = all pairs can be ready simultaneously)
        max_simultaneous = MaximumIndependentSet(n, v)
        
        if max_simultaneous >= k:
            r = mid
        else:
            l = mid
    print(l)
    return

#Solve
if __name__ == "__main__":
    solve()
