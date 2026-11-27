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
return input().rstrip()
return [II() for _ in range(n)]
return [LI() for _ in range(n)]
return [IF() for _ in range(n)]
return [LI() for _ in range(n)]
return [LI_() for _ in range(n)]
return [S() for _ in range(n)]
return [LS() for _ in range(n)]
mod = 1000000007
inf = float("inf")

      
      
      
              
            
            
            
        [MASK]
        for l in range(lenb + 1):
              
              
            for r in range(lenc):
                if l == lenb:
                    break
                if b[l] == c[r] or b[l] == "?" or c[r] == "?":
                      
                    continue
                else:
                      
                    break
            if f:
                continue
                 

        for l in range(lena + 1):
              
              
            for r in range(lenc):
                if l == lena:
                    break
                if a[l] == c[r] or a[l] == "?" or c[r] == "?":
                      
                    continue
                else:
                      
                    break
            if f:
                continue
                 

          
        for l in range(lena + 1):
            for r in range(lenb + 1):
                    
                if dpab[l] != inf and dpbc[r] != inf:
                    if lr > lena:
                               
                    else:
                        if dpab[lr] != inf:
                            if dpbc[r] == lenb:
                                   
                            else:
                                   
        return res
          
         
         
         
         
         
         
    print(ans)





    return


if __name__ == '__main__':
    solve()