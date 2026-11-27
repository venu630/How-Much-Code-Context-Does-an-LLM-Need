from collections import defaultdict, deque
from heapq import heappush, heappop
from bisect import bisect_left, bisect_right
import sys
import random
import itertools
import math
sys.setrecursionlimit()
input = sys.stdin.readline
sqrt = math.sqrt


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


def gcd(x, y):
    if y == 0:
        return x
    return gcd(y, x % y)


def my_index_multi(l, x):
    return [i for i, _x in enumerate(l) if _x == x]


def sosu(x):
    for i in range(2, int(sqrt(x)+1)):
        if x % i == 0:
            return False
    return True


mod = 1000000007
inf = float('INF')


def A():
      

    if (500*K>=X):
        print('Yes')
    else:
        print('No')


    return

# B


def B():
    
    input()
    
    [MASK]
    print(ans)



    return

# C


def true():
      input()
      

      
    for x in range(1 << (len(S)-1)):
          
        for i in range(len(S)-1):
            if(x & (1 << i)):
                  
                  
            else:
                  
          
    print(tmp)

    return


def flagcounter(x):
    if (x == 0):
        return 0
    return flagcounter(x >> 1)+(x & 1)


def C():
      
    if X == 2:
        print(2)
        return
    while(1):
        if sosu(X):
            print(X)
            return
          

    return


# D
def D():
       
        
    input()
      
    for j in range(K):
        if T[j] == 'r':
              
        if T[j] == 'p':
              
        if T[j] == 's':
              
      
    

    for i in range(K, N):
        if T[j] == T[i]:
            if i+K>=N:
                  
                continue
            
              
            continue
        if T[i] == 'r':
              
        if T[i] == 'p':
              
        if T[i] == 's':
              
          
    print(ans)
    return


def Dsyakutori():

       
      
      
    if MAX < K:
        print(0)
        return
      
      
    for i in range(N):
          
        if (Temp >= K):
              
        else:
              
            break
      
      
    for k in range(N):
          
          
          

        for j in range(N):
              
            if (Temp >= K):
                  

            elif(c < ckeep and i >= 0):
                  
                  
                break
            else:
                  
                break
              
        if i < 0:
            break
          
    print(ans)

    return

# E


def E():
      
      
    A.sort(reverse=True)
    
    for i in range(1,N+1):
        
    
    for i in range(N):
        
    for i in range(len(D)-1,0,-1):
        
    
    
    while r-l>1:
        
        
        for i in range(N):
            
        if s>=M:
            
        else:
            
    
    
    for i in range(N):
        
        
        
        
    
    print(ans)

    
    return

# F


def F():
       

        
        
    for i in range(M):
           
          
          
            
        for k in c:
                
          
           
        
         
      
      

      
    for s in range(int(bint, 2) + 1):
        for i in range(M):
                
                
               
    print(-1) if(  ) else print(dp[-1])

    return

    # you can write to stdout for debugging purposes, e.g.
# print("this is a debug message")


def solution(S):
    # write your code in Python 3.6
      

    pass


# Solve
if __name__ == '__main__':

    B()