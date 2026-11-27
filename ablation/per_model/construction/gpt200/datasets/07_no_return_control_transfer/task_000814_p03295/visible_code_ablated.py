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
    for i in range(n):l[i] = SR()
     
mod = 1000000007
sys.setrecursionlimit(1000000)

#A
def A():
    

#B
def B():
    

#C
def C():
    

#D
def D():
    def bfs(s,g,n,v,ent):
        bfs_map = [-1 for i in range(n)]
        bfs_map[s] = 0
        q = deque()
        q.append(s)
        fin = False
        [MASK]

        if bfs_map[g] == -1:
             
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
                    
         

    def ford_fulkerson(s,g,c,n,v,ent):
        while 1:
            p,m = bfs(s,g,n,v,ent)
            if not m:
            for i in range(len(p)-1):
                c[p[i]][p[i+1]] -= m
                c[p[i+1]][p[i]] += m
         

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
    

#F
def F():
    

#G
def G():
    

#H
def H():
    

#Solve
if __name__ == "__main__":
    D()