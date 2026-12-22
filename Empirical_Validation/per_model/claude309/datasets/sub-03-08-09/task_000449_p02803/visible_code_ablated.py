import sys
from collections import defaultdict, deque, Counter
import math

from bisect import bisect_left, bisect_right
import heapq

sys.setrecursionlimit(1000000)

input = sys.stdin.readline

getS = lambda: input().strip()
getN = lambda: int(input())
getList = lambda: list(map(int, input().split()))
getZList = lambda: [int(x) - 1 for x in input().split()]

INF = 10 ** 20
MOD = 10**9 + 7
divide = lambda x: pow(x, MOD-2, MOD)


    return (npk(n, k, kaijyo) * divide(kaijyo[k])) % MOD


    if k == 0 or k == n:
        return n % MOD
    return (kaijyo[n] * divide(kaijyo[n-k])) % MOD


          
          
          
      
        
        
    for i in range(2, SIZE):
                    
                
                

    return fac, finv

      
    for i in range(1, n + 1):
        ret.append(   )
    return ret

    for k in range(n):
        for i in range(n):
            for j in range(n):
                    
    return d

          
          
            
          
        self.get_grid()

              
        for i in range(self.h):
            grid.append(    )

        grid.append(    )
          

        return y * (self.w + 2) + x + 1

          
                 
                         

          
        for i in range(1, self.h + 1):
            for j in range(1, self.w + 1):
                    
                if grid[cy][cx] == ".":
                       
                       
        print(ans)

          
          
        d.append((x,y))
              
          
                 
          
        [MASK]

        return max([r for r in dist if r != INF])


       
       
    G.search()
    return



      
    for _ in range(n):
        solve()


if __name__ == "__main__":
    solve()