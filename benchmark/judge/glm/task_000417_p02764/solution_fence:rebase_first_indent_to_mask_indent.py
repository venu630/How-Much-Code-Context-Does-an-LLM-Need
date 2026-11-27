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
        n, k = LI()
        p = []
        for _ in range(n):
            x, y, c = LI()
            p.append((x, y, c))

        def dist(i, j):
            return math.sqrt((p[i][0] - p[j][0])**2 + (p[i][1] - p[j][1])**2)

        def check(t):
            # Check if there exists a point (X, Y) that is covered by at least K circles
            # Each circle is (x_i, y_i) with radius t / c_i
            candidates = []
            # Add all centers
            for i in range(n):
                x, y, c = p[i]
                r = t / c
                candidates.append((x, y))
            # Add all intersection points between every pair of circles
            for i in range(n):
                x1, y1, c1 = p[i]
                r1 = t / c1
                for j in range(i+1, n):
                    x2, y2, c2 = p[j]
                    r2 = t / c2
                    dx = x2 - x1
                    dy = y2 - y1
                    d = math.sqrt(dx*dx + dy*dy)
                    if d > r1 + r2 or d < abs(r1 - r2):
                        continue
                    # Find intersection points
                    a = (r1*r1 - r2*r2 + d*d) / (2*d)
                    h = math.sqrt(r1*r1 - a*a)
                    xm = x1 + a * dx / d
                    ym = y1 + a * dy / d
                    # Two intersection points
                    x3 = xm - h * dy / d
                    y3 = ym + h * dx / d
                    candidates.append((x3, y3))
                    x4 = xm + h * dy / d
                    y4 = ym - h * dx / d
                    candidates.append((x4, y4))
            # Check all candidate points
            for (X, Y) in candidates:
                cnt = 0
                for i in range(n):
                    x, y, c = p[i]
                    if math.sqrt((X - x)**2 + (Y - y)**2) <= t / c + 1e-8:
                        cnt += 1
                        if cnt >= k:
                            return True
            return False

        left = 0.0
        right = 1e18
        for _ in range(100):
            mid = (left + right) / 2
            if check(mid):
                right = mid
            else:
                left = mid
        print("{0:.10f}".format(left))
        return

    #Solve
    if __name__ == "__main__":
        solve()
    print(l)
    return

#Solve
if __name__ == "__main__":
    solve()
