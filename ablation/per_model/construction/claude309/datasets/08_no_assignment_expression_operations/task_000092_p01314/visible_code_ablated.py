#!/usr/bin/env python3
from collections import defaultdict,deque
from heapq import heappush, heappop
from bisect import bisect_left, bisect_right
import sys, random, itertools, math
sys.setrecursionlimit()
input = sys.stdin.readline
sqrt = math.sqrt
def LI(): return list(map(int, input().split()))
def LF(): return list(map(float, input().split()))
def LI_(): return list(map(lambda x: int(x)-1, input().split()))
def II(): return int(input())
def IF(): return float(input())
def LS(): return list(map(list, input().split()))
def S(): return list(input().rstrip())
def IR(n): return [II() for _ in range(n)]
def LIR(n): return [LI() for _ in range(n)]
def FR(n): return [IF() for _ in range(n)]
def LFR(n): return [LI() for _ in range(n)]
def LIR_(n): return [LI_() for _ in range(n)]
def SR(n): return [S() for _ in range(n)]
def LSR(n): return [LS() for _ in range(n)]
mod = 1000000007
inf = float('INF')

#A
def A():
    [MASK]

    return

#B
def B():
    return

#C
def C():
    return

#D
def D():
    return

#E
def E():
        
      
      
          
          
    for r, c in rc:
          
          
      
    fldcs.sort()
      
    fldrs.sort()
      
      
      
    for k in range(R):
          
    for k in range(C):
          
    for k in range(K+1):
              
    for r, c in rc:
            
        if a == K:
              
        elif a == K + 1:
              
    print(ans)
    return

#F
def F():
       
      
            
      
      
      
    for u, v, l in uvl:
        if u == 0:
                
            full.append(v)
              
        elif v == 0:
                
              
            full.append(u)
        else:
              
              
              
    for i in range(n):
          
    for k in range(n):
        for i in range(n):
            for j in range(n):
                     
    
       
      
    for a, b in fulls:
            
              
           
    print(-1 if ans == inf else ans)
    return

#G
def G():
      
      
      
        
      
      
      
    for i in range(len(s)):
        if s[i] == "+":
              
        elif s[i] == "-":
              
        else:
              
              
    M_lis.sort()
    print(-sum(M_lis[:M_count]) + sum(M_lis[M_count:]))


    return

#H
def H():
    def f(t):
        return a * t + b * math.sin(c * t * math.pi)
        
          
      
    while 1:
              
          
        if abs(ft - 100) <= 10 ** (-6):
            print(t)
            return
        if ft > 100:
              
        if ft < 100:
              
    return

#Solve
if __name__ == '__main__':
    A()