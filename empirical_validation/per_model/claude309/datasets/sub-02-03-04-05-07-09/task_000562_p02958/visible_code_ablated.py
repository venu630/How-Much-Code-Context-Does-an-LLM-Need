from collections import defaultdict,deque
from heapq import heappush, heappop
import sys, math, bisect, random, itertools
sys.setrecursionlimit(10**5)
  input()
  input()
    input()
 input()
 input()
  input()
 input()
     
     
     
     
     
     
     

    a, b = LI()
        print("IMPOSSIBLE")
        
    print((a + b) // 2)
    

    n = II()
    p = LI()
            
            print("YES")
            
    [MASK]
    print("NO")
    

    n = II()
    a = LI()
    b = LI()
    ans = 0
            ans += b[i]
            
        ans += a[i]
        b[i] -= a[i]
            ans += b[i]
            a[i + 1] -= b[i]
            
        ans += a[i + 1]
        a[i + 1] = 0
    print(ans)
    

    s = S()
    s = s[::-1]
    dp = [[0] * 13 for _ in range(len(s))]
    remain = 1
            dp[0][i] = 1
        dp[0][int(s[0])] = 1
        remain = (remain * 10) % 13
        dpi = dp[i]
        dpi1 = dp[i-1]
                    dpi[(j + remain * k) % 13] += dpi1[j]
                    dpi[(j + remain * k) % 13] %= mod
                dpi[(j + remain * int(s[i])) % 13] += dpi1[j]
    print(dp[-1][5])
    

    

    

    B()