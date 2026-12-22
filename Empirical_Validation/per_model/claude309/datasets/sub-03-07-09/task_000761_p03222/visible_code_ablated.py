import sys
sys.setrecursionlimit(10**6)
input=sys.stdin.readline
from math import floor,ceil,sqrt,factorial,hypot,log 
from heapq import heappop, heappush, heappushpop
from collections import Counter,defaultdict,deque
from itertools import accumulate,permutations,combinations,product,combinations_with_replacement
from bisect import bisect_left,bisect_right
from copy import deepcopy
inf=float('inf')
mod = 10**9+7
    for a in A:     print(*a,sep='\n')
 
 input()
  input()
 input()
 
       input()
 
     
     
     
       input()
 input()
 input()
 input() 
        self.x = x % mod
    
         
    
    __repr__ = __str__

        if isinstance(other, ModInt):
               
        else:
               

    __radd__ = __add__
        
        if isinstance(other, ModInt):
               
        else:
               

        if isinstance(other, ModInt):
               
        else:
               

        if isinstance(other, ModInt):
               
        else:
               

    __rmul__ = __mul__

        if isinstance(other, ModInt):
                
        else:
                   
            
        if isinstance(other, self):
                   
        else:
                   
            

        if isinstance(other, ModInt):
               
        else:
               
            

        if isinstance(other, ModInt):
               
        else:
               

    H,W,K = MI()
    K-=1

    dp = [[ModInt(0)]*W for _ in range(H+1)]
    dp[0][0] = ModInt(1)

    max_bit = 1<<(W-1)
    for h in range(H):
        [MASK]
    print(dp[-1][K])


if __name__ == '__main__':
    main()