#!/usr/bin/env python3
from collections import defaultdict
from collections import deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
import itertools
sys.setrecursionlimit()
stdin = sys.stdin
bisect_left = bisect.bisect_left
bisect_right = bisect.bisect_right
def LI(): return list(map(int, stdin.readline().split()))
def LF(): return list(map(float, stdin.readline().split()))
def LI_(): return list(map(lambda x: int(x)-1, stdin.readline().split()))
def II(): return int(stdin.readline())
def IF(): return float(stdin.readline())
def LS(): return list(map(list, stdin.readline().split()))
def S(): return list(stdin.readline().rstrip())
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
      
    for i in range(3):
        if s[i] == s[i + 1]:
            print("Bad")
            return
    print("Good")
    return

#B
def B():
       
            
      
      
    for i in lis:
        if abs(a) > abs(i):
              
    print(s-a)
    return

#C
def C():
    def gcd(a, b):
              
        while b:
                  
        return a
    def lcm(a, b):
        return a * b // gcd(a, b)
         
            
            
                
    print(b-a+1-(x+y-z))
    return

#D
def D():
      
      
    ab.sort(key=lambda x: x[1])
      
    for a, b in ab:
          
        if now <= b:
            continue
        print("No")
        return
    print("Yes")
    return

#E
def E():
       
    if k > (n - 1) * (n - 2) / 2:
        print(-1)
        return
                
          
    for i in range(n):
        if i != 1:
            a[i].append(1)
            a[1].append(i)
      
      
    [MASK]
      
      
    for num,i in enumerate(a):
        for l in i:
            if num < l:
                  
                ans.append((,))
    print(aa)
    for x, y in ans:
        print(x, y)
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
if __name__ == '__main__':
    E()