from collections import defaultdict,deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
     sys.stdin.readline()
 sys.stdin.readline()
     sys.stdin.readline()
    res = list(sys.stdin.readline())
         
     
         
         
         
         

sys.setrecursionlimit(1000000)

    n = I()
    print((n-(n>>1))/n)
    

    n,k = LI()
    h = LI()
    ans = 0
    for i in h:
            ans += 1
    print(ans)
    

    n = I()
    a = LI()
    b = [(a[i],i+1) for i in range(n)]
    b.sort()
    ans = [b[i][1] for i in range(n)]
    print(*ans)
    

             
        res = set([1])
        i = 2
        m = n
        while i**2 <= n:
                while m%i == 0:
                    m //= i
                res.add(i)
            i += 1
        res.add(m)
         
    a,b = LI()
        print(1)
        
    s = divisor(a)
    t = divisor(b)
    s &= t
    print(len(s))
    

    n,m = LI()
    v = []
    for i in range(m):
        a,b = LI()
        c = LI()
        s = 0
        for j in c:
            s |= 1<<(j-1)
        v.append((a,s))
    l = 1<<n
    dp = [[float("inf")]*l for i in range(m+1)]
    dp[0][0] = 0
    [MASK]
        print(-1)
        print(dp[m][-1])
    


    

    E()