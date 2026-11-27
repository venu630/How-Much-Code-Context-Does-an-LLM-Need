#!usr/bin/env python3
from collections import defaultdict
from collections import deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
def LI(): return list(map(int, sys.stdin.readline().split()))
def I(): return int(sys.stdin.readline())
def LS():return list(map(list, sys.stdin.readline().split()))
def S(): return list(sys.stdin.readline())[:-1]
def IR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = I()
    return l
def LIR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = LI()
    return l
def SR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = S()
    return l
def LSR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = LS()
    return l
sys.setrecursionlimit(1000000)
mod = 1000000007

#A
def A():
    n = I()
    s = 0
    ans = "YES"
    for i in range(n):
        k = input()
        if k == "Un":
            s -= 1
        else:
            s += 1
        if s < 0:
            ans = "NO"
    if s:
        print("NO")
    else:
        print(ans)
    return

#B
def B():
    return

#C
def C():
    n,q = LI()
    p = LIR(n)
    for _ in range(q):
        x0,y0,z0,s,t,u = LI()
        a,b,c = (s-x0,t-y0,u-z0)
        ans = 0
        su = a**2+b**2+c**2
        ans = 0
        su = a**2+b**2+c**2
        for i in range(n):
            x, y, z, r, l = p[i]
            # Vector from start to obstacle center
            wx, wy, wz = x - x0, y - y0, z - z0
            # Dot product of w and v
            dot_wv = wx*a + wy*b + wz*c
            # Parameter t for closest point on line
            if su == 0:
                t = 0
            else:
                t = dot_wv / su
            # Clamp t to [0,1] for segment
            t = max(0, min(1, t))
            # Closest point on segment
            cx = x0 + t*a
            cy = y0 + t*b
            cz = z0 + t*c
            # Distance from obstacle center to closest point
            dist_sq = (x - cx)**2 + (y - cy)**2 + (z - cz)**2
            # Check if intersects (distance <= radius)
            if dist_sq <= r*r:
                ans += l
        print(ans)
        print(ans)
    return

#D
def D():
    return

#E
def E():
    return

#F
def F():
    return

#G
def G():
    return

#H
def H():
    return

#I
def I_():
    return

#J
def J():
    return

#Solve
if __name__ == "__main__":
    C()

