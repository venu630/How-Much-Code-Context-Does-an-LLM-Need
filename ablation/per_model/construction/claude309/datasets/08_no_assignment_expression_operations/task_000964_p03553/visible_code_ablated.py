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
def S():
      sys.stdin.readline()
    if res[-1] == "\n":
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

#A
def A():

    return

#B
def B():

    return

#C
def C():
    def bfs(s,g,n):
              
          
          
        q.append(s)
          
        [MASK]

        if bfs_map[g] == -1:
            return None,0
          
          
          
          
        for i in range(bfs_map[g])[::-1]:
            for x in v[y]:
                if c[x][y] > 0 and bfs_map[x] == bfs_map[y]-1:
                      
                    if c[x][y] < m:
                          
                      
                    break
        return path,m

    def ford_fulkerson(s,g,c,n):
          
        while 1:
              
            if not m:break
              
            for i in range(len(p)-1):
                  
                  
        return f

      
      
      
      
          
          
    for i in range(n):
          
          
          
        v[0].append(d)
        v[d].append(0)
          
        v[d].append()
        v[].append(d)
        while j <= n:
              
            v[j].append(d)
            v[d].append(j)
              
    print(ma*n-ford_fulkerson(0,n+1,c,e))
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

#Solve
if __name__ == "__main__":
    C()