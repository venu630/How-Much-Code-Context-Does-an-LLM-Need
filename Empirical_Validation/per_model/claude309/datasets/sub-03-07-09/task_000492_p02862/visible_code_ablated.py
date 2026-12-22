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
readline=sys.stdin.readline
sys.setrecursionlimit(2000)
alphabet="abcdefghijklmnopqrstuvwxyz"
mod=int(10**9+7)
inf=int(10**20)
week=["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"]
    if b:
        print("yes")
    else:
        print("no")
    if b:
        print("Yes")
    else:
        print("No")
    if b:
        print("YES")
    else:
        print("NO")
        self.n=n
        self.P=[a for a in range(N)]
        self.rank=[0]*n
 
        if(x!=self.P[x]):self.P[x]=self.find(self.P[x])
         
 
         
 
        if self.rank[x]<self.rank[y]:
            self.P[x]=y
        elif self.rank[y]<self.rank[x]:
            self.P[y]=x
        else:
            self.P[x]=y
            self.rank[y]+=1
 
        self.link(self.find(x),self.find(y))
 
        S=set()
        for a in range(self.n):
            S.add(self.find(a))
         

    now=b
    while now<a:
        now*=b
    if now==a: 
    else: 
    A=[0]*size
    for a in range(size):
        if (num>>(size-a-1))&1==1:
            A[a]=1
        else:
            A[a]=0
     
    A=[1]*(n+1)
    for a in range(2,len(A)):
        A[a]=A[a-1]*a
        if(mod>0):A[a]%=mod_
     
    if(n-r<0): 
     
    x=num&(-num)
    y=num+x
    z=num&(~y)
    z//=x
    z=z>>1
    num=(y|z)
    if(num>=(1<<size)): 
    else:
         
    A=[True]*(n+1)
    A[0]=False
    A[1]=False
    for a in range(2,n+1):
        if A[a]:
            for b in range(a*2,n+1,a):
                A[b]=False
    if(type=="bool"): 
    B=[]
    for a in range(n+1):
        if(A[a]):B.append(a)
     
    if(num<=2): 
    i=2
    while i*i<=num:
       if(num%i==0): 
       i+=1
     
    if a: 
    else:  
    n=len(A)
    A=list(map(str,A))
    s=""
    for a in range(n):
        s+=A[a]
        if(a<n-1):s+=c
     
    b = 2
    list_ = []
    while b * b <= n:
        while n % b == 0:
            n //= b
            list_.append(b)
        b+=1
    if n > 1:list_.append(n)
    if type_=="dict":
        dic={}
        for a in list_:
            if a in dic:
                dic[a]+=1
            else:
                dic[a]=1
         
    elif type_=="list":
         
    else:
         
     
     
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
readline=sys.stdin.readline
sys.setrecursionlimit(2000)
alphabet="abcdefghijklmnopqrstuvwxyz"
mod=int(10**9+7)
inf=int(10**20)
    if b:
        print("yes")
    else:
        print("no")
    if b:
        print("Yes")
    else:
        print("No")
    if b:
        print("YES")
    else:
        print("NO")
        self.n=n
        self.P=[a for a in range(N)]
        self.rank=[0]*n
 
        if(x!=self.P[x]):self.P[x]=self.find(self.P[x])
         
 
         
 
        if self.rank[x]<self.rank[y]:
            self.P[x]=y
        elif self.rank[y]<self.rank[x]:
            self.P[y]=x
        else:
            self.P[x]=y
            self.rank[y]+=1
 
        self.link(self.find(x),self.find(y))
 
        S=set()
        for a in range(self.n):
            S.add(self.find(a))
         

    now=b
    while now<a:
        now*=b
    if now==a: 
    else: 
    A=[0]*size
    for a in range(size):
        if (num>>(size-a-1))&1==1:
            A[a]=1
        else:
            A[a]=0
     
    A=[1]*(n+1)
    for a in range(2,len(A)):
        A[a]=A[a-1]*a
        if(mod>0):A[a]%=mod_
     
    if(n-r<0): 
     
    x=num&(-num)
    y=num+x
    z=num&(~y)
    z//=x
    z=z>>1
    num=(y|z)
    if(num>=(1<<size)): 
    else:
         
    A=[True]*(n+1)
    A[0]=False
    A[1]=False
    for a in range(2,n+1):
        if A[a]:
            for b in range(a*2,n+1,a):
                A[b]=False
    if(type=="bool"): 
    B=[]
    for a in range(n+1):
        if(A[a]):B.append(a)
     
    if(num<=2): 
    i=2
    while i*i<=num:
       if(num%i==0): 
       i+=1
     
    if a: 
    else:  
    n=len(A)
    A=list(map(str,A))
    s=""
    for a in range(n):
        s+=A[a]
        if(a<n-1):s+=c
     
    b = 2
    list_ = []
    while b * b <= n:
        while n % b == 0:
            n //= b
            list_.append(b)
        b+=1
    if n > 1:list_.append(n)
    if type_=="dict":
        dic={}
        for a in list_:
            if a in dic:
                dic[a]+=1
            else:
                dic[a]=1
         
    elif type_=="list":
         
    else:
         
     
     


main()