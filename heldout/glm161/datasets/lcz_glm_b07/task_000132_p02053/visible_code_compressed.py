#!usr/bin/env python3
from collections import defaultdict,deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random


def LI(): return [int(x) for x in sys.stdin.readline().split()]


def I(): return int(sys.stdin.readline())


def LS():return [list(x) for x in sys.stdin.readline().split()]


def S(): return list(sys.stdin.readline())[:-1]


def IR(n):
    return [I() for i in range(n)]


def LIR(n):
    return [LI() for i in range(n)]


def SR(n):
    return [S() for i in range(n)]


def LSR(n):
    return [LS() for i in range(n)]

sys.setrecursionlimit(1000000)
mod = 1000000007

#A


def A():
    h,w = LI()
    s = SR(h)
    ans = 1
    for y in range(h):
        for x in range(w):
            if s[y][x] == "B":
                for y_ in range(h):
                    for x_ in range(w):
                        if s[y_][x_] == "B":
                            ans = max(ans, abs(y-y_)+abs(x-x_))
    print(ans)
    return

#B


def B():


 
    def quickhull(l,r,s,k,il,ir):

    # ... 



    def cross(a,b): #外積
        return a[0]*b[1]-a[1]*b[0]



    def direction(l,r,p): #点と直線の距離
        a = r[1]-l[1]
        b = l[0]-r[0]
        return (a*(p[0]-l[0])+b*(p[1]-l[1]))**2, a**2+b**2 #分子の2乗,分母の2乗



    def manh(x,y):
        return abs(x[0]-y[0])+abs(x[1]-y[1])
    h,w = LI()
    c = SR(h)
    s = []
    for y in range(h):
        for x in range(w):
            if c[y][x] == "B":
                s.append([x,y])
    n = len(s)
    [MASK]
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

#G


def G():
    n = I()

    return

#H


def H():
    n = I()

    return

#I


def I_():
    n = I()

    return

#J


def J():
    n = I()

    return

#Solve
if __name__ == "__main__":
    B()