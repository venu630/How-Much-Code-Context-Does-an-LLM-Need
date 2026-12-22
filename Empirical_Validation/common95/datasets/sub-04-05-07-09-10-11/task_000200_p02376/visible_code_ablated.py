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
        self.x=x
        self.y=y
        self.val=val
class unionfind():
    def __init__(self,n):
        self.n=n
        self.P=[a for a in range(n)]
        self.rank=[0]*n
    def find(self,x):
            self.P[x]=self.find(self.P[x])
         
    def same(self,x,y):
         
    def link(self,x,y):
            self.P[x]=y
            self.P[y]=x
            self.P[x]=y
            self.rank[y]+=1
    def unite(self,x,y):
        self.link(self.find(x),self.find(y))
    def size(self):
        S=set()
            S.add(self.find(a))
         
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
    now=b
        now*=b
     
def getbin(num,size):
    A=[0]*size
            A[a]=1
            A[a]=0
     
def getfacs(n,mod_=0):
    A=[1]*(n+1)
        A[a]=A[a-1]*a
        A[a]%=mod_
     
def comb(n,r,mod,fac):
     
     
def nextcomb(num,size):
    x=num&(-num)
    y=num+x
    z=num&(~y)
    z//=x
    z=z>>1
    num=(y|z)
     
     
def getprimes(n):
     
    A=[True]*(n+1)
    A[0]=False
    A[1]=False
                A[b]=False
    ret=[]
        ret.append(a)
     
def isprime(num):
     
    i=2
        
       i+=1
     
def ifelse(bbool,ret1,ret2):
     
     
def join(A,c=" "):
    n=len(A)
    A=list(map(str,A))
    s=""
        s+=A[a]
        s+=c
     
def factorize(n):
    b=2
    ret=defaultdict(int)
            n//=b
            ret[b]+=1
        b+=1
    ret[n]+=1
     
def pm(x):
     
def inputintlist(): 
     input()
def istanchouzouka(A):
    f=True
    prev=min(A)-1
            f=False
        prev=a
     
def istanchouhigensyou(A):
    f=True
    prev=min(A)-1
            f=False
        prev=a
     
def getallsum(A):
    s=sum(A)
    dp=defaultdict(int)
    dp[0]=1
                dp[b]+=dp[b-A[a]]
     
def yuukoutomukou(edges):
    ret=deepcopy(edges)
            ret.append(Edge(edge.y,edge.x,edge.val))
     
def dijkstra(edges,V,start):
    mincost=[inf]*V
    G=[[]for a in range(V)]
        G[edge.x].append([edge.val,edge.y])
    Q=PriorityQueue()
    Q.put([0,start])
        nowcost,nowx=Q.get()
            mincost[nowx]=nowcost
                newcost=nowcost+cost
                Q.put([newcost,y])
     
def warshallfloyd(edges,V):
    mincost=[[inf for b in range(V)]for a in range(V)]
    mincost[a][a]=0
        mincost[edge.x][edge.y]=min(mincost[edge.x][edge.y],edge.val)
                
                mincost[s][t]=min(mincost[s][t],mincost[s][k]+mincost[k][t])
     
def bellemanford(edges,V,start):
    mincost=[inf]*V
    mincost[start]=0
            
            mincost[edge.y]=min(mincost[edge.y],mincost[edge.x]+edge.val)
     
def ruisekiwa(A):
    ret=[0]*(len(A)+1)
        ret[a+1]=ret[a]+A[a]
     
def getmd(x1,y1,x2,y2):
     
class fordfulkerson():
    def __init__(self,edges,V,s,t):
        self.V=V
        self.used=[False]*V
        self.G=[[]for a in range(V)]
        self.s=s
        self.t=t
            self.G[edge.x].append({"x":edge.x,"y":edge.y,"cap":edge.val,"rev":len(self.G[edge.y])})
            self.G[edge.y].append({"x":edge.y,"y":edge.x,"cap":0,"rev":len(self.G[edge.x])-1})
    def dfs(self,v,t,f=inf):
         
        self.used[v]=True
        [MASK]
         
    def maxflow(self):
        flow=0
            self.used=[False]*V
            zouka=self.dfs(self.s,self.t)
            
            flow+=zouka
         
V,E=inputintlist()
edges=[]
    edges.append(Edge(*inputintlist()))
ff=fordfulkerson(edges,V,0,V-1)
print(ff.maxflow())