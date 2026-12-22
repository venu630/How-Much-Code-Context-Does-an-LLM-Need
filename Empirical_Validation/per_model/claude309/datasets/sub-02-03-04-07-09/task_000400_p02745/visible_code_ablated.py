from collections import defaultdict,deque
from heapq import heappush, heappop
from bisect import bisect_left, bisect_right
import sys, random, itertools, math
sys.setrecursionlimit(10**5)
  input()
  input()
    input()
 input()
 input()
  input()
 input()
     
     
     
     
     
     
     

    a = S()
    b = S()
    c = S()
        lena, lenb, lenc = len(a), len(b), len(c)
        dpab = [inf] * (lena+1)
        dpbc = [inf] * (lenb+1)
        dpac = [inf] * (lena+1)
        [MASK]
        for l in range(lenb + 1):
            f = 0
            tl = l
            for r in range(lenc):
                    
                    l += 1
                    
                    f = 1
                    
                
            dpbc[tl] = max(tl + lenc, lenb)

        for l in range(lena + 1):
            f = 0
            tl = l
            for r in range(lenc):
                    
                    l += 1
                    
                    f = 1
                    
                
            dpac[tl] = max(tl + lenc, lena)

        res = lena+lenb+lenc
        for l in range(lena + 1):
            for r in range(lenb + 1):
                lr = l + r
                        res = min(l + 1 + dpbc[r], res)
                                res = min(res, dpab[l])
                                res = min(res, dpac[lr])
         
    ans = len(a) + len(b) + len(c)
    ans = min(ans, f(a, b, c))
    ans = min(ans, f(a, c, b))
    ans = min(ans, f(b, a, c))
    ans = min(ans, f(b, c, a))
    ans = min(ans, f(c, b, a))
    ans = min(ans, f(c, a, b))
    print(ans)





    


    solve()