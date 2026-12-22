    X,Y=map(int,input().split())
    [MASK]



import re
import math
import itertools
from copy import deepcopy
import random
from heapq import heappop,heappush
import time
import os
import queue
import sys
import datetime
from functools import lru_cache
sys.setrecursionlimit(2000)
        print("yes")
        print("no")
        print("Yes")
        print("No")
        print("YES")
        print("NO")
        self.n=n
        self.P=[a for a in range(N)]
        self.rank=[0]*n
 
        self.P[x]=self.find(self.P[x])
         
 
         
 
            self.P[x]=y
            self.P[y]=x
            self.P[x]=y
            self.rank[y]+=1
 
        self.link(self.find(x),self.find(y))
 
        S=set()
        for a in range(self.n):
            S.add(self.find(a))
         

    now=b
    while now<a:
        now*=b
     
     
    A=[0]*size
    for a in range(size):
            A[a]=1
            A[a]=0
     
    A=[1]*(n+1)
    for a in range(2,len(A)):
        A[a]=A[a-1]*a
        A[a]%=mod_
     
     
     
    x=num&(-num)
    y=num+x
    z=num&(~y)
    z//=x
    z=z>>1
    num=(y|z)
     
         
    A=[True]*(n+1)
    A[0]=False
    A[1]=False
    for a in range(2,n+1):
            for b in range(a*2,n+1,a):
                A[b]=False
     
    B=[]
    for a in range(n+1):
        B.append(a)
     
     
    i=2
    while i*i<=num:
        
       i+=1
     
     
      
    n=len(A)
    A=list(map(str,A))
    s=""
    for a in range(n):
        s+=A[a]
        s+=c
     
    b = 2
    list_ = []
    while b * b <= n:
        while n % b == 0:
            n //= b
            list_.append(b)
        b+=1
    list_.append(n)
        dic={}
        for a in list_:
                dic[a]+=1
                dic[a]=1
         
         
         
     
     
import re
import math
import itertools
from copy import deepcopy
import random
from heapq import heappop,heappush
import time
import os
import queue
import sys
import datetime
from functools import lru_cache
sys.setrecursionlimit(2000)
        print("yes")
        print("no")
        print("Yes")
        print("No")
        print("YES")
        print("NO")
        self.n=n
        self.P=[a for a in range(N)]
        self.rank=[0]*n
 
        self.P[x]=self.find(self.P[x])
         
 
         
 
            self.P[x]=y
            self.P[y]=x
            self.P[x]=y
            self.rank[y]+=1
 
        self.link(self.find(x),self.find(y))
 
        S=set()
        for a in range(self.n):
            S.add(self.find(a))
         

    now=b
    while now<a:
        now*=b
     
     
    A=[0]*size
    for a in range(size):
            A[a]=1
            A[a]=0
     
    A=[1]*(n+1)
    for a in range(2,len(A)):
        A[a]=A[a-1]*a
        A[a]%=mod_
     
     
     
    x=num&(-num)
    y=num+x
    z=num&(~y)
    z//=x
    z=z>>1
    num=(y|z)
     
         
    A=[True]*(n+1)
    A[0]=False
    A[1]=False
    for a in range(2,n+1):
            for b in range(a*2,n+1,a):
                A[b]=False
     
    B=[]
    for a in range(n+1):
        B.append(a)
     
     
    i=2
    while i*i<=num:
        
       i+=1
     
     
      
    n=len(A)
    A=list(map(str,A))
    s=""
    for a in range(n):
        s+=A[a]
        s+=c
     
    b = 2
    list_ = []
    while b * b <= n:
        while n % b == 0:
            n //= b
            list_.append(b)
        b+=1
    list_.append(n)
        dic={}
        for a in list_:
                dic[a]+=1
                dic[a]=1
         
         
         
     
     


main()