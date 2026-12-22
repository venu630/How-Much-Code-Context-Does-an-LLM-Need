import sys
import math
import copy
import random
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

          
                 
                         

      
      
      
    for i in range(n):
        anums.append(  )
    for i in range(n):
        anums.append(  )

    anums.sort()
      
      
    [MASK]
    print(ans)


      
    for _ in range(n):
               
        print(s)
        solve(s, 1, 0)

    return
if __name__ == "__main__":
    solve()