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
readline=sys.stdin.readline
sys.setrecursionlimit(2000000)
alphabet="abcdefghijklmnopqrstuvwxyz"
numbers="0123456789"
mod=int(10**9+7)
inf=int(10**19)
        
        
        
        
            
        
 
        if(x!=self.P[x]):
            
        return self.P[x]
 
        return self.find(x)==self.find(y)
 
        if self.rank[x]<self.rank[y]:
            
        elif self.rank[y]<self.rank[x]:
            
        else:
            
            
 
        self.link(self.find(x),self.find(y))
 
        
        for a in range(self.n):
            S.add(self.find(a))
        return len(S)
    if b:print("yes")
    else:print("no")
    if b:print("Yes")
    else:print("No")
    if b:print("YES")
    else:print("NO")
    
    while now<a:
        
    return now==a
    
    for a in range(size):
        if (num>>(size-a-1))&1==1:
            
        else:
            
    return A
    
    for a in range(2,len(A)):
        
        if(mod_>0):
    return A
    if(n-r<0):return 0
    return (fac[n]*pow(fac[n-r],mod-2,mod)*pow(fac[r],mod-2,mod))%mod
    
    
    
    
    
    
    if(num>=(1<<size)):return False
    else:return num
    if n==0:return []
    
    
    
    for a in range(2,n+1):
        if A[a]:
            for b in range(a*2,n+1,a):
                
    
    for a in range(n+1):
        if(A[a]):ret.append(a)
    return ret
    if(num<=1):return False
    
    while i*i<=num:
       if(num%i==0):return False
       
    return True
    if bbool:return ret1
    else:return  ret2
    
    
    
    for a in range(n):
        
        if(a<n-1):
    return s
      
    
    while b * b <= n:
        while n % b == 0:
              
            
        
    if n > 1:
    return ret
    return x//abs(x)
    return list(map(int,input().split()))
    
    
    for a in A:
        if prev>=a:
            
        
    return f
    
    
    for a in A:
        if prev>a:
            
        
    return f
    
    
    
    for a in range(0,len(A)):
        for b in range(s,-1,-1):
            if b-A[a]>=0:
                
    return dp
    
    for edge in edges:
        if not edge.x==edge.y:
            ret.append(Edge(edge.y,edge.x,edge.val))
    return ret
    
        
    for edge in edges:
        G[edge.x].append([edge.val,edge.y])
    
    Q.put([0,start])
    while not Q.empty():
        
        if mincost[nowx]==inf:
            
            for cost,y in G[nowx]:
                
                Q.put([newcost,y])
    return mincost
            
    for a in range(V):
    for edge in edges:
        
    for k in range(V):
        for s in range(V):
            for t in range(V):
                if mincost[s][k]==inf or mincost[k][t]==inf:continue
                
    return mincost
    
    
    for _ in range(V):
        for edge in edges:
            if mincost[edge.x]==inf:continue
            
    return mincost
    
    for a in range(len(A)):
        
    return ret
    return abs(x1-x2)+abs(y1-y2)

        
        
            
        
        
        for edge in edges:
            self.G[edge.x].append({"x":edge.x,"y":edge.y,"cap":edge.val,"rev":len(self.G[edge.y])})
            self.G[edge.y].append({"x":edge.y,"y":edge.x,"cap":0,"rev":})
        if v==t:return f
        
        [MASK]
        return 0
        
        while True:
            
            
            if zouka==0:break
            
        return flow

V,E=inputintlist()
edges=[]
for e in range(E):
    edges.append(Edge(*inputintlist()))
ff=fordfulkerson(edges,V,0,V-1)
print(ff.maxflow())