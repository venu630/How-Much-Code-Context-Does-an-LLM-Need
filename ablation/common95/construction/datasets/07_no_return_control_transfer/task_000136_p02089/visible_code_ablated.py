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
    a = LI()
    s = sum([i%2 for i in a])
    if s in (0,n):
        print(0)
    else:
        print(n-2+(s%2))
    

#B
def B():
    n,Q,L,R = LI()
    a = LI()
    a.sort()
    query = LIR(Q)
    l = -1
    r = n
    while r-l > 1:
        m = (l+r)>>1
        am = a[m]
        for q,x,s,t in query:
            if q == 1:
                if am < x:
                    
                am += s
                am *= t
            else:
                if am > x:
                    
                am -= s
                if am < 0:
                    am = -((-am)//t)
                else:
                    am //= t
        if am < L:
            l = m
        else:
            r = m
    left = r
    l = 0
    r = n
    while r-l > 1:
        m = (l+r)>>1
        am = a[m]
        for q,x,s,t in query:
            [MASK]
        if am <= R:
            l = m
        else:
            r = m
    print(r-left)
    

#C
def C():
    n = I()

    

#D
def D():
    n = I()

    

#E
def E():
    n = I()

    

#F
def F():
    n = I()

    

#G
def G():
    n = I()

    

#H
def H():
    n = I()

    

#I
def I_():
    n = I()

    

#J
def J():
    n = I()

    

#Solve
if __name__ == "__main__":
    B()