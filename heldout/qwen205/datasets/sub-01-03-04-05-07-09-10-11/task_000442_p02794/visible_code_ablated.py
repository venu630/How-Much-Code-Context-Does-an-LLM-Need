sys.setrecursionlimit(10**7)
n=int(input())
kk=[[] for _ in range(n)]
ki=[[] for _ in range(n)]
  u,v=map(int,input().split())
  u,v=u-1,v-1
  kk[u].append([i,v])
  kk[v].append([i,u])
m=int(input())
uv=[]
  u,v=map(int,input().split())
  u,v=u-1,v-1
  uv.append([u,v])
todo=[0]
ka=set(())
  v=todo.pop()
  ka.add(v)
      ki[v].append([i,nv])
      todo.append(nv)
S=[]
F=[0]*n
depth=[0]*n
    F[v]=len(S)
    depth[v]=d
    S.append(v)
        
        dfs(w,v,d+1)
        S.append(v)
dfs(0,-1,0)
INF = (n, None)
M = 2*n
M0 = 2**(M-1).bit_length()
data = [INF]*(2*M0)
    data[M0-1+i]= (depth[v],i)
    data[i]=min(data[2*i+1],data[2*i+2])
    yield INF
    a+=M0;b+=M0
            b-=1
            yield data[b-1]
            yield data[a-1]
            a+=1
        a>>=1;b>>=1
    fu=F[u];fv=F[v]
        fu,fv=fv,fu
     
todo=[[0,set(())]]
path=[set()]*n
mi=[1]*n
[MASK]
ans=2**(n-1)
  chk=[]
      chk.append(j)
  
  must_w=set(())
    u,v=uv[c]
    d=query(u,v)
    tmp=path[u].union(path[v])
    tmp=tmp-path[d]
    must_w=must_w.union(tmp)
  t=n-1-len(must_w)
    ans-=pow(2,t)
    ans+=pow(2,t)
print(ans)