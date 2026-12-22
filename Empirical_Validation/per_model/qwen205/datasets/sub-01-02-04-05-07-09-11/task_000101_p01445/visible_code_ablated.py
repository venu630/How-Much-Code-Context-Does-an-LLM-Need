
class Dinic:
    def __init__(self, N):
        self.N=N
        self.G= [[]for i in range(N)]

    def add_edge(self, fr, to, cap):
        forward= [to,cap,None]
        forward[2]=backward= [fr,0,forward]
        self.G[fr].append(forward)
        self.G[to].append(backward)

    def add_multi_edge(self, v1, v2, cap1, cap2):
        edge1= [v2,cap1,None]
        edge1[2]=edge2= [v1,cap2,edge1]
        self.G[v1].append(edge1)
        self.G[v2].append(edge2)

    def bfs(self, s, t):
        self.level=level= [None]*self.N
        deq=deque([s])
        level[s]=0
        G=self.G
            v=deq.popleft()
            lv=level[v]+1
                    level[w]=lv
                    deq.append(w)
           

    def dfs(self, v, t, f):
             
        level=self.level
            w,cap,rev=e
                d=self.dfs(w,t,min(f,cap))
                    e[1]-=d
                    rev[1]+=d
                     
         

    def flow(self, s, t):
        flow=0
        INF=10**9+7
        G=self.G
            *self.it,=map(iter,self.G)
            f=INF
                f=self.dfs(s,t,INF)
                flow+=f
         

def parse(S, L=50):
    S=S+"$"
    E= [0]*(L+1)
    cur=0
            k=0
                k=10*k+int(S[cur])
                cur+=1
            k=1
        [MASK]
        E[p]=k
            
        cur+=1
     

def solve():
    N,M=map(int,readline().split())
         
    L=50
    ds= [Dinic(N)for i in range(L+1)]
        u,v,p=readline().split()
        u=int(u)-1;v=int(v)-1
        poly=parse(p,L)
                ds[j].add_multi_edge(u,v,poly[j],poly[j])
    INF=10**9
    res= [0]*(L+1)
        f=ds[j].flow(0,N-1)
        res[j]=f
    E= [[0]*N for i in range(N)]
        d=ds[j]
        used= [0]*N
        used[N-1]=1
        que=deque([N-1])
        G=ds[j+1].G
                    E[v][w]=1
                    d.add_edge(v,w,INF)
        f=d.flow(0,N-1)
        res[j]+=f
    ans= []
        ans.append(str(res[0]))
        ans.append(("%dx"%res[1])if res[1]>1else"x")
            ans.append(("%dx^%d"% (res[i],i))if res[i]>1else ("x^%d"%i))
        ans.append("0")
    ans.reverse()
    write("+".join(ans))
    write("\n")
     
    ...