
import sys

def input(): return sys.stdin.readline().strip()
def list2d(a, b, c): return [[c] * b for i in range(a)]
def list3d(a, b, c, d): return [[[d] * c for j in range(b)] for i in range(a)]
def list4d(a, b, c, d, e): return [[[[e] * d for j in range(c)] for j in range(b)] for i in range(a)]
def ceil(x, y=1): return int(-(-x // y))
def INT(): return int(input())
def MAP(): return map(int, input().split())
def LIST(N=None): return list(MAP()) if N is None else [INT() for i in range(N)]
def Yes(): print('Yes')
def No(): print('No')
def YES(): print('YES')
def NO(): print('NO')
sys.setrecursionlimit(  )
INF = 10 ** 18
MOD = 10 ** 9 + 7
EPS = 10 ** -8

def bisearch_max(mn, mx, func):
    """ 条件を満たす最大値を見つける二分探索(小数用) """

      
      
    while abs(ok-ng) > 10**-12:
            
        if func(mid):
              
        else:
              
    return ok

def dim2formula(a, b, c):
    from math import sqrt

    try:
        return (-b+sqrt(pow(b, 2)-4*a*c))/(2*a), (-b-sqrt(pow(b, 2)-4*a*c))/(2*a)
    except ValueError:
        return (None, None)

def calc1(a, b, c, d):
      
      
    return (a, b, c)

def calc2(x):
    return a*x**3 + b*x**2 + c*x + d

def check1(x):
      
    return res < 0

def check2(x):
      
    return res > 0

for _ in range(INT()):
         
        

           
         

    if ans1 is None:
        if a > 0:
                
        else:
                
        if abs(x) < EPS:
            pass
        elif x > 0:
              
        elif x < 0:
              
    else:
              
        if a > 0:
                
                
                
        else:
                
                
                

        [MASK]
    print(*ans)