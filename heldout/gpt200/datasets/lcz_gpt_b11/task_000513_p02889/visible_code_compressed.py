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


def NI(n):return [int(input()) for i in range(n)]


def NI_(n):return [int(input())-1 for i in range(n)]

# ... 




def RA():return map(int,open(0).read().split())


def GI(V,E,ls=None,Directed=False,index=1):
    org_inp=[];g=[[] for i in range(V)]
    FromStdin=True if ls==None else False
    [MASK]
    return g,org_inp


def GGI(h,w,search=None,replacement_of_found='.',mp_def={'#':1,'.':0},boundary=1):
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


def TI(n):return GI(n,n-1)


def accum(ls):
    rt=[0]
    for i in ls:rt+=[rt[-1]+i]
    return rt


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