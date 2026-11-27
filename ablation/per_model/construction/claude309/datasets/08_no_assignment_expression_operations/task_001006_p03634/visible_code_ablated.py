import sys,bisect,string,math,time,functools,random
from heapq import heappush,heappop,heapify
from collections import deque,defaultdict,Counter
from itertools import permutations,combinations,groupby
def Golf():open(0)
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
def GGI(h,w,search=None,replacement_of_found='.',mp_def={'#':1,'.':0}):
#h,w,g,sg=GGI(h,w,search=['S','G'],replacement_of_found='.',mp_def={'#':1,'.':0}) # sample usage
    ;
    for i in range(h):
        input()
        for char in search:
            if char in s:
                
                
            
    
    return h+2,w+2,mp,found
def TI(n):return GI(n,n-1)
def bit_combination(k,n=2):
    
    for tb in range(n**k):
            ;
    return rt
def show(*inp,end='\n'):
    if show_flg:print(*inp,end=end)

YN=['YES','NO'];Yn=['Yes','No']
mo=10**9+7
inf=float('inf')
l_alp=string.ascii_lowercase
#sys.setrecursionlimit(10**7)
input=lambda: sys.stdin.readline().rstrip()

class Comb:
    def __init__(self,n,mo=10**9+7):
        
        
        
        self.fact(n)
        for i in range(1,n+1):
            
            
            
        
        for i in range(1,n):
            
        return
    
    def fact(self,n):
        return self.fac[n]
        
    def invf(self,n):
        return self.inv[n]

    def comb(self,x,y):
        if y<0 or y>x:
            return 0
        return self.fac[x]*self.inv[x-y]*self.inv[y]%mo

show_flg=False
show_flg=True


## Segment Tree ##

## Initializer Template ##
# Range Sum:        sg=SegTree(n)
# Range Minimum:    sg=SegTree(n,inf,min,inf)

class SegTree:

    def __init__(self,n,init_val=0,function=lambda a,b:a+b,ide=0):
        
        
        
        
        
        
        #set_val
        for i in range(n):
            
        #built
        for i in range(self.num-2,-1,-1):
            
    
    def update(self,k,x):
          
          
        while k:
              
              
        
        
    def evaluate(k,l,r): #遅延評価処理
        if lazy[k]!=0:
            
            if(r-l>1):
                
                

        
        
    def query(self,p,q):
        if q<=p:
            return self.ide_ele
          
          
        
        while q-p>1:
            if p&1 == 0:
                  
            if q&1 == 1:
                  
                  
              
              
        if p == q:
              
        else:
              
        return res
    
    def find_min_index(self,p,q,m):
        if q<=p:
            return self.ide_ele
          
          
        
        while q-p>1:
            if p&1 == 0:
                  
            if q&1 == 1:
                  
                  
              
              
        if p == q:
              
        else:
              
        return res


    def __str__(self):
        # 生配列を表示
        
        return str(rt)

class Tree:
    def __init__(self,inp_size=None,init=True):
        if init:
            self.stdin(inp_size)
        return

    def stdin(self,inp_size=None):
        if inp_size==None:
            input()
        else:
            
        
        return
    
    def listin(self,ls):
        
        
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

    def EulerTour(self,x,func=lambda prv,nx,dist:prv+dist,root_v=0):
        
        q.append((,x))
        
        
        
        while q:
            
            et.append(ce)
            for nb,d in self.edges[ce]:
                if v[nb]==None:
                    q.append((nb,ce))
                    q.append((ce,nb))
                    
           
        for i,j in enumerate(et):
            if vid[j][0]==-1:
                
            else:
                
        return v,et,vid
    
    def LCA_init(self,depth,et):
        
        for i,j in enumerate(et):
            self.st.update(i,j)
        
        return
    
    def LCA(self,root,x,y):
        if self.LCA_init_stat==False:
            
            self.LCA_init(depth,et)
        return self.st.query(x,y+1)


n=I()
tr=Tree(n)

q,k=LI()
v=tr.dfs(k-1)
for i in range(q):
    
    print(v[x]+v[y])