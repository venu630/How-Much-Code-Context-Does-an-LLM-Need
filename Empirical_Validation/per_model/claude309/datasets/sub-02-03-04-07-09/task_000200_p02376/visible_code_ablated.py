import re
import math
from collections import defaultdict
from collections import deque
import collections
from fractions import Fraction
from queue import PriorityQueue
import itertools
from copy import deepcopy
import random
import time
import os
import sys
import datetime
from functools import lru_cache
from functools import reduce
sys.setrecursionlimit(2000000)
        self.x=x
        self.y=y
        self.val=val
        self.n=n
        self.P=[a for a in range(n)]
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
         
    print("yes")
    print("no")
    print("Yes")
    print("No")
    print("YES")
    print("NO")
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
    ret=[]
    for a in range(n+1):
        ret.append(a)
     
     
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
    ret=defaultdict(int)
    while b * b <= n:
        while n % b == 0:
            n //= b
            ret[b]+=1
        b+=1
    ret[n]+=1
     
     
     input()
    f=True
    prev=min(A)-1
    for a in A:
            f=False
        prev=a
     
    f=True
    prev=min(A)-1
    for a in A:
            f=False
        prev=a
     
    s=sum(A)
    dp=defaultdict(int)
    dp[0]=1
    for a in range(0,len(A)):
        for b in range(s,-1,-1):
                dp[b]+=dp[b-A[a]]
     
    ret=deepcopy(edges)
    for edge in edges:
            ret.append(Edge(edge.y,edge.x,edge.val))
     
    mincost=[inf]*V
    G=[[] for a in range(V)]
    for edge in edges:
        G[edge.x].append([edge.val,edge.y])
    Q=PriorityQueue()
    Q.put([0,start])
    while not Q.empty():
        nowcost,nowx=Q.get()
            mincost[nowx]=nowcost
            for cost,y in G[nowx]:
                newcost=nowcost+cost
                Q.put([newcost,y])
     
    mincost=[[inf for b in range(V)] for a in range(V)]
    for a in range(V):mincost[a][a]=0
    for edge in edges:
        mincost[edge.x][edge.y]=min(mincost[edge.x][edge.y],edge.val)
    for k in range(V):
        for s in range(V):
            for t in range(V):
                
                mincost[s][t]=min(mincost[s][t],mincost[s][k]+mincost[k][t])
     
    mincost=[inf]*V
    mincost[start]=0
    for _ in range(V):
        for edge in edges:
            
            mincost[edge.y]=min(mincost[edge.y],mincost[edge.x]+edge.val)
     
    ret=[0]*(len(A)+1)
    for a in range(len(A)):
        ret[a+1]=ret[a]+A[a]
     
     

        self.V=V
        self.used=[False]*V
        self.G=[[] for a in range(V)]
        self.s=s
        self.t=t
        for edge in edges:
            self.G[edge.x].append({"x":edge.x,"y":edge.y,"cap":edge.val,"rev":len(self.G[edge.y])})
            self.G[edge.y].append({"x":edge.y,"y":edge.x,"cap":0,"rev":len(self.G[edge.x])-1})
         
        self.used[v]=True
        [MASK]
         
        flow=0
        while True:
            self.used=[False]*V
            zouka=self.dfs(self.s,self.t)
            
            flow+=zouka
         

for e in range(E):
    edges.append(Edge(*inputintlist()))
print(ff.maxflow())