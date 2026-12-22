sys.setrecursionlimit(2000000)
        self.x=x
        self.y=y
        self.val=val
        self.n=n
        self.P=[a for a in range(n)]
        self.rank=[0]*n
        if(x!=self.P[x]):
            self.P[x]=self.find(self.P[x])
         
         
        if self.rank[x]<self.rank[y]:
            self.P[x]=y
        elif self.rank[y]<self.rank[x]:
            self.P[y]=x
        else:
            self.P[x]=y
            self.rank[y]+=1
        self.link(self.find(x),self.find(y))
        S=set()
            S.add(self.find(a))
         
    if b:print("yes")
    else:print("no")
    if b:print("Yes")
    else:print("No")
    if b:print("YES")
    else:print("NO")
    now=b
        now*=b
     
    A=[0]*size
        if (num>>(size-a-1))&1==1:
            A[a]=1
        else:
            A[a]=0
     
    A=[1]*(n+1)
        A[a]=A[a-1]*a
        if(mod_>0):A[a]%=mod_
     
    if(n-r<0): 
     
    x=num&(-num)
    y=num+x
    z=num&(~y)
    z//=x
    z=z>>1
    num=(y|z)
    if(num>=(1<<size)): 
    else: 
    if n==0: 
    A=[True]*(n+1)
    A[0]=False
    A[1]=False
        if A[a]:
                A[b]=False
    ret=[]
        if(A[a]):ret.append(a)
     
    if(num<=1): 
    i=2
       if(num%i==0): 
       i+=1
     
    if bbool: 
    else: 
    n=len(A)
    A=list(map(str,A))
    s=""
        s+=A[a]
        if(a<n-1):s+=c
     
    b=2
    ret=defaultdict(int)
            n//=b
            ret[b]+=1
        b+=1
    if n > 1:ret[n]+=1
     
     
     input()
    f=True
    prev=min(A)-1
        if prev>=a:
            f=False
        prev=a
     
    f=True
    prev=min(A)-1
        if prev>a:
            f=False
        prev=a
     
    s=sum(A)
    dp=defaultdict(int)
    dp[0]=1
            if b-A[a]>=0:
                dp[b]+=dp[b-A[a]]
     
    ret=deepcopy(edges)
        if not edge.x==edge.y:
            ret.append(Edge(edge.y,edge.x,edge.val))
     
    mincost=[inf]*V
    G=[[]for a in range(V)]
        G[edge.x].append([edge.val,edge.y])
    Q=PriorityQueue()
    Q.put([0,start])
        nowcost,nowx=Q.get()
        if mincost[nowx]==inf:
            mincost[nowx]=nowcost
                newcost=nowcost+cost
                Q.put([newcost,y])
     
    mincost=[[inf for b in range(V)]for a in range(V)]
    mincost[a][a]=0
        mincost[edge.x][edge.y]=min(mincost[edge.x][edge.y],edge.val)
                if mincost[s][k]==inf or mincost[k][t]==inf:
                mincost[s][t]=min(mincost[s][t],mincost[s][k]+mincost[k][t])
     
    mincost=[inf]*V
    mincost[start]=0
            if mincost[edge.x]==inf:
            mincost[edge.y]=min(mincost[edge.y],mincost[edge.x]+edge.val)
     
    ret=[0]*(len(A)+1)
        ret[a+1]=ret[a]+A[a]
     
     
        self.V=V
        self.used=[False]*V
        self.G=[[]for a in range(V)]
        self.s=s
        self.t=t
            self.G[edge.x].append({"x":edge.x,"y":edge.y,"cap":edge.val,"rev":len(self.G[edge.y])})
            self.G[edge.y].append({"x":edge.y,"y":edge.x,"cap":0,"rev":len(self.G[edge.x])-1})
        if v==t: 
        self.used[v]=True
        [MASK]
         
        flow=0
            self.used=[False]*V
            zouka=self.dfs(self.s,self.t)
            if zouka==0:
            flow+=zouka
         
    edges.append(Edge(*inputintlist()))
print(ff.maxflow())