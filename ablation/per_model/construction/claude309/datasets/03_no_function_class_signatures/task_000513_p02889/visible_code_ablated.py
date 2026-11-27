import sys,bisect,string,math,time,functools,random,fractions
from heapq import heappush,heappop,heapify
from collections import deque,defaultdict,Counter
from itertools import permutations,combinations,groupby
rep=range
n,*t=map(int,open(0).read().split())
return int(input())
return input()
return input().split()
return [i for i in input().split()]
return map(int,input().split())
return [int(i) for i in input().split()]
return [int(i)-1 for i in input().split()]
return [int(input()) for i in range(n)]
return [int(input())-1 for i in range(n)]
return [ord(i)-97 for i in input()]
return chr(n+97)
return ''.join([chr(i+97) for i in ls])
return map(int,open(0).read().split())
    org_inp=[];g=[[] for i in range(V)]
    FromStdin=True if ls==None else False
    [MASK]
    return g,org_inp
    #h,w,g,sg=GGI(h,w,search=['S','G'],replacement_of_found='.',mp_def={'#':1,'.':0},boundary=1) # sample usage
    mp=[boundary]*(w+2);found={}
    for i in range(h):
        s=input()
        for char in search:
            if char in s:
                found[char]=((i+1)*(w+2)+s.index(char)+1)
                mp_def[char]=mp_def[replacement_of_found]
        mp+=[boundary]+[mp_def[j] for j in s]+[boundary]
    mp+=[boundary]*(w+2)
    return h+2,w+2,mp,found
return GI(n,n-1)
    rt=[0]
    for i in ls:rt+=[rt[-1]+i]
    return rt
    rt=[]
    for tb in range(base**n):s=[tb//(base**bt)%base for bt in range(n)];rt+=[s]
    return rt
    if y==0:return x
    if x%y==0:return y
    while x%y!=0:x,y=y,x%y
    return y
print(['NO','YES'][x])
print(['No','Yes'][x])
    if show_flg:print(*inp,end=end)

mo=10**9+7
inf=float('inf')
FourNb=[(-1,0),(1,0),(0,1),(0,-1)];EightNb=[(-1,0),(1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)];compas=dict(zip('WENS',FourNb));cursol=dict(zip('LRUD',FourNb))
l_alp=string.ascii_lowercase
#sys.setrecursionlimit(10**7)
read=sys.stdin.buffer.read
readline=sys.stdin.buffer.readline
input=lambda: sys.stdin.readline().rstrip()

    # edge=[[(v_to,dist_to_v),...],[],...]
    # initialize: def: d=dist(st,i), prev=[previous vertex in minimum path], q[]
    n=len(edge)
    d=[(0 if st==i else inf) for i in range(n)]
    prev=[0]*n
    q=[(j,i) for i,j in enumerate(d)]
    heapify(q)
    v=[False]*n
    # calc
    while q:
        dist,cur=heappop(q)
        if v[cur]:
            continue
        v[cur]=True
        for dst,dist in edge[cur]:
            alt=d[cur]+dist
            if alt<d[dst]:
                d[dst]=alt
                prev[dst]=cur
                heappush(q,(alt,dst))
    return d,prev


show_flg=False
show_flg=True
ans=0

n,m,l=LI()
e_gas,_=GI(n,m)

d_gas=[]
g=[[]for i in rep(n)]
for i in rep(n):
    d,_=dijkstra(e_gas,i)
    for j in rep(i+1,n):
        if d[j]<=l:
            g[i]+=(j,1),
            g[j]+=(i,1),


dist=[]
for i in rep(n):
    d,_=dijkstra(g,i)
    dist+=[d]

#show(dist)
q=I()
for i in rep(q):
    s,t=LI_()
    ans=dist[s][t]-1
    if ans==inf-1:
        ans=-1
    print(ans)