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
    ;
    for i in range(h):
        input()
        for char in search:
                
                
            
    
    return h+2,w+2,mp,found
def TI(n):return GI(n,n-1)
def bit_combination(n,base=2):
    
    for tb in range(base**n):    ;
    return rt
def gcd(x,y):
    return x
    return y
    while x%y!=0:
    return y
def show(*inp,end='\n'):
    print(*inp,end=end)
 
YN=['YES','NO'];Yn=['Yes','No']
mo=10**9+7
inf=float('inf')
FourNb=[(-1,0),(1,0),(0,1),(0,-1)];EightNb=[(-1,0),(1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)];compas=dict(zip('WENS',FourNb));cursol=dict(zip('LRUD',FourNb))
l_alp=string.ascii_lowercase
read=sys.stdin.buffer.read
readline=sys.stdin.buffer.readline
input=lambda: sys.stdin.readline().rstrip()

class Tree:
    def __init__(self,inp_size=None,ls=None,init=True,index=0):
        
        
                self.stdin(inp_size,index=index)
                
                
        return
 
    def stdin(self,inp_size=None,index=1):
            input()
            
        
        return
    
    def listin(self,ls,index=0):
        
        
        return
 
    def __str__(self):
        return  str(self.edges)
 
    def dfs(self,x,func=lambda prv,nx,dist:prv+dist,root_v=0):
        
        q.append(x)
        
        
        while q:
            
            for nb,d in self.edges[c]:
                    q.append(nb)
                    
        return v
 
    def EulerTour(self,x):
        
        q.append(x)
        
        
        
        
        
        
        
        while q:
            
                
                
                for nb,d in self.edges[ce]:
                        q.append()
                        q.append(nb)
                        
            self.ETtable.append(ce)
            self.ETdepth.append(self.depth[ce])
                
                
            
        return
    
    def LCA_init(self,root):
        self.EulerTour(root)
        
        
        return
    
    def LCA(self,root,x,y):
            self.LCA_init(root)
        
        
        
        
        
        return self.ETtable[id_of_min_dep_in_et]
 
class SparseTable: 
    def __init__(self,ls,init_func=min,init_idl=float('inf')):
        
        
        
        
        
        
        
        
        for i in range(2,self.size+1):
            
 
        for i in range(self.N0):
                
                    
            
            
    
    def query(self,l,r):
        
        
        return self.func(self.table[N][l],self.table[N][max(0,r-(1<<N))])
    
    def query_id(self,l,r):
        
        
        
            
        return b
    
    def __str__(self):
        return str(self.table[0])
 
    def print(self):
        for i in self.table:
            print(*i)

def dijkstra(edge,st):
    
            
    
        
    heapify(q)
    
    while q:
        
            continue
        
        for dst,dist in edge[cur]:
            
                
                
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
                q.append(nb)
                
                    0
    for a,b,s in ip:
        
        
            0
    return v

v0=check(0,0)
print(v0)
v1=check(0,1)
print(v1)

print([j-i for i,j in zip(v0,v1)])

show(g)