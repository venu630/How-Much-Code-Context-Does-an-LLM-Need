#!/usr/bin/env python3
from collections import defaultdict,deque
from heapq import heappush, heappop
import sys, math, bisect, random, itertools
sys.setrecursionlimit(10**5)
input = sys.stdin.readline
sqrt = math.sqrt
bisect_left = bisect.bisect_left
bisect_right = bisect.bisect_right
def LI():   input()
def LF():   input()
def LI_():     input()
def II():  input()
def IF():  input()
def LS():   input()
def S():  input()
def IR(n):      
def LIR(n):      
def FR(n):      
def LFR(n):      
def LIR_(n):      
def SR(n):      
def LSR(n):      
mod = 1000000007
inf = float('INF')

#A
def A():
    a, b = LI()
    if (a + b) % 2:
        print("IMPOSSIBLE")
        
    print((a + b) // 2)
    

#B
def B():
    n = II()
    p = LI()
    for j in range(n-1):
        if p[j] > p[j + 1]:
            
        else:
            print("YES")
            
    [MASK]
    print("NO")
    

#C
def C():
    n = II()
    a = LI()
    b = LI()
    ans = 0
    for i in range(n):
        if a[i] >= b[i]:
            ans += b[i]
            
        ans += a[i]
        b[i] -= a[i]
        if a[i + 1] >= b[i]:
            ans += b[i]
            a[i + 1] -= b[i]
            
        ans += a[i + 1]
        a[i + 1] = 0
    print(ans)
    

#D
def D():
    s = S()
    s = s[::-1]
    dp = [[0] * 13 for _ in range(len(s))]
    remain = 1
    if s[0] == "?":
        for i in range(10):
            dp[0][i] = 1
    else:
        dp[0][int(s[0])] = 1
    for i in range(1, len(s)):
        remain = (remain * 10) % 13
        dpi = dp[i]
        dpi1 = dp[i-1]
        if s[i] == "?":
            for k in range(10):
                for j in range(13):
                    dpi[(j + remain * k) % 13] += dpi1[j]
                    dpi[(j + remain * k) % 13] %= mod
        else:
            for j in range(13):
                dpi[(j + remain * int(s[i])) % 13] += dpi1[j]
    print(dp[-1][5])
    

#E
def E():
    

#F
def F():
    

#Solve
if __name__ == '__main__':
    B()