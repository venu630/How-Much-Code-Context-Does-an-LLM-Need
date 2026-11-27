import sys
import math
import copy
from heapq import heappush, heappop, heapify
from functools import cmp_to_key
from bisect import bisect_left, bisect_right
from collections import defaultdict, deque, Counter

input = sys.stdin.readline
getS = lambda: input().strip()
getN = lambda: int(input())
getList = lambda: list(map(int, input().split()))
getZList = lambda: [int(x) - 1 for x in input().split()]

INF = float("inf")
MOD = 10**9 + 7
divide = lambda x: pow(x, MOD-2, MOD)

    return (npk(n, k, kaijyo) * divide(kaijyo[k])) % MOD

    if k == 0 or k == n:
        return n % MOD
    return (kaijyo[n] * divide(kaijyo[n-k])) % MOD

          
          
          
      
        
        
    for i in range(2, SIZE):
                    
                
                

    return fac, finv

      
      
        
       

    return X.flatten().tolist()[0]

          
          
            
          
        self.get_grid()
        self.init_cost()

              
        for i in range(self.h):
            grid.append(    )

        grid.append(    )
          
            

        return y * (self.w + 2) + x
        return self.grid[y][x]
        return self.cost[self.pos(x, y)]
           
        return
        for i in range(self.h+2):
            print(self.cost[(self.w + 2) * i:(self.w + 2) * (i+1)])
        for t in tgt:
            print(t)
        return
        for t in tgt:
            print("".join(t))
        return

          
           
                 
          
        for i in range(-2, 3):
            for j in range(-2, 3):
                if (i, j) not in move and (i != 0 or j != 0):
                    warp.append((i, j))
          
          
        self.set(start[1], start[0], 0)
        d.append((0, cx, cy))
        while (d or wd):
            if d:
                    
            else:
                    
            if self.get(cx, cy) < cc:
                continue
            for dx, dy in move:

                        
                if self.getgrid(nx, ny) == "#":
                    continue
                if self.get(nx, ny) > cc:
                    self.set(nx, ny, cc)
                    d.append((cc, nx, ny))

            for dx, dy in warp:
                        
                if nx < 0 or nx > self.w + 1 or ny < 0 or ny > self.h + 1:
                    continue
                if self.getgrid(nx, ny) == "#":
                    continue
                if self.get(nx, ny) > cc + 1:
                    self.set(nx, ny,   )
                    wd.append((  , nx, ny))
           
        if ans == INF:
            print(-1)
            return
        else:
            print(ans)
            return

      
      
      

          
          
      
      
      
      
    [MASK]

    for i in range(n-1):
        if bnums[i] != bnums[i+1]:
            if fixed[i] and ans[i] != bnums[i]:
                print(0)
                return
            if ans[i] < bnums[i]:
                print(0)
                return
              
           

      
    for i in range(n):
        if not fixed[i]:
              
              

    print(a)

      
    for _ in range(n):
        solve()

    return
if __name__ == "__main__":
    solve()