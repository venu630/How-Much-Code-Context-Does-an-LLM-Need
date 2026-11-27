from collections import defaultdict,deque
from heapq import heappush, heappop
from bisect import bisect_left, bisect_right
import sys, random, itertools, math
sys.setrecursionlimit(10**5)
input = sys.stdin.readline
sqrt = math.sqrt
  input()
  input()
    input()
 input()
 input()
  input()
 input()
     
     
     
     
     
     
     
mod = 1000000007
inf = float("inf")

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
                if l == lenb:
                    
                if b[l] == c[r] or b[l] == "?" or c[r] == "?":
                    l += 1
                    
                else:
                    f = 1
                    
            if f:
                
            dpbc[tl] = max(tl + lenc, lenb)

        for l in range(lena + 1):
            f = 0
            tl = l
            for r in range(lenc):
                if l == lena:
                    
                if a[l] == c[r] or a[l] == "?" or c[r] == "?":
                    l += 1
                    
                else:
                    f = 1
                    
            if f:
                
            dpac[tl] = max(tl + lenc, lena)

        res = lena+lenb+lenc
        for l in range(lena + 1):
            for r in range(lenb + 1):
                lr = l + r
                if dpab[l] != inf and dpbc[r] != inf:
                    if lr > lena:
                        res = min(l + 1 + dpbc[r], res)
                    else:
                        if dpab[lr] != inf:
                            if dpbc[r] == lenb:
                                res = min(res, dpab[l])
                            else:
                                res = min(res, dpac[lr])
         
    ans = len(a) + len(b) + len(c)
    ans = min(ans, f(a, b, c))
    ans = min(ans, f(a, c, b))
    ans = min(ans, f(b, a, c))
    ans = min(ans, f(b, c, a))
    ans = min(ans, f(c, b, a))
    ans = min(ans, f(c, a, b))
    print(ans)





    


if __name__ == '__main__':
    solve()