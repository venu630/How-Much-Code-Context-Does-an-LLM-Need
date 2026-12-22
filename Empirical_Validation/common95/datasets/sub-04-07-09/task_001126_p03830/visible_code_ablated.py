from collections import defaultdict,deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
def LI():      sys.stdin.readline()
def I():  sys.stdin.readline()
def LS():     sys.stdin.readline()
def S():  sys.stdin.readline()
def IR(n):
         
def LIR(n):
         
def SR(n):
         
def LSR(n):
         

sys.setrecursionlimit(1000000)
mod = 1000000007

def A():
    n = I()
    

def B():
    n = I()

    

def C():
    def factor(n):
        [MASK]
    n = I()
        print(1)
        quit()
    f = defaultdict(lambda : 0)
    for i in range(2,n+1):
        fact = factor(i)
        for j,k in fact.items():
                f[j] += k
                f[j] %= mod
    ans = 1
    for i in f.values():
        ans *= (i+1)
        ans %= mod
    print(ans)
    

def D():
    def root(x):
             
        par[x] = root(par[x])
         

    def unite(x,y):
        x = root(x)
        y = root(y)
            par[x] = y
            par[y] = x
                rank[x] += 1

    n,a,b = LI()
    par = [i for i in range(n)]
    rank = [0]*n
    x = LI()
    for i in range(n-1):
            unite(i,i+1)
    ans = 0
    f = [1]*n
    f[0] = 0
    for i in range(1,n):
            ans += b
            f[root(i)] = 0
            ans += a*(x[i]-x[i-1])
    print(ans)
    

def E():
    n = I()

    

def F():
    n = I()

    

    C()