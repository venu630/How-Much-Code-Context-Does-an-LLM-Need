# ... 









def LSR(n):

    return [LS() for i in range(n)]
 

sys.setrecursionlimit(1000000)
mod = 1000000007
 
#2005_c
"""

    # ... 

                d[b[j]] += int(b[j-1])
            if d[b[j]] >= 10:
                l = b[j]
                while d[l] >= 10:
                    d[l] -= 10
                    l = k[k.index(l)-1]
                    d[l] += 1
    for j in k:
        if d[j]:
            if d[j] == 1:
                print(j,end = "")
            else:
                print(str(d[j])+j,end = "")
    print()
"""
 

#2017_c
"""

while 1:
    h, w = map(int, input().split())
    if h == w == 0:
        break
    s = [list(map(int, input().split())) for i in range(h)]
 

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

    b = int(input())
    if b == 0:
        break
    f = factorize(2*b)
    for n in f[::-1]:
        a = 1-n+(2*b)//n
        if a >= 1 and a%2 == 0:
            print(a//2,n)
            break
"""

 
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

        for j in range(s,1000000):
            if dp_2[j-s]+1 < dp_2[j]:
                dp_2[j] = dp_2[j-s]+1
while 1:

    m = int(sys.stdin.readline())
    if m == 0:
        break
    print(dp[m],dp_2[m])
"""
 

#2015_c
"""

    # ... 

#2013_c
"""

    # ... 




 
def calc(q):

    if len(q) == 1:
        return (q[0]+1)//2
    q.sort()
    return sum(q[:len(q)//2+1])
 

    # ... 

n = int(input())
for i in range(n):
    s = input()
    print(parse_expr(s,0)[0])
"""

 
#2003_C
"""
while 1:
    w,h = LI()

    if w == h == 0:
        break
    s = SR(h)

    # ... 



def dfs(dep,s):
    global ans
    [MASK]

# ... 