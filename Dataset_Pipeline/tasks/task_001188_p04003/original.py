from heapq import heappush,heappop,heapify
from collections import deque,defaultdict,Counter
import itertools
from itertools import permutations,combinations,groupby
import sys
import bisect
import string
import math
import time
import random
def S_():
    return input()
def LS():
    return [i for i in input().split()]
def I():
    return int(input())
def MI():
    return map(int,input().split())
def LI():
    return [int(i) for i in input().split()]
def LI_():
    return [int(i)-1 for i in input().split()]
def NI(n):
    return [int(input()) for i in range(n)]
def NI_(n):
    return [int(input())-1 for i in range(n)]
def StoI():
    return [ord(i)-97 for i in input()]
def ItoS(nn):
    return chr(nn+97)
def LtoS(ls):
    return ''.join([chr(i+97) for i in ls])
def GI(V,E,Directed=False,index=0):
    org_inp=[]
    g=[[] for i in range(n)]
    for i in range(E):
        inp=LI()
        org_inp.append(inp)
        if index==0:
            inp[0]-=1
            inp[1]-=1
        if len(inp)==2:
            a,b=inp
            g[a].append(b)
            if not Directed:
                g[b].append(a)
        elif len(inp)==3:
            a,b,c=inp
            aa=(inp[0],inp[2])
            bb=(inp[1],inp[2])
            g[a].append(bb)
            if not Directed:
                g[b].append(aa)
    return g,org_inp
def bit_combination(k,n=2):
    rt=[]
    for tb in range(n**k):
        s=[tb//(n**bt)%n for bt in range(k)]
        rt+=[s]
    return rt
def show(*inp,end='\n'):
    if show_flg:
        print(*inp,end=end)
YN=['Yes','No']
mo=10**9+7
inf=float('inf')
l_alp=string.ascii_lowercase
u_alp=string.ascii_uppercase
ts=time.time()
sys.setrecursionlimit(10**5)
input=lambda: sys.stdin.readline().rstrip()

def ran_input():
    import random
    n=random.randint(4,16)
    rmin,rmax=1,10
    a=[random.randint(rmin,rmax) for _ in range(n)]
    return n,a

show_flg=False
show_flg=True

def dijkstra(edge,st):
    # edge=[[(v_to,dist_to_v),...],[],...]
    # initialize: def: d=dist(st,i), prev=[previous vertex in minimum path], q[]
    n=len(edge)
    d=[(0 if st==i else inf) for i in range(n)]
    prev=[0]*n
    q=[(j,i) for i,j in enumerate(d)]
    heapify(q)
    
    # calc
    while q:
        dist,cur=heappop(q)
        for dst,dist in edge[cur]:
            alt=d[cur]+dist
            if alt<d[dst]:
                d[dst]=alt
                prev[dst]=cur
                heappush(q,(alt,dst))
    return d,prev

n,m=LI()
g=defaultdict(set)
v=set()

D=10**7
for i in range(m):
    p,q,r=LI_()
    r+=1
    g[p*D].add(p*D+r)
    g[p*D+r].add(p*D)
    g[q*D].add(q*D+r)
    g[q*D+r].add(q*D)
    g[p*D+r].add(q*D+r)
    g[q*D+r].add(p*D+r)
    v.add(p*D)
    v.add(p*D+r)
    v.add(q*D)
    v.add(q*D+r)

def bfs01(g,x):
    rt=-1
    d={i:0 for i in v}
    d[x]=1
    q=deque()
    q.append((x,0,0))
    nx=None
    while q:
#        show(nx,(n-1)*D,d.values(),q,'end_q',d)
        cs,last_rw,dist=q.popleft()
        if cs>=(n-1)*D:
            rt=dist
            break
        for nx in g[cs]:
            next_rw=nx%D
            fee=0 if next_rw==0 or next_rw==last_rw else 1
            if d[nx]==0:
                d[nx]=d[cs]+1
                if fee==0:
                    q.appendleft((nx,last_rw,dist))
                else:
                    q.append((nx,next_rw,dist+1))

            
    return rt

ans=bfs01(g,0)

if ans==inf:
    ans=-1

print(ans)
