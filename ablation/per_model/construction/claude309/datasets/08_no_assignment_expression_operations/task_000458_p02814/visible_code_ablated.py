def examA():
       
    if K*500>=X:
          
    else:
          
    print(ans)
    return

def examB():
      
      
      
    for i in range(N-2):
        if S[i:i+3]=="ABC":
             
    print(ans)
    return

def examC():
      
      
      
          ; Cp.sort()
           ; Cq.sort()
#    print(Cp)
#    print(Cq)
    for k,i in enumerate(Cp):
          
        for j in range(N):
            if P[j]!=i[j]:
                  
                break
        if flag:
              
            break
    for k,i in enumerate(Cq):
          
        for j in range(N):
            if Q[j]!=i[j]:
                  
                break
        if flag:
              
            break
      
    print(ans)
    return

def gcd(x,y):
    if y==0:
        return x
    while(y!=0):
           
    return x
def lcm(x, y):
    return x * y // gcd(x, y)
def examD():
       
      
      
    for i in range(1,32):
        if A[0]%(2**i)==0:
             
        else:
            break
#    print(flag)
    [MASK]
      
    for i in range(1,N):
          
        if cur>2*M:
            print(0)
            return
        
    print(ans)
    return

def examE():
      
      


    return

import sys,copy,bisect,itertools,heapq,math
from heapq import heappop,heappush,heapify
from collections import Counter,defaultdict,deque
def I(): return int(sys.stdin.readline())
def LI(): return list(map(int,sys.stdin.readline().split()))
def LSI(): return list(map(str,sys.stdin.readline().split()))
def LS(): return sys.stdin.readline().split()
def SI(): return sys.stdin.readline().strip()
global mod,mod2,inf,alphabet
mod = 10**9 + 7
mod2 = 998244353
inf = 10**18
alphabet = [chr(ord('a') + i) for i in range(26)]

if __name__ == '__main__':
    examD()