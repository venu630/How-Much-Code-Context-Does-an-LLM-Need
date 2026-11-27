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
     
 
    rt=[]
    for tb in range(base**n):s=[tb//(base**bt)%base for bt in range(n)];rt+=[s]
     
     
     
    while x%y!=0:x,y=y,x%y
     
    print(*inp,end=end)
 
 sys.stdin.readline()

        self.LCA_init_stat=False
        self.ETtable=[]
                self.stdin(inp_size,index=index)
                self.size=len(ls)+1
                self.edges,_=GI(self.size,self.size-1,ls,index=index)
        
 
            self.size=int(input())
            self.size=inp_size
        self.edges,_=GI(self.size,self.size-1,index=index)
        
    
        self.size=len(ls)+1
        self.edges,_=GI(self.size,self.size-1,ls,index=index)
        
 
          
 
        q=deque()
        q.append(x)
        v=[-1]*self.size
        v[x]=root_v
        while q:
            c=q.pop()
            for nb,d in self.edges[c]:
                    q.append(nb)
                    v[nb]=func(v[c],nb,d)
         
 
        q=deque()
        q.append(x)
        self.depth=[None]*self.size
        self.depth[x]=0
        self.ETtable=[]
        self.ETdepth=[]
        self.ETin=[-1]*self.size
        self.ETout=[-1]*self.size
        cnt=0
        while q:
            c=q.pop()
                ce=~c
                ce=c
                for nb,d in self.edges[ce]:
                        q.append(~ce)
                        q.append(nb)
                        self.depth[nb]=self.depth[ce]+1
            self.ETtable.append(ce)
            self.ETdepth.append(self.depth[ce])
                self.ETin[ce]=cnt
                self.ETout[ce]=cnt
            cnt+=1
        
    
        self.EulerTour(root)
        self.st=SparseTable(self.ETdepth,init_func=min,init_idl=inf)
        self.LCA_init_stat=True
        
    
            self.LCA_init(root)
        xin,xout=self.ETin[x],self.ETout[x]
        yin,yout=self.ETin[y],self.ETout[y]
        a=min(xin,yin)
        b=max(xout,yout,xin,yin)
        id_of_min_dep_in_et=self.st.query_id(a,b+1)
         
 

        self.func=init_func
        self.idl=init_idl
        self.size=len(ls)
        self.N0=self.size.bit_length()
        self.table=[ls[:]]
        self.index=[list(range(self.size))]
        self.lg=[0]*(self.size+1)
        
        for i in range(2,self.size+1):
            self.lg[i]=self.lg[i>>1]+1
 
        for i in range(self.N0):
            tmp=[self.func(self.table[i][j],self.table[i][min(j+(1<<i),self.size-1)]) for j in range(self.size)]
            tmp_id=[self.index[i][j] if self.table[i][j]==self.func(self.table[i][j],self.table[i][min(j+(1<<i),self.size-1)]) else self.index[i][min(j+(1<<i),self.size-1)] for j in range(self.size)]
            self.table+=[tmp]
            self.index+=[tmp_id]
    
        r=self.size
        N=self.lg[r-l]
         
    
        r=self.size
        N=self.lg[r-l]
        a,b=self.index[N][l],self.index[N][max(0,r-(1<<N))]
            b=a
         
    
         
 
        for i in self.table:
            print(*i)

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
     





    func=lambda x,y,z:z-x
    q=deque()
    q.append(x)
    v=[-1]*n
    v[x]=k
    while q:
        c=q.pop()
        for nb,d in g[c]:
                q.append(nb)
                v[nb]=func(v[c],nb,d)
                    0
    for a,b,s in ip:
        a-=1
        b-=1
            0
     

print(v0)
print(v1)

print([j-i for i,j in zip(v0,v1)])

show(g)