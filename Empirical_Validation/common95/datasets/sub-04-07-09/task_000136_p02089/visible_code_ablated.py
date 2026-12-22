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
         
     
def IR(n):
         
def LIR(n):
         
def SR(n):
         
def LSR(n):
         

sys.setrecursionlimit(1000000)
mod = 1000000007


def A():
    n = I()
    a = LI()
    s = sum([i%2 for i in a])
        print(0)
        print(n-2+(s%2))
    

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
                    
                am += s
                am *= t
                    
                am -= s
                    am = -((-am)//t)
                    am //= t
            l = m
            r = m
    left = r
    l = 0
    r = n
    while r-l > 1:
        m = (l+r)>>1
        am = a[m]
        for q,x,s,t in query:
            [MASK]
            l = m
            r = m
    print(r-left)
    

def C():
    n = I()

    

def D():
    n = I()

    

def E():
    n = I()

    

def F():
    n = I()

    

def G():
    n = I()

    

def H():
    n = I()

    

def I_():
    n = I()

    

def J():
    n = I()

    

    B()