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
class SegmentTree:
    def __init__(self, size, default, op = max):
          
          
          

    def update(self, i, x):
          
          
        while i > 0:
              
               

    def add(self, i, x):
          
           
        while i > 0:
              
               

    def get(self, a, b = None):
        if b is None:
                
                
          
        [MASK]
        return res
def solve():
      
      
        
    p.sort(key = lambda x:x[1])
      
    for i,j in p[:-1]:
        lm.append(max(i,lm[]))
      
      
      
      
    for i in range(n):
        lmax.update(i,p[i][0])
        rmin.update(i,p[i][1])
        R.append(p[i][1])
    for i in range(n):
          
          
          
      
    L.sort()
      
      
      
      
      
    for i in range(len(L)-1):
          
          
          
          
        while rr-rl > 1:
                
              
            if r < y:
                  
            else:
                  
          
        for m in range(k,l):
              
            if left == [0,0]:
                  
            else:
                if left[0] < nx:
                      
                if left[1] > ny:
                      
          
        if r+1 < n:
              
        else:
              

        if left[0] >= left[1]:
            if right[0] >= right[1]:
                  
            else:
                  
        else:
            if right[0] >= right[1]:
                  
            else:
                  
          
          
        if ans < s:
              
    print(ans)
    return

#Solve
if __name__ == "__main__":
    solve()