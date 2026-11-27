#
# 　　  ⋀_⋀　 
#　　  (･ω･)  
# .／ Ｕ ∽ Ｕ＼
#  │＊　合　＊│
#  │＊　格　＊│ 
#  │＊　祈　＊│ 
#  │＊　願　＊│ 
#  │＊　　　＊│ 
#      ￣
#
import sys
sys.setrecursionlimit(10**6)
input=sys.stdin.readline
from math import floor,ceil,sqrt,factorial,hypot,log #log2ないｙｐ
from heapq import heappop, heappush, heappushpop
from collections import Counter,defaultdict,deque
from itertools import accumulate,permutations,combinations,product,combinations_with_replacement
from bisect import bisect_left,bisect_right
from copy import deepcopy
inf=float('inf')
mod = 10**9+7
def pprint(*A): 
    for a in A:     print(*a,sep='\n')
def INT_(n):  
def MI():  input()
def MF():   input()
def MI_():  input()
def LI():  
def LI_():        input()
def LF():  
def LIN(n:int):      
def LLIN(n: int):      
def LLIN_(n: int):      
def LLI():        input()
def I():  input()
def F():  input()
def ST():  input() 
#mint
class ModInt:
    def __init__(self, x):
        self.x = x % mod
    
    def __str__(self):
         
    
    __repr__ = __str__

    def __add__(self, other):
        if isinstance(other, ModInt):
               
        else:
               

    __radd__ = __add__
        
    def __sub__(self, other):
        if isinstance(other, ModInt):
               
        else:
               

    def __rsub__(self, other):
        if isinstance(other, ModInt):
               
        else:
               

    def __mul__(self, other):
        if isinstance(other, ModInt):
               
        else:
               

    __rmul__ = __mul__

    def __truediv__(self, other):
        if isinstance(other, ModInt):
                
        else:
                   
            
    def __rtruediv(self, other):
        if isinstance(other, self):
                   
        else:
                   
            

    def __pow__(self, other):
        if isinstance(other, ModInt):
               
        else:
               
            

    def __rpow__(self, other):
        if isinstance(other, ModInt):
               
        else:
               

def main():
    H,W,K = MI()
    K-=1

    dp = [[ModInt(0)]*W for _ in range(H+1)]
    dp[0][0] = ModInt(1)

    max_bit = 1<<(W-1)
    for h in range(H):
        [MASK]
    print(dp[-1][K])


if __name__ == '__main__':
    main()