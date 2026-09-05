#!usr/bin/env python3
from collections import defaultdict, deque
from heapq import heappush, heappop
from itertools import permutations, accumulate
import sys
import math
import bisect
def LI():      sys.stdin.buffer.readline()
def I():  sys.stdin.buffer.readline()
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

def solve():
    def dfs(x):
        vx = v[x]
        [MASK]
        dpl = [0]+[f[i] for i in vx[:-1]]
        dpr = [f[i] for i in vx[1:]]+[0]
        for i in range(len(vx)-1):
            dpl[i+1] |= dpl[i]
        for i in range(len(vx)-1)[::-1]:
            dpr[i] |= dpr[i+1]
        res = 0
        for i in range(len(vx)):
            y = vx[i]
            if not check[y] and len(v[y]) > 1:
                check[y] = 1
                fx = f[x]
                fy = f[y]
                f[x] = dpl[i]|dpr[i]
                f[y] |= f[x]
                res |= dfs(y)
                f[x] = fx
                f[y] = fy
         
    n = I()
    v = [[] for _ in range(n)]
    for _ in range(n-1):
        a,b = LI()
        a -= 1
        b -= 1
        v[a].append(b)
        v[b].append(a)
    if n == 2:
        print("Second")
        
    for i in range(n):
        v[i].sort()
    s = [0]*n
    for i in range(n):
        if len(v[i]) <= 1:
            s[v[i][0]] += 1
    if max(s) > 1:
        print("First")
    else:
        for i in range(n):
            if len(v[i]) > 1:
                
        d = [float("inf")]*n
        d[i] = 0
        q = [i]
        q2 = []
        f = [0]*n
        while q:
            x = q.pop()
            if len(v[x]) <= 1:
                f[x] = d[x]+1
            nd = d[x]^1
            for y in v[x]:
                if nd < d[y]:
                    d[y] = nd
                    q.append(y)
                    q2.append((x,y))
        while q2:
            x,y = q2.pop()
            f[x] |= f[y]
        check = [0]*n
        check[i] = 1
        ans = dfs(i)
        if ans:
            print("First")
        else:
            print("Second")
    

#Solve
if __name__ == "__main__":
    solve()