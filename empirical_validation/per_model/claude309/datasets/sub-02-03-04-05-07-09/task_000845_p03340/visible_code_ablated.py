from collections import defaultdict
from collections import deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
import itertools
sys.setrecursionlimit(10**5)
  stdin.readline()
  stdin.readline()
    stdin.readline()
 stdin.readline()
 stdin.readline()
  stdin.readline()
 stdin.readline()
     
     
     
     
     
     
     

    a, b = LI()
    print(max(a + b, a - b, a * b))
    

    n = II()
    s = S()
    ans = 0
        s1 = list(set(s[i:]))
        s2 = list(set(s[:i]))
        b = 0
            b += si in s2
        ans = max(ans, b)
    print(ans)
    

    n = II()
    s = S()
    dp = [0 for i in range(n)]
            dp[num] = dp[num-1]+1
            dp[num] = dp[num - 1]
    ans = float("INF")
    a = max(dp)
        ans = min(ans,  a - dp[i] + i - dp[i] + (s[i] == "E"))
    
    print(ans)
    

    n = II()
    a = LI()
    bitlength = len(bin(max(a))) - 2
    a = list(map(lambda x: bin(x)[:1:-1], a))
    cumulativebit = [[0] * bitlength for i in range(n)]
            cumulativebit[i][bi] += cumulativebit[i - 1][bi] + (0 if len(a[i]) <= bi else 1 if int(a[i][bi]) else 0)
    r = 0
    ans = 0
    [MASK]
    print(ans)
    



    D()