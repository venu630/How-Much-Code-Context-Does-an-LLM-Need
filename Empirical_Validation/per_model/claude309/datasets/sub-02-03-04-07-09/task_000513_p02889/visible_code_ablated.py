import sys,bisect,string,math,time,functools,random,fractions
from heapq import heappush,heappop,heapify
from collections import deque,defaultdict,Counter
from itertools import permutations,combinations,groupby
n,*t=map(int,open(0).read().split())
 input()
 input()
 input()
     input()
 input()
     input()
     input()
 input()    
 input()    
     input()
 
     
 open(0).read()
    org_inp=[];g=[[] for i in range(V)]
    FromStdin=True if ls==None else False
    [MASK]
     
    mp=[boundary]*(w+2);found={}
    for i in range(h):
        s=input()
        for char in search:
                found[char]=((i+1)*(w+2)+s.index(char)+1)
                mp_def[char]=mp_def[replacement_of_found]
        mp+=[boundary]+[mp_def[j] for j in s]+[boundary]
    mp+=[boundary]*(w+2)
     
 
    rt=[0]
    for i in ls:rt+=[rt[-1]+i]
     
    rt=[]
    for tb in range(base**n):s=[tb//(base**bt)%base for bt in range(n)];rt+=[s]
     
     
     
    while x%y!=0:x,y=y,x%y
     
print(['NO','YES'][x])
print(['No','Yes'][x])
    print(*inp,end=end)

 sys.stdin.readline()

    n=len(edge)
    d=[(0 if st==i else inf) for i in range(n)]
    prev=[0]*n
    q=[(j,i) for i,j in enumerate(d)]
    heapify(q)
    v=[False]*n
    while q:
        dist,cur=heappop(q)
            
        v[cur]=True
        for dst,dist in edge[cur]:
            alt=d[cur]+dist
                d[dst]=alt
                prev[dst]=cur
                heappush(q,(alt,dst))
     




for i in rep(n):
    d,_=dijkstra(e_gas,i)
    for j in rep(i+1,n):
            g[i]+=(j,1),
            g[j]+=(i,1),


for i in rep(n):
    d,_=dijkstra(g,i)
    dist+=[d]

for i in rep(q):
    s,t=LI_()
    ans=dist[s][t]-1
        ans=-1
    print(ans)