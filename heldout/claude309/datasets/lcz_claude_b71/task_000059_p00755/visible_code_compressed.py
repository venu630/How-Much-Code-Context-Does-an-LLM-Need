# ... 









def LSR(n):

    return [LS() for i in range(n)]
 

sys.setrecursionlimit(1000000)
mod = 1000000007
 
#2005_c
"""

    # ... 

#2017_c
"""

    # ... 

#2016_c
"""

while 1:
    m,n = map(int, input().split())
    if m == n == 0:
        break
    ma = 7368791

    d = [0]*(ma+1)
    z = m
    for i in range(n):
        while d[z]:
            z += 1
        j = z
        while j <= ma:
            d[j] = 1
            j += z
    for j in range(z,ma+1):
        if not d[j]:
            print(j)
            break
"""
 

#2018_c
"""


def factorize(n):

    # ... 

    return l
while 1:

    # ... 

 
#2010_c
"""
import sys
dp = [100]*1000000
dp_2 = [100]*1000000
dp[0] = 0
dp_2[0] = 0
for i in range(1,181):
    s = i*(i+1)*(i+2)//6
    for j in range(s,1000000):
        if dp[j-s]+1 < dp[j]:
            dp[j] = dp[j-s]+1
    if s%2:

    # ... 

#2015_c
"""

    # ... 

#2013_c
"""

    # ... 






def dfs(dep,s):
    global ans
    [MASK]

# ... 