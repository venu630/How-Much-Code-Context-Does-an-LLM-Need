import sys,bisect,string,math,time,functools,random,fractions
from heapq import heappush,heappop,heapify
from collections import deque,defaultdict,Counter
from itertools import permutations,combinations,groupby
def Golf():open(0).read()
def I():return int(input())
def S_():return input()
def IS():return input().split()
def LS():return [i for i in input().split()]
def LI():return [int(i) for i in input().split()]
def LI_():return [int(i)-1 for i in input().split()]
def NI(n):return [int(input()) for i in range(n)]
def NI_(n):return [int(input())-1 for i in range(n)]
def StoLI():return [ord(i)-97 for i in input()]
def ItoS(n):return chr(n+97)
def LtoS(ls):return ''.join([chr(i+97) for i in ls])
def GI(V,E,ls=None,Directed=False,index=1):
    ;    
        
    [MASK]
    return g,org_inp
def GGI(h,w,search=None,replacement_of_found='.',mp_def={'#':1,'.':0},boundary=1):
#h,w,g,sg=GGI(h,w,search=['S','G'],replacement_of_found='.',mp_def={'#':1,'.':0},boundary=1) # sample usage
    ;
    for i in range(h):
        input()
        for char in search:
            if char in s:
                
                
            
    
    return h+2,w+2,mp,found
def TI(n):return GI(n,n-1)
def bit_combination(n,base=2):
    
    for tb in range(base**n):    ;
    return rt
def gcd(x,y):
    if y==0:return x
    if x%y==0:return y
    while x%y!=0:
    return y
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

class Tree:
    def __init__(self,inp_size=None,ls=None,init=True,index=0):
        
        
        if init:
            if ls==None:
                self.stdin(inp_size,index=index)
            else:
                
                
        return
 
    def stdin(self,inp_size=None,index=1):
        if inp_size==None:
            input()
        else:
            
        
        return
    
    def listin(self,ls,index=0):
        
        
        return
 
    def __str__(self):
        return  str(self.edges)
 
    def dfs(self,x,func=lambda prv,nx,dist:prv+dist,root_v=0):
        
        q.append(x)
        
        
        while q:
            
            for nb,d in self.edges[c]:
                if v[nb]==-1:
                    q.append(nb)
                    
        return v
 
    def EulerTour(self,x):
        
        q.append(x)
        
        
        
        
        
        
        
        while q:
            
            if c<0:
                
            else:
                
                for nb,d in self.edges[ce]:
                    if self.depth[nb]==None:
                        q.append()
                        q.append(nb)
                        
            self.ETtable.append(ce)
            self.ETdepth.append(self.depth[ce])
            if self.ETin[ce]==-1:
                
            else:
                
            
        return
    
    def LCA_init(self,root):
        self.EulerTour(root)
        
        
        return
    
    def LCA(self,root,x,y):
        if self.LCA_init_stat==False:
            self.LCA_init(root)
        
        
        
        
        
        return self.ETtable[id_of_min_dep_in_et]
 
class SparseTable: # O(N log N) for init, O(1) for query(l,r)
    def __init__(self,ls,init_func=min,init_idl=float('inf')):
        
        
        
        
        
        
        
        
        for i in range(2,self.size+1):
            
 
        for i in range(self.N0):
                
                    
            
            
    
    # return func of [l,r)
    def query(self,l,r):
        if r>self.size:
        #N=(r-l).bit_length()-1
        
        return self.func(self.table[N][l],self.table[N][max(0,r-(1<<N))])
    
    # return index of which val[i] = func of v among [l,r)
    def query_id(self,l,r):
        if r>self.size:
        #N=(r-l).bit_length()-1
        
        
        if self.table[0][a]==self.func(self.table[N][l],self.table[N][max(0,r-(1<<N))]):
            
        return b
    
    def __str__(self):
        return str(self.table[0])
 
    def print(self):
        for i in self.table:
            print(*i)

def dijkstra(edge,st):
    # edge=[[(v_to,dist_to_v),...],[],...]
    # initialize: def: d=dist(st,i), prev=[previous vertex in minimum path], q[]
    
            
    
        
    heapify(q)
    
    # calc
    while q:
        
        if v[cur]:
            continue
        
        for dst,dist in edge[cur]:
            
            if alt<d[dst]:
                
                
                heappush(q,(alt,dst))
    return d,prev

show_flg=False
show_flg=True
ans=0



n,m=LI()
g,ip=GI(n,m)

def check(x,k):
     
    
    q.append(x)
    
    
    while q:
        
        for nb,d in g[c]:
            if v[nb]==-1:
                q.append(nb)
                
                if v[nb]<=0:
                    0#return False
    for a,b,s in ip:
        
        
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