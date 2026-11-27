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
return int(n)-1
return map(int,input().split())
return map(float, input().split())
return map(INT_,input().split())
return list(MI())
return [int(x) - 1 for x in input().split()]
return list(MF())
return [I() for _ in range(n)]
return [LI() for _ in range(n)]
return [LI_() for _ in range(n)]
return [list(map(int, l.split() )) for l in input()]
return int(input())
return float(input())
return input().replace('\n', '')
        self.x = x % mod
    
        return str(self.x)
    
    __repr__ = __str__

            return ModInt(self.x + other.x)
            return ModInt(self.x + other)

    __radd__ = __add__
        
            return ModInt(self.x - other.x)
            return ModInt(self.x - other)

            return ModInt(other.x - self.x)
            return ModInt(other - self.x)

            return ModInt(self.x * other.x)
            return ModInt(self.x * other)

    __rmul__ = __mul__

            return ModInt(self.x * pow(other.x, mod-2,mod))
            return ModInt(self.x * pow(other, mod - 2, mod))
            
            return ModInt(other * pow(self.x, mod - 2, mod))
            return ModInt(other.x * pow(self.x, mod - 2, mod))
            

            return ModInt(pow(self.x, other.x, mod))
            return ModInt(pow(self.x, other, mod))
            

            return ModInt(pow(other.x, self.x, mod))
            return ModInt(pow(other, self.x, mod))

    H,W,K = MI()
    K-=1

    dp = [[ModInt(0)]*W for _ in range(H+1)]
    dp[0][0] = ModInt(1)

    max_bit = 1<<(W-1)
    for h in range(H):
        [MASK]
    print(dp[-1][K])


    main()