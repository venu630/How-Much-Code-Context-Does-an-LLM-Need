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
    def feasible(t):
        circles = [(p[i][0], p[i][1], t/p[i][2]) for i in range(n)]

        def count_cover(px, py):
            cnt = 0
            for cx, cy, r in circles:
                if (px-cx)**2 + (py-cy)**2 <= r*r + 1e-9:
                    cnt += 1
            return cnt

        # Check centers
        for cx, cy, r in circles:
            if count_cover(cx, cy) >= k:
                return True

        # Check pairwise intersections
        for i in range(n):
            for j in range(i+1, n):
                x1,y1,r1 = circles[i]
                x2,y2,r2 = circles[j]
                dx = x2-x1
                dy = y2-y1
                dist = (dx**2+dy**2)**0.5
                if dist == 0:
                    continue
                if dist > r1+r2+1e-9 or dist < abs(r1-r2)-1e-9:
                    continue
                a = (r1**2 - r2**2 + dist**2)/(2*dist)
                h2 = r1**2 - a**2
                if h2 < 0:
                    h2 = 0
                h = h2**0.5
                mx = x1 + a*dx/dist
                my = y1 + a*dy/dist
                px1 = mx + h*dy/dist
                py1 = my - h*dx/dist
                px2 = mx - h*dy/dist
                py2 = my + h*dx/dist
                if count_cover(px1, py1) >= k:
                    return True
                if count_cover(px2, py2) >= k:
                    return True
        return False
    print(l)
    return

#Solve
if __name__ == "__main__":
    solve()
