#!usr/bin/env python3
from collections import defaultdict,deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
     
 
     
 
         
         
         
         

sys.setrecursionlimit(1000000)

#A
    n = I()
    

#B
    n = I()

    

#C
        [MASK]
    n = I()
    if n == 1:
        
        quit()
    f = defaultdict(lambda : 0)
        fact = factor(i)
            if j > 1:
                f[j] += k
                f[j] %= mod
    ans = 1
        ans *= (i+1)
        ans %= mod
    
    

#D
        if x == par[x]:
             
        par[x] = root(par[x])
         

        x = root(x)
        y = root(y)
        if rank[x] < rank[y]:
            par[x] = y
        else:
            par[y] = x
            if rank[x] == rank[y]:
                rank[x] += 1

    n,a,b = LI()
    par = [i for i in range(n)]
    rank = [0]*n
    x = LI()
        if a*(x[i+1]-x[i]) < b:
            unite(i,i+1)
    ans = 0
    f = [1]*n
    f[0] = 0
        if f[root(i)]:
            ans += b
            f[root(i)] = 0
        else:
            ans += a*(x[i]-x[i-1])
    
    

#E
    n = I()

    

#F
    n = I()

    

#Solve
if __name__ == "__main__":
    C()