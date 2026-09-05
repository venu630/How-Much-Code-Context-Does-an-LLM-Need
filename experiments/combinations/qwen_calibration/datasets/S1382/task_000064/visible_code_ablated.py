from collections import defaultdict,deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
    
 
    
    res=list()
    if res[-1] == "\n":
         
     
        
        
        
        

sys.setrecursionlimit(1000000)


    n=I()
    a=LI()
    s=sum([i%2for i in a])
    if s in (0,n):
        
    else:
        
    

    n,Q,L,R=LI()
    a=LI()
    a.sort()
    query=LIR(Q)
    l=-1
    r=n
    while r-l > 1:
        m= (l+r)>>1
        am=a[m]
        for q,x,s,t in query:
            if q == 1:
                if am < x:
                    
                am+=s
                am*=t
            else:
                if am > x:
                    
                am-=s
                if am < 0:
                    am=-((-am)//t)
                else:
                    am//=t
        if am < L:
            l=m
        else:
            r=m
    left=r
    l=0
    r=n
    while r-l > 1:
        m= (l+r)>>1
        am=a[m]
        for q,x,s,t in query:
            [MASK]
        if am <= R:
            l=m
        else:
            r=m
    
    

    n=I()

    

    n=I()

    

    n=I()

    

    n=I()

    

    n=I()

    

    n=I()

    

    n=I()

    

    n=I()

    

if __name__ == "__main__":
    B()