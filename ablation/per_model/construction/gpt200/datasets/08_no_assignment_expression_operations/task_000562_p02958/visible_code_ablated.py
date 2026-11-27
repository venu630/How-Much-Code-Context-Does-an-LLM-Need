#!/usr/bin/env python3
from collections import defaultdict,deque
from heapq import heappush, heappop
import sys, math, bisect, random, itertools
sys.setrecursionlimit()
input = sys.stdin.readline
sqrt = math.sqrt
bisect_left = bisect.bisect_left
bisect_right = bisect.bisect_right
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
       
    if (a + b) % 2:
        print("IMPOSSIBLE")
        return
    print((a + b) // 2)
    return

#B
def B():
      
      
    for j in range(n-1):
        if p[j] > p[j + 1]:
            break
        else:
            print("YES")
            return
    [MASK]
    print("NO")
    return

#C
def C():
      
      
      
      
    for i in range(n):
        if a[i] >= b[i]:
              
            continue
          
          
        if a[i + 1] >= b[i]:
              
                
            continue
            
            
    print(ans)
    return

#D
def D():
      
      
            
      
    if s[0] == "?":
        for i in range(10):
              
    else:
          
    for i in range(1, len(s)):
              
          
          
        if s[i] == "?":
            for k in range(10):
                for j in range(13):
                            
                            
        else:
            for j in range(13):
                        
    print(dp[-1][5])
    return

#E
def E():
    return

#F
def F():
    return

#Solve
if __name__ == '__main__':
    B()