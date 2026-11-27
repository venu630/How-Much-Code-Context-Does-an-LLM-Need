def examC():
      
    print(ans)
    return

def examD():
      
    print(ans)
    return

# 解説AC
def examE():
      
      
      
      
      
    for i in range(2*N):
           
          
        if c=="W":
              
              
        else:
              
              
          ;       
    [MASK]
    for i in range(2*N):
        if not i in W:
            continue
          
          
          
        for j in range(2*N):
            if not j in W:
                  
                continue
            if W[j]<=cur:
                  
              
    #for b in SB:
        #print(b)
    #print(SW)
    #print(SW,len(SW))

          
      
    for i in range(N):
          
          
    #print(dp)
    for i in range(N):
          
        for j in range(N):
              
                
                
            #if i==2 and j==4:
            #    print(w,SB[i][w],SW[j+1][w])
            #    print(b,SB[i][b],SW[j+1][b])
            #print(costb,costw,i,j)
            #input()
            if costb<0:
                  
                #print(i,j)
            if costw < 0:
                  
                #print(i,j)
              
      
    #for v in dp:
    #    print(v)
    print(ans)
    return

def examF():
      
    print(ans)
    return

from decimal import getcontext,Decimal as dec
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
_ep = dec("0.000000000001")
alphabet = [chr(ord('a') + i) for i in range(26)]
alphabet_convert = {chr(ord('a') + i): i for i in range(26)}

getcontext().prec = 28

sys.setrecursionlimit()

if __name__ == '__main__':
    examE()

"""
142
12 9 1445 0 1
asd dfg hj o o
aidn
"""