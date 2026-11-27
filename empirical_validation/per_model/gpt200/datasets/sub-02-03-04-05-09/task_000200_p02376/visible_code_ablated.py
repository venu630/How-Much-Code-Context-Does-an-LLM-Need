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
        return self.P[x]
 
        return self.find(x)==self.find(y)
 
            self.P[x]=y
            self.P[y]=x
            self.P[x]=y
            self.rank[y]+=1
 
        self.link(self.find(x),self.find(y))
 
        S=set()
            S.add(self.find(a))
        return len(S)
    print("yes")
    print("no")
    print("Yes")
    print("No")
    print("YES")
    print("NO")
    now=b
        now*=b
    return now==a
    A=[0]*size
            A[a]=1
            A[a]=0
    return A
    A=[1]*(n+1)
        A[a]=A[a-1]*a
        A[a]%=mod_
    return A
    return 0
    return (fac[n]*pow(fac[n-r],mod-2,mod)*pow(fac[r],mod-2,mod))%mod
    x=num&(-num)
    y=num+x
    z=num&(~y)
    z//=x
    z=z>>1
    num=(y|z)
    return False
    return num
    return []
    A=[True]*(n+1)
    A[0]=False
    A[1]=False
                A[b]=False
    ret=[]
        ret.append(a)
    return ret
    return False
    i=2
       return False
       i+=1
    return True
    return ret1
    return  ret2
    n=len(A)
    A=list(map(str,A))
    s=""
        s+=A[a]
        s+=c
    return s
    b = 2
    ret=defaultdict(int)
            n //= b
            ret[b]+=1
        b+=1
    ret[n]+=1
    return ret
    return x//abs(x)
    return list(map(int,input().split()))
    f=True
    prev=min(A)-1
            f=False
        prev=a
    return f
    f=True
    prev=min(A)-1
            f=False
        prev=a
    return f
    s=sum(A)
    dp=defaultdict(int)
    dp[0]=1
                dp[b]+=dp[b-A[a]]
    return dp
    ret=deepcopy(edges)
            ret.append(Edge(edge.y,edge.x,edge.val))
    return ret
    mincost=[inf]*V
    G=[[] for a in range(V)]
        G[edge.x].append([edge.val,edge.y])
    Q=PriorityQueue()
    Q.put([0,start])
        nowcost,nowx=Q.get()
            mincost[nowx]=nowcost
                newcost=nowcost+cost
                Q.put([newcost,y])
    return mincost
    mincost=[[inf for b in range(V)] for a in range(V)]
    mincost[a][a]=0
        mincost[edge.x][edge.y]=min(mincost[edge.x][edge.y],edge.val)
                continue
                mincost[s][t]=min(mincost[s][t],mincost[s][k]+mincost[k][t])
    return mincost
    mincost=[inf]*V
    mincost[start]=0
            continue
            mincost[edge.y]=min(mincost[edge.y],mincost[edge.x]+edge.val)
    return mincost
    ret=[0]*(len(A)+1)
        ret[a+1]=ret[a]+A[a]
    return ret
    return abs(x1-x2)+abs(y1-y2)

        self.V=V
        self.used=[False]*V
        self.G=[[] for a in range(V)]
        self.s=s
        self.t=t
            self.G[edge.x].append({"x":edge.x,"y":edge.y,"cap":edge.val,"rev":len(self.G[edge.y])})
            self.G[edge.y].append({"x":edge.y,"y":edge.x,"cap":0,"rev":len(self.G[edge.x])-1})
        return f
        self.used[v]=True
        [MASK]
        return 0
        flow=0
            self.used=[False]*V
            zouka=self.dfs(self.s,self.t)
            break
            flow+=zouka
        return flow

    edges.append(Edge(*inputintlist()))
print(ff.maxflow())