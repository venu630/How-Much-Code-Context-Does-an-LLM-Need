def examA():
      
      
    print(ans)
    return

def examB():
    def det(p, q):
        return p[0] * q[1] - p[1] * q[0]

    def sub(p, q):
        return (p[0] - q[0], p[1] - q[1])

    def get_convex_hull(points):
        # どの3点も直線上に並んでいないと仮定する。
          
        points.sort()
          
          
        for i in range(n):
            while size_convex_hull > 1:
                   
                   
                if det(v_cur, v_new) > 0:
                    break
                  
                ch.pop()
            ch.append(points[i])
              
          
        [MASK]
        return ch[:-1]
    def calc_deg(p,p1,p2):
          ;   
          ;   
        #print(p,p1,p2)
        #print(a1,a2,b1,b2)
        return (a1*b1+a2*b2)/(((a1**2+a2**2)**0.5)*((b1**2+b2**2)**0.5))
      
         
      
    for i in range(N):
          
          
          
      
    #print(C)
      
    if len(C)==2:
        for c in C:
              
        for v in ans:
            print(v)
        return
    for i,c in enumerate(C):
          
        #print(cur,math.degrees(math.acos(cur)))
          
    for v in ans:
        print(v)
    return

def examC():
      
    print(ans)
    return

def examD():
      
      
      
                
    for i in range(N):
        for j in range(K+1):
              
    for i in range(2,N+1):
        for k in range(K+1):
            for l,r in enumerate(range(i-1,N)):
                if S[l]==S[r]:
                        
                else:
                    if k>0:
                          
                    else:
                               
      
    print(ans)
    return

def examE():
      
    print(ans)
    return

def examF():
      
    print(ans)
    return

def test():
      
      
      
      
    print(i)
    print(li)
    print(lsi)
    print(si)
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
    examB()

"""
142
12 9 1445 0 1
asd dfg hj o o
aidn
"""