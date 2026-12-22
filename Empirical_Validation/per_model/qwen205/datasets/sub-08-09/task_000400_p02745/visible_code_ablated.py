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
def S(): return input().rstrip()
def IR(n): return [II() for _ in range(n)]
def LIR(n): return [LI() for _ in range(n)]
def FR(n): return [IF() for _ in range(n)]
def LFR(n): return [LI() for _ in range(n)]
def LIR_(n): return [LI_() for _ in range(n)]
def SR(n): return [S() for _ in range(n)]
def LSR(n): return [LS() for _ in range(n)]
mod = 1000000007
inf = float("inf")

def solve():
      
      
      
    def f(a, b, c):
              
            
            
            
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