#!usr/bin/env python3
from collections import defaultdict,deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
def LI():      sys.stdin.readline()
def I():  sys.stdin.readline()
def LS():     sys.stdin.readline()
def S():
    res = list(sys.stdin.readline())
    if res[-1] == "\n":
         
     
def IR(n):
         
def LIR(n):
         
def SR(n):
         
def LSR(n):
         

sys.setrecursionlimit(1000000)
mod = 1000000007

#A
def A():
    n = I()
    print((n-(n>>1))/n)
    

#B
def B():
    n,k = LI()
    h = LI()
    ans = 0
    for i in h:
        if i >= k:
            ans += 1
    print(ans)
    

#C
def C():
    n = I()
    a = LI()
    b = [(a[i],i+1) for i in range(n)]
    b.sort()
    ans = [b[i][1] for i in range(n)]
    print(*ans)
    

#D
def D():
    def divisor(n):
        if n < 4:
             
        res = set([1])
        i = 2
        m = n
        while i**2 <= n:
            if m%i == 0:
                while m%i == 0:
                    m //= i
                res.add(i)
            i += 1
        res.add(m)
         
    a,b = LI()
    if min(a,b) == 1:
        print(1)
        
    s = divisor(a)
    t = divisor(b)
    s &= t
    print(len(s))
    

#E
def E():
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
    if dp[m][-1] == float("inf"):
        print(-1)
    else:
        print(dp[m][-1])
    

#F
def F():

    

#Solve
if __name__ == "__main__":
    E()