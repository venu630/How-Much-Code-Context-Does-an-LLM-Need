from collections import defaultdict,deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
def LI(): return [int(x) for x in sys.stdin.readline().split()]
def I(): return int(sys.stdin.readline())
def LS():return [list(x) for x in sys.stdin.readline().split()]
def S(): return list(sys.stdin.readline())[:-1]
def IR(n):
    return [I() for i in range(n)]
def LIR(n):
    return [LI() for i in range(n)]
def SR(n):
    return [S() for i in range(n)]
def LSR(n):
    return [LS() for i in range(n)]

sys.setrecursionlimit(1000000)
mod = 1000000007

def A():
      
      
      
    for y in range(h):
        for x in range(w):
            if s[y][x] == "B":
                for y_ in range(h):
                    for x_ in range(w):
                        if s[y_][x_] == "B":
                               
    print(ans)
    return

def B():

    def quickhull(l,r,s,k,il,ir):
        if not s:
            return
          
          
          
        for x,y in s:
              
              
            if cro > 0:
                su.append((x,y)) 
            elif cro < 0:
                sd.append((x,y)) 

           

        if su:
              
              
            for i in range(1,len(su)):
                  
                if c*d_ < c_*d:
                      
                      
               
            k.append((tuple(p),i)) 
              
              
              
              
            for x,y in su:
                  
                  
                  
                if cro_b >= 0 and cro_c >= 0: 
                    continue
                else:
                    if cro_b < 0:
                        s1.append((x,y))
                    elif cro_c < 0:
                        s2.append((x,y))
            quickhull(l,p,s1,k,il,i) 
            quickhull(r,p,s2,k,ir,i) 

        if sd:
              
              
            for i in range(1,len(sd)):
                  
                if c*d_ < c_*d:
                      
                      
              
            k.append((tuple(p),i)) 
              
              
              
              
            for x,y in sd:
                  
                  
                  
                if cro_b <= 0 and cro_c <= 0: 
                    continue
                else:
                    if cro_b > 0:
                        s1.append((x,y))
                    elif cro_c > 0:
                        s2.append((x,y))
            quickhull(l,p,s1,k,il,i) 
            quickhull(p,r,s2,k,i,ir) 
        k.sort(key = lambda x:x[1])
        return tuple(zip(*k))[0]

    def cross(a,b): 
        return a[0]*b[1]-a[1]*b[0]

    def direction(l,r,p): 
          
          
        return (a*(p[0]-l[0])+b*(p[1]-l[1]))**2, a**2+b**2 

    def manh(x,y):
        return abs(x[0]-y[0])+abs(x[1]-y[1])
      
      
      
    for y in range(h):
        for x in range(w):
            if c[y][x] == "B":
                s.append([x,y])
      
    [MASK]
    return

def C():
      

    return

def D():
      

    return

def E():
      

    return

def F():
      

    return

def G():
      

    return

def H():
      

    return

def I_():
      

    return

def J():
      

    return

if __name__ == "__main__":
    B()