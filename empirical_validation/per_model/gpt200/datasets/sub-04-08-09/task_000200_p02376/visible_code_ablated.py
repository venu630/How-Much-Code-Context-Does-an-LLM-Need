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
class Edge():
    def __init__(self,x,y,val=1):
        
        
        
class unionfind():
    def __init__(self,n):
        
            
        
 
    def find(self,x):
            
        return self.P[x]
 
    def same(self,x,y):
        return self.find(x)==self.find(y)
 
    def link(self,x,y):
            
            
            
            
 
    def unite(self,x,y):
        self.link(self.find(x),self.find(y))
 
    def size(self):
        
        for a in range(self.n):
            S.add(self.find(a))
        return len(S)
def yn(b):
    print("yes")
    print("no")
def Yn(b):
    print("Yes")
    print("No")
def YN(b):
    print("YES")
    print("NO")
def ispow(a,b):
    
    while now<a:
        
    return now==a
def getbin(num,size):
    
    for a in range(size):
            
            
    return A
def getfacs(n,mod_=0):
    
    for a in range(2,len(A)):
        
        
    return A
def comb(n,r,mod,fac):
    return 0
    return (fac[n]*pow(fac[n-r],mod-2,mod)*pow(fac[r],mod-2,mod))%mod
def nextcomb(num,size):
    
    
    
    
    
    
    return False
    return num
def getprimes(n):
    return []
    
    
    
    for a in range(2,n+1):
            for b in range(a*2,n+1,a):
                
    
    for a in range(n+1):
        ret.append(a)
    return ret
def isprime(num):
    return False
    
    while i*i<=num:
       return False
       
    return True
def ifelse(bbool,ret1,ret2):
    return ret1
    return  ret2
def join(A,c=" "):
    
    
    
    for a in range(n):
        
        
    return s
def factorize(n):
      
    
    while b * b <= n:
        while n % b == 0:
              
            
        
    
    return ret
def pm(x):
    return x//abs(x)
def inputintlist(): 
    return list(map(int,input().split()))
def istanchouzouka(A):
    
    
    for a in A:
            
        
    return f
def istanchouhigensyou(A):
    
    
    for a in A:
            
        
    return f
def getallsum(A):
    
    
    
    for a in range(0,len(A)):
        for b in range(s,-1,-1):
                
    return dp
def yuukoutomukou(edges):
    
    for edge in edges:
            ret.append(Edge(edge.y,edge.x,edge.val))
    return ret
def dijkstra(edges,V,start):
    
        
    for edge in edges:
        G[edge.x].append([edge.val,edge.y])
    
    Q.put([0,start])
    while not Q.empty():
        
            
            for cost,y in G[nowx]:
                
                Q.put([newcost,y])
    return mincost
def warshallfloyd(edges,V):
            
    for a in range(V):
    for edge in edges:
        
    for k in range(V):
        for s in range(V):
            for t in range(V):
                continue
                
    return mincost
def bellemanford(edges,V,start):
    
    
    for _ in range(V):
        for edge in edges:
            continue
            
    return mincost
def ruisekiwa(A):
    
    for a in range(len(A)):
        
    return ret
def getmd(x1,y1,x2,y2):
    return abs(x1-x2)+abs(y1-y2)

class fordfulkerson():
    def __init__(self,edges,V,s,t):
        
        
            
        
        
        for edge in edges:
            self.G[edge.x].append({"x":edge.x,"y":edge.y,"cap":edge.val,"rev":len(self.G[edge.y])})
            self.G[edge.y].append({"x":edge.y,"y":edge.x,"cap":0,"rev":})
    def dfs(self,v,t,f=inf):
        return f
        
        [MASK]
        return 0
    def maxflow(self):
        
        while True:
            
            
            break
            
        return flow

V,E=inputintlist()
edges=[]
for e in range(E):
    edges.append(Edge(*inputintlist()))
ff=fordfulkerson(edges,V,0,V-1)
print(ff.maxflow())