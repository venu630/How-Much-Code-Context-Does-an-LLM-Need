import sys,bisect,string,math,time,functools,random,fractions
from heapq import heappush,heappop,heapify
from collections import deque,defaultdict,Counter
from itertools import permutations,combinations,groupby
rep=range

# ... 


def I():return int(input())

# ... 


def IS():return input().split()


def LS():return [i for i in input().split()]


def MI():return map(int,input().split())


def LI():return [int(i) for i in input().split()]


def LI_():return [int(i)-1 for i in input().split()]

# ... 


def NI_(n):return [int(input())-1 for i in range(n)]

# ... 




def RA():return map(int,open(0).read().split())


def GI(V,E,ls=None,Directed=False,index=1):
    org_inp=[];g=[[] for i in range(V)]
    FromStdin=True if ls==None else False
    [MASK]
    return g,org_inp

# ... 




def bit_combination(n,base=2):
    rt=[]
    for tb in range(base**n):s=[tb//(base**bt)%base for bt in range(n)];rt+=[s]
    return rt

# ... 




def show(*inp,end='\n'):
    if show_flg:print(*inp,end=end)

mo=10**9+7
inf=float('inf')
FourNb=[(-1,0),(1,0),(0,1),(0,-1)];EightNb=[(-1,0),(1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)];compas=dict(zip('WENS',FourNb));cursol=dict(zip('LRUD',FourNb))
l_alp=string.ascii_lowercase
#sys.setrecursionlimit(10**7)
read=sys.stdin.buffer.read
readline=sys.stdin.buffer.readline
input=lambda: sys.stdin.readline().rstrip()


 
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

    # ... 


show_flg=False

    # ... 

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