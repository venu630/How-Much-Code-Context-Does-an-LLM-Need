#!usr/bin/env python3
from collections import defaultdict
from collections import deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
def LI():   sys.stdin.readline()
def I():  sys.stdin.readline()
def LS():  sys.stdin.readline()
def S():  sys.stdin.readline()
def IR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = I()
     
def LIR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = LI()
     
def SR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = S()
     
def LSR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = LS()
     
sys.setrecursionlimit(1000000)
mod = 1000000007

#A
def A():
    n = I()
    li = list("ixcm")
    k = [1,10,100,1000]
    d = {"i":1,"x":10,"c":100,"m":1000}
    f = ["i","x","c","m"]
    for _ in range(n):
        a,b = LS()
        s = 0
        for i in range(len(a)):
            if a[i] in li:
                a[i] = d[a[i]]
                if i > 0 and a[i-1] not in k:
                    s += a[i-1]*a[i]
                else:
                    s += a[i]
            else:
                a[i] = int(a[i])

        for i in range(len(b)):
            if b[i] in li:
                b[i] = d[b[i]]
                if i > 0 and b[i-1] not in k:
                    s += b[i-1]*b[i]
                else:
                    s += b[i]

            else:
                b[i] = int(b[i])
        ans = []
        while s != 0:
            i = int(math.log(s+0.1,10))
            m = s//k[i]
            s %= k[i]
            if m != 1:
                ans.append(m)
            ans.append(f[i])
        for i in ans:
            print(i,end="")
        print()
    

#B
def B():
    d = [(0,1),(0,-1),(1,0),(-1,0),(1,1),(-1,-1)]
    while 1:
        t,n = LI()
        if t == n == 0:
            
        f = defaultdict(lambda : 1)
        for i in range(n):
            x,y = LI()
            f[(x,y)] = 0
        x,y = LI()
        bfs = defaultdict(lambda : 1)
        q = deque()
        q.append((x,y,0))
        bfs[(x,y)] = 0
        ans = 1
        [MASK]
        print(ans)
    

#C
def C():
    

#D
def D():
    

#E
def E():
    

#F
def F():
    

#G
def G():
    

#H
def H():
    

#I
def I_():
    

#J
def J():
    

#Solve
if __name__ == "__main__":
    B()