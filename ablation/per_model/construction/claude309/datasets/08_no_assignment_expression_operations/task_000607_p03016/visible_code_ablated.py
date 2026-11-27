def examA():
    import numpy as np
    def powDetMod(n,arr,k,MOD=-1):
          
              
          
        for i in range(repeat):
              
            if MOD>0:
                for h in range(n):
                    for w in range(n):
                          
                     
        for i in range(repeat+1):
            if k&(1<<i)>0:
                  
                if MOD > 0:
                    for h in range(n):
                        for w in range(n):
                              
        return now
         
      
      
    [MASK]
    #print(C)
       
    for i in range(18):
          
          
          
          

      
    print(ans)
    return

def examB():
      
      
      
      
      
      
      
    for _ in range(N):
          
          
        if s=="R":
            if x<R[0]:   
            if x>R[1]:   
            if y<Y[0]:   
            if y>Y[1]:   
        elif s=="L":
            if x<L[0]:   
            if x>L[1]:   
            if y<Y[0]:   
            if y>Y[1]:   
        elif s=="U":
            if y<U[0]:   
            if y>U[1]:   
            if x<X[0]:   
            if x>X[1]:   
        elif s=="D":
            if y<D[0]:   
            if y>D[1]:   
            if x<X[0]:   
            if x>X[1]:   
    def calc_area(t):
          
          
        if x<=0 or y<=0:
            return 0
        return x*y
      
    for i in [0,1]:
        for j in [0,1]:
            if R[i] <= X[j]:
                    
                   
            if L[i] >= X[j]:
                    
                   
            if R[i] <= L[j]:
                      
                   

            if U[i] <= Y[j]:
                    
                   
            if D[i] >= Y[j]:
                    
                   
            if U[i] <= D[j]:
                      
                   

    print(ans)
    return

from decimal import Decimal as dec
import sys,bisect,itertools,heapq,math,random
from copy import deepcopy
from heapq import heappop,heappush,heapify
from collections import Counter,defaultdict,deque
read = sys.stdin.buffer.read
readline = sys.stdin.buffer.readline
readlines = sys.stdin.buffer.readlines
def I(): return int(input())
def LI(): return list(map(int,sys.stdin.readline().split()))
def DI(): return dec(input())
def LDI(): return list(map(dec,sys.stdin.readline().split()))
def LSI(): return list(map(str,sys.stdin.readline().split()))
def LS(): return sys.stdin.readline().split()
def SI(): return sys.stdin.readline().strip()
global mod,mod2,inf,alphabet,_ep
mod = 10**9 + 7
mod2 = 998244353
inf = 10**18
_ep = 10**(-12)
alphabet = [chr(ord('a') + i) for i in range(26)]

sys.setrecursionlimit()

if __name__ == '__main__':
    examA()

"""
142
12 9 1445 0 1
asd dfg hj o o
aidn
"""