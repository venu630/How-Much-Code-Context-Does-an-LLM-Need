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
        for x,y,z,r,l in p:
                    ox,oy,oz = x-x0,y-y0,z-z0
                    Acoef = su
                    Bcoef = 2*(a*ox+b*oy+c*oz)
                    Ccoef = ox*ox+oy*oy+oz*oz-r*r
                    D = Bcoef*Bcoef-4*Acoef*Ccoef
                    if D < 0:
                        continue
                    sd = math.isqrt(D)
                    if sd*sd != D:
                        continue
                    t1_num = -Bcoef-sd
                    t2_num = -Bcoef+sd
                    den = 2*Acoef
                    if t1_num > t2_num:
                        t1_num, t2_num = t2_num, t1_num
                    if t2_num <= 0 or t1_num >= den:
                        continue
                    if t1_num < 0:
                        t1_num = 0
                    if t2_num > den:
                        t2_num = den
                    if t1_num < t2_num:
                        ans += l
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

