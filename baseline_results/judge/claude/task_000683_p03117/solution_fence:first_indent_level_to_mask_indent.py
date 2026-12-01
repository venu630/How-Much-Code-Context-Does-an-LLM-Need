#!usr/bin/env python3
from collections import defaultdict
from heapq import heappush, heappop
import math
import bisect
import random
def LI(): return list(map(int, input().split()))
def I(): return int(input())
def LS(): return input().split()
def S(): return list(input())
def IR(n): return [I() for i in range(n)]
def LIR(n): return [LI() for i in range(n)]
def SR(n): return [S() for i in range(n)]
def LSR(n): return [LS() for i in range(n)]
mod = 1000000007

#A
"""
n,k = LI()
a = LI()
if min(a) <= k:
    print(-1)
else:
    ans = []
    while max(a) > 0:
        for i in range(n):
            if a[i] > 0:
                a[i] -= 1
                ans.append(i+1)
    print(len(ans))
    for i in range(len(ans)-1):
        print(ans[i],end = " ")
    print(ans[-1])
"""

#B
"""
n = I()
q = I()
"""
#C1

#C2

#D
def f(n):
    return n*(n+1)//2
r,b = LI()
ans = 0
for i in range(1,1500000):
    r -= f(i)
    b -= f(i)
    if r < 0 or b < 0:
        r += f(i)
        b += f(i)
        break
    ans += i+1
a = max(r,b)
c = min(r,b)
lo, hi = 0, 2000000
while lo < hi:
    mid = (lo + hi + 1) // 2
    if f(mid) <= a:
        lo = mid
    else:
        hi = mid - 1
m = lo
ans += m
if f(m) <= c:
    pass
else:
    lo2, hi2 = 0, m
    while lo2 < hi2:
        mid = (lo2 + hi2 + 1) // 2
        if f(mid) <= c:
            lo2 = mid
        else:
            hi2 = mid - 1
print(ans)
#E

#F

#G

#H

#I

#J

#K

#L

#M

#N

#O

#P

#Q

#R

#S

#T
