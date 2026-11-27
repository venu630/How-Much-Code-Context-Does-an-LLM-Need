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
    h,w = LI()
    a = [sys.stdin.readline() for i in range(h)]
    s = 0
    p = [None for i in range(w*h)]
    q = [None for j in range(w*h)]
    l = 0
    for i in range(h):
        for j in range(w):
            if a[i][j] == "#":
                p[s] = (i,j)
                s += 1
            else:
                q[l] = (i,j)
                l += 1
    if s == h*w:
        print(0)
        quit()
    ans = 0
    M = w*h
    for i,j in q[:h*w-s]:
        m = M
        for x,y in p[:s]:
            if abs(i-x)+abs(j-y) < m:
                m = abs(i-x)+abs(j-y)
        if m > ans:
            ans = m
    print(ans)
    return

#B
def B():
    h,w,n = LI()
    sy,sx = LI()
    sy -= 1
    sx -= 1
    s = S()
    t = S()
    ks = list("LRUD")
    kt = list("RLDU")
    ds = [[0,-1],[0,1],[-1,0],[1,0]]
    dt = [[0,1],[0,-1],[1,0],[-1,0]]
    for i in range(4):
        y,x = [sy,sx]
        for i in range(4):
            y,x = [sy,sx]
            rmin,rmax,cmin,cmax = sy,sy,sx,sx
            for j in range(n):
                # Takahashi moves: expands interval
                dy,dx = 0,0
                if s[j] == 'U': dy = -1
                elif s[j] == 'D': dy = 1
                elif s[j] == 'L': dx = -1
                elif s[j] == 'R': dx = 1
                rmin2 = rmin + min(0,dy)
                rmax2 = rmax + max(0,dy)
                cmin2 = cmin + min(0,dx)
                cmax2 = cmax + max(0,dx)
                # Check if Takahashi can force off grid
                if rmax2 < 0 or rmin2 >= h or cmax2 < 0 or cmin2 >= w:
                    print("NO")
                    return
                rmin,rmax,cmin,cmax = rmax2,rmax2,cmax2,cmax2  # placeholder
                # Aoki moves: shifts interval optimally
                dy,dx = 0,0
                if t[j] == 'U': dy = -1
                elif t[j] == 'D': dy = 1
                elif t[j] == 'L': dx = -1
                elif t[j] == 'R': dx = 1
                # Aoki picks move or not to keep within [0,h-1],[0,w-1]
                # For rows: pick shift that keeps interval most within bounds
                for dr in [0,dy]:
                    pass
            break
    print("YES")
    return

#C
def C():
    n = I()
    return

#D
def D():
    n = I()
    return

#E
def E():
    n = I()
    return

#F
def F():
    n = I()
    return

#Solve
if __name__ == "__main__":
    B()
