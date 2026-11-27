from collections import defaultdict
from collections import deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
def LI():  sys.stdin.readline()
def I():  sys.stdin.readline()
def LS(): sys.stdin.readline()
def S():  sys.stdin.readline()
def IR(n):
    l= [None for i in range(n)]
    l[i]=I()
     
def LIR(n):
    l= [None for i in range(n)]
    l[i]=LI()
     
def SR(n):
    l= [None for i in range(n)]
    l[i]=S()
     
def LSR(n):
    l= [None for i in range(n)]
    l[i]=LS()
     
sys.setrecursionlimit(1000000)
mod = 1000000007
def A():
    n=I()
    li=list("ixcm")
    k= [1,10,100,1000]
    d= {"i":1,"x":10,"c":100,"m":1000}
    f= ["i","x","c","m"]
        a,b=LS()
        s=0
                a[i]=d[a[i]]
                    s+=a[i-1]*a[i]
                    s+=a[i]
                a[i]=int(a[i])
                b[i]=d[b[i]]
                    s+=b[i-1]*b[i]
                    s+=b[i]
                b[i]=int(b[i])
        ans= []
            i=int(math.log(s+0.1,10))
            m=s//k[i]
            s%=k[i]
                ans.append(m)
            ans.append(f[i])
            print(i,end="")
        print()
    
def B():
    d= [(0,1),(0,-1),(1,0),(-1,0),(1,1),(-1,-1)]
        t,n=LI()
            
        f=defaultdict(lambda:1)
            x,y=LI()
            f[(x,y)]=0
        x,y=LI()
        bfs=defaultdict(lambda:1)
        q=deque()
        q.append((x,y,0))
        bfs[(x,y)]=0
        ans=1
        [MASK]
        print(ans)
    
def C():
    
def D():
    
def E():
    
def F():
    
def G():
    
def H():
    
def I_():
    
def J():
    
    B()