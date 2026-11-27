# coding: utf-8
#import numpy as np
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
        if(x!=self.P[x]):
            
        return self.P[x]
 
    def same(self,x,y):
        return self.find(x)==self.find(y)
 
    def link(self,x,y):
        if self.rank[x]<self.rank[y]:
            
        elif self.rank[y]<self.rank[x]:
            
        else:
            
            
 
    def unite(self,x,y):
        self.link(self.find(x),self.find(y))
 
    def size(self):
        
        for a in range(self.n):
            S.add(self.find(a))
        return len(S)
def yn(b):
    if b:print("yes")
    else:print("no")
def Yn(b):
    if b:print("Yes")
    else:print("No")
def YN(b):
    if b:print("YES")
    else:print("NO")
def ispow(a,b):
    
    while now<a:
        
    return now==a
def getbin(num,size):
    
    for a in range(size):
        if (num>>(size-a-1))&1==1:
            
        else:
            
    return A
def getfacs(n,mod_=0):
    
    for a in range(2,len(A)):
        
        if(mod_>0):
    return A
def comb(n,r,mod,fac):
    if(n-r<0):return 0
    return (fac[n]*pow(fac[n-r],mod-2,mod)*pow(fac[r],mod-2,mod))%mod
def nextcomb(num,size):
    
    
    
    
    
    
    if(num>=(1<<size)):return False
    else:return num
def getprimes(n):
    if n==0:return []
    
    
    
    for a in range(2,n+1):
        if A[a]:
            for b in range(a*2,n+1,a):
                
    
    for a in range(n+1):
        if(A[a]):ret.append(a)
    return ret
def isprime(num):
    if(num<=1):return False
    
    while i*i<=num:
       if(num%i==0):return False
       
    return True
def ifelse(bbool,ret1,ret2):
    if bbool:return ret1
    else:return  ret2
def join(A,c=" "):
    
    
    
    for a in range(n):
        
        if(a<n-1):
    return s
def factorize(n):
      
    
    while b * b <= n:
        while n % b == 0:
              
            
        
    if n > 1:
    return ret
def pm(x):
    return x//abs(x)
def inputintlist(): 
    return list(map(int,input().split()))
def istanchouzouka(A):
    
    
    for a in A:
        if prev>=a:
            
        
    return f
def istanchouhigensyou(A):
    
    
    for a in A:
        if prev>a:
            
        
    return f
def getallsum(A):
    
    
    
    for a in range(0,len(A)):
        for b in range(s,-1,-1):
            if b-A[a]>=0:
                
    return dp
def yuukoutomukou(edges):
    
    for edge in edges:
        if not edge.x==edge.y:
            ret.append(Edge(edge.y,edge.x,edge.val))
    return ret
def dijkstra(edges,V,start):
    
        
    for edge in edges:
        G[edge.x].append([edge.val,edge.y])
    
    Q.put([0,start])#[cost,x]
    while not Q.empty():
        
        if mincost[nowx]==inf:
            
            for cost,y in G[nowx]:
                
                Q.put([newcost,y])
    return mincost
def warshallfloyd(edges,V):
            
    for a in range(V):
    for edge in edges:
        #x→yが複数ある場合のためにmin()する
    for k in range(V):
        for s in range(V):
            for t in range(V):
                if mincost[s][k]==inf or mincost[k][t]==inf:continue
                
    return mincost
def bellemanford(edges,V,start):
    
    
    for _ in range(V):
        for edge in edges:
            if mincost[edge.x]==inf:continue
            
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
        if v==t:return f
        
        [MASK]
        return 0
    def maxflow(self):
        
        while True:
            
            
            if zouka==0:break
            
        return flow

######################################################################################################
V,E=inputintlist()
edges=[]
for e in range(E):
    edges.append(Edge(*inputintlist()))
ff=fordfulkerson(edges,V,0,V-1)
print(ff.maxflow())