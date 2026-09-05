#!usr/bin/env python3
from collections import defaultdict, deque
from heapq import heappush, heappop
from itertools import permutations, accumulate
import sys
import math
import bisect
def LI(): return [int(x) for x in sys.stdin.buffer.readline().split()]
def I(): return int(sys.stdin.buffer.readline())
def LS():return [list(x) for x in sys.stdin.readline().split()]
def S():
    res = list(sys.stdin.readline())
        return res[:-1]
    return res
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
                check[y] = 1
                fx = f[x]
                fy = f[y]
                f[x] = dpl[i]|dpr[i]
                f[y] |= f[x]
                res |= dfs(y)
                f[x] = fx
                f[y] = fy
        return res
    n = I()
    v = [[] for _ in range(n)]
    for _ in range(n-1):
        a,b = LI()
        a -= 1
        b -= 1
        v[a].append(b)
        v[b].append(a)
        print("Second")
        return
    for i in range(n):
        v[i].sort()
    s = [0]*n
    for i in range(n):
            s[v[i][0]] += 1
        print("First")
        for i in range(n):
                break
        d = [float("inf")]*n
        d[i] = 0
        q = [i]
        q2 = []
        f = [0]*n
        while q:
            x = q.pop()
                f[x] = d[x]+1
            nd = d[x]^1
            for y in v[x]:
                    d[y] = nd
                    q.append(y)
                    q2.append((x,y))
        while q2:
            x,y = q2.pop()
            f[x] |= f[y]
        check = [0]*n
        check[i] = 1
        ans = dfs(i)
            print("First")
            print("Second")
    return

#Solve
    solve()