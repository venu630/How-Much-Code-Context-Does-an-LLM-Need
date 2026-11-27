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
    for i in range(n):l[i] = SR()
    return l
mod = 1000000007
sys.setrecursionlimit(1000000)

#A
def A():
    return

#B
def B():
    return

#C
def C():
    return

#D
def D():
    def bfs(s,g,n,v,ent):
        bfs_map = [-1 for i in range(n)]
        bfs_map[s] = 0
        q = deque()
        q.append(s)
        fin = False
            q.append(s)
            fin = False
            while q:
                x = q.popleft()
                for y in v[x]:
                    if bfs_map[y] == -1 and c[x][y] > 0:
                        bfs_map[y] = bfs_map[x] + 1
                        q.append(y)
            if bfs_map[g] == -1:
                return [None,0]
            path = [None for i in range(bfs_map[g]+1)]
            m = float("inf")
            path[bfs_map[g]] = g
            y = g
            for i in range(bfs_map[g])[::-1]:
                for x in ent[y]:
                    if c[x][y] > 0 and bfs_map[x] == bfs_map[y]-1:
                        path[i] = x
                        if c[x][y] < m:
                            m = c[x][y]
                        y = x
                        break
            return [path,m]

        if bfs_map[g] == -1:
            return [None,0]
        path = [None for i in range(bfs_map[g]+1)]
        m = float("inf")
        path[bfs_map[g]] = g
        y = g
        for i in range(bfs_map[g])[::-1]:
            for x in ent[y]:
                if c[x][y] > 0 and bfs_map[x] == bfs_map[y]-1:
                    path[i] = x
                    if c[x][y] < m:
                        m = c[x][y]
                    y = x
                    break
        return [path,m]

    def ford_fulkerson(s,g,c,n,v,ent):
        while 1:
            p,m = bfs(s,g,n,v,ent)
            if not m:break
            for i in range(len(p)-1):
                c[p[i]][p[i+1]] -= m
                c[p[i+1]][p[i]] += m
        return sum(c[g])

    n,m = LI()
    c = [[1 if j == i+1 else 0 for j in range(n+2)] for i in range(n+2)]
    c[0] = [0 for i in range(n+2)]
    c[-1] = [0 for i in range(n+2)]
    c[-2] = [0 for i in range(n+2)]
    ent = [[i-1] for i in range(n+2)]
    v = [[i+1] for i in range(n+2)]
    ent[0] = []
    ent[1] = []
    ent[-1] = []
    v[0] = []
    v[-1] = []
    v[n] = []
    for i in range(m):
        a,b = LI()
        c[0][a] = 1
        c[b][n+1] = 1
        v[0].append(a)
        v[b].append(n+1)
        ent[a].append(0)
        ent[n+1].append(b)
    print(ford_fulkerson(0,n+1,c,n+2,v,ent))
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

#Solve
if __name__ == "__main__":
    D()
