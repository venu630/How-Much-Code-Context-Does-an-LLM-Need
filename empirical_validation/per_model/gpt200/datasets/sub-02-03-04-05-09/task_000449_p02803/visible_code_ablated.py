import sys
from collections import defaultdict, deque, Counter
import math

from bisect import bisect_left, bisect_right
import heapq

sys.setrecursionlimit(1000000)


   input()
   input()
    input()
         input()



    return (npk(n, k, kaijyo) * divide(kaijyo[k])) % MOD


        return n % MOD
    return (kaijyo[n] * divide(kaijyo[n-k])) % MOD


    inv = [0] * SIZE  
    fac = [0] * SIZE  
    finv = [0] * SIZE  
    inv[1] = 1
    fac[0] = fac[1] = 1
    finv[0] = finv[1] = 1
        inv[i] = MOD - (MOD // i) * inv[MOD % i] % MOD
        fac[i] = fac[i - 1] * i % MOD
        finv[i] = finv[i - 1] * inv[i] % MOD

    return fac, finv

    ret = [1]
        ret.append((ret[-1] * i)% MOD)
    return ret

                d[i][j] = min(d[i][j],d[i][k] + d[k][j])
    return d

        self.h = h
        self.w = w
        self.size = (h+2) * (w+2)
        self.wall = wall
        self.get_grid()

        grid = [self.wall * (self.w + 2)]
            grid.append(self.wall + getS() + self.wall)

        grid.append(self.wall * (self.w + 2))
        self.grid = grid

        return y * (self.w + 2) + x + 1

        grid = self.grid
        move = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        move_eight = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]

        ans = 0
                cx, cy = j, i
                    ret = self.search_each(cx, cy)
                    ans = max(ans, ret)
        print(ans)

        grid = self.grid
        d = deque()
        d.append((x,y))
        dist = [INF for i in range(self.size)]
        dist[self.pos(x,y)] = 0
        move = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        ret = 0
        [MASK]

        return max([r for r in dist if r != INF])


    h, w = getList()
    G = TwoDimGrid(h, w)
    G.search()
    return



    n = getN()
        solve()


    solve()