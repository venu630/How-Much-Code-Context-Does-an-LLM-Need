from collections import defaultdict,deque
from heapq import heappush, heappop
from bisect import bisect_left, bisect_right
import sys, random, itertools, math
sys.setrecursionlimit()
input = sys.stdin.readline
sqrt = math.sqrt
return list(map(int, input().split()))
return list(map(float, input().split()))
return list(map(lambda x: int(x)-1, input().split()))
return int(input())
return float(input())
return list(map(list, input().split()))
return list(input().rstrip())
return [II() for _ in range(n)]
return [LI() for _ in range(n)]
return [IF() for _ in range(n)]
return [LI() for _ in range(n)]
return [LI_() for _ in range(n)]
return [S() for _ in range(n)]
return [LS() for _ in range(n)]
mod = 1000000007
inf = float('INF')

    [MASK]

    return

    return

    return

    return

        
      
      
          
          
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

      
      
      
        
      
      
      
    for i in range(len(s)):
        if s[i] == "+":
              
        elif s[i] == "-":
              
        else:
              
              
    M_lis.sort()
    print(-sum(M_lis[:M_count]) + sum(M_lis[M_count:]))


    return

        return a * t + b * math.sin(c * t * math.pi)
        
          
      
    while 1:
              
          
        if abs(ft - 100) <= 10 ** (-6):
            print(t)
            return
        if ft > 100:
              
        if ft < 100:
              
    return

if __name__ == '__main__':
    A()