sys.setrecursionlimit(10**6)
input = sys.stdin.readline
INF = 10**6
        self.n=len(a)
        self.size=2**(self.n-1).bit_length()
        self.data= [(INF,INF)for _ in range(2*self.size-1)]
        self.initialize(a)
            self.data[self.size+i-1]=a[i][:]
            self.data[i]=min(self.data[i*2+1],self.data[i*2+2])[:]
        k+=self.size-1
        self.data[k]=x
            k= (k-1)//2
            self.data[k]=min(self.data[2*k+1],self.data[2*k+2])[:]
        L=l+self.size;R=r+self.size
        s= (INF,INF)
                R-=1
                s=min(s,self.data[R-1])[:]
                s=min(s,self.data[L-1])[:]
                L+=1
            L>>=1;R>>=1
         
        self.itr=0
        self.edge=edge[:]
        self.path= [0]* (2*n-1)
        self.depth= [0]* (2*n-1)
        self.color= [0]* (2*n-1)
        self.weight= [0]* (2*n-1)
        self.index= [0]*n
        self.euler_tour(-1,root,0,0,0,0)
        dat=list(zip(self.depth,self.path))
        self.rmq=RMQ(dat)
        l,r=self.index[u],self.index[v]
            l,r=r,l
         
        self.index[v]=k
        self.path[self.itr]=v
        self.depth[self.itr]=d
        self.color[self.itr]=c
        self.weight[self.itr]=w
        self.itr+=1
        k+=1
        [MASK]
         
n,q= [int(item)for item in input().split()]
edge = [[] for _ in range(n)]
    u,v,c,w= [int(item)for item in input().split()]
    u-=1;v-=1
    edge[u].append((v,c,w))
    edge[v].append((u,c,w))
lca = LCA(edge, 0)
memo = [dict() for _ in range(n)]
lca_memo = dict()
query = []
    x,y,u,v= [int(item)for item in input().split()]
    u-=1;v-=1
        u,v=v,u
        ca=lca_memo[(u,v)]
        ca=lca.get_lca(u,v)
        lca_memo[(u,v)]=ca
    memo[u][x]=None
    memo[v][x]=None
    memo[ca][x]=None
    query.append((x,y,ca,u,v))
colors = [0] * n
c_depth = [0] * n
depth = 0
    color=abs(c)
        colors[color]-=1
        colors[color]+=1
    c_depth[color]+=w
    depth+=w
            
        memo[p][key]= (colors[key],c_depth[key])
    memo[p][0]=depth
ans = []
    val=memo[u][0]+memo[v][0]-memo[ca][0]*2
    val+= (memo[v][x][0]+memo[u][x][0]-memo[ca][x][0]*2)*y
    val-= (memo[v][x][1]+memo[u][x][1]-memo[ca][x][1]*2)
    ans.append(val)
print("\n".join(map(str,ans)))