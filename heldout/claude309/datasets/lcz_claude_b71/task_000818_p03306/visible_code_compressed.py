import sys,bisect,string,math,time,functools,random,fractions
from heapq import heappush,heappop,heapify
from collections import deque,defaultdict,Counter
from itertools import permutations,combinations,groupby

# ... 






def LI():return [int(i) for i in input().split()]


def LI_():return [int(i)-1 for i in input().split()]

# ... 






def GI(V,E,ls=None,Directed=False,index=1):
    org_inp=[];g=[[] for i in range(V)]
    FromStdin=True if ls==None else False
    [MASK]
    return g,org_inp

# ... 





def show(*inp,end='\n'):
    if show_flg:print(*inp,end=end)
 
YN=['YES','NO'];Yn=['Yes','No']
mo=10**9+7
inf=float('inf')
FourNb=[(-1,0),(1,0),(0,1),(0,-1)];EightNb=[(-1,0),(1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)];compas=dict(zip('WENS',FourNb));cursol=dict(zip('LRUD',FourNb))
l_alp=string.ascii_lowercase
#sys.setrecursionlimit(10**7)
read=sys.stdin.buffer.read
readline=sys.stdin.buffer.readline
input=lambda: sys.stdin.readline().rstrip()

# ... 







 
    def EulerTour(self,x):

    # ... 

                    if self.depth[nb]==None:
                        q.append(~ce)

    # ... 

                self.ETout[ce]=cnt
            cnt+=1
        return

# ... 










def dijkstra(edge,st):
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



n,m=LI()
g,ip=GI(n,m)



def check(x,k):
    func=lambda x,y,z:z-x
    q=deque()
    q.append(x)
    v=[-1]*n
    v[x]=k
    while q:
        c=q.pop()
        for nb,d in g[c]:
            if v[nb]==-1:
                q.append(nb)
                v[nb]=func(v[c],nb,d)
                if v[nb]<=0:
                    0#return False
    for a,b,s in ip:
        a-=1
        b-=1
        if v[a]+v[b]!=s:
            0#return False
#    show((x,k),v)
    return v

v0=check(0,0)
print(v0)
v1=check(0,1)
print(v1)

print([j-i for i,j in zip(v0,v1)])

show(g)