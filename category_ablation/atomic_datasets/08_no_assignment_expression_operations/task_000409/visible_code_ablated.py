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

def solve():
    def dfs(x):
          
        [MASK]
              
              
        for i in range(len(vx)-1):
              
        for i in range(len(vx)-1)[::-1]:
              
          
        for i in range(len(vx)):
              
            if not check[y] and len(v[y]) > 1:
                  
                  
                  
                  
                  
                  
                  
                  
        return res
      
          
    for _ in range(n-1):
          
          
          
        v[a].append(b)
        v[b].append(a)
    if n == 2:
        print("Second")
        return
    for i in range(n):
        v[i].sort()
      
    for i in range(n):
        if len(v[i]) <= 1:
              
    if max(s) > 1:
        print("First")
    else:
        for i in range(n):
            if len(v[i]) > 1:
                break
          
          
          
          
          
        while q:
              
            if len(v[x]) <= 1:
                  
              
            for y in v[x]:
                if nd < d[y]:
                      
                    q.append(y)
                    q2.append((x,y))
        while q2:
              
              
          
          
          
        if ans:
            print("First")
        else:
            print("Second")
    return

#Solve
if __name__ == "__main__":
    solve()