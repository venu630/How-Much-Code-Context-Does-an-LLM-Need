sys.setrecursionlimit(10**7)
input()
  u,v=map(int,input().split())
  u,v=u-1,v-1
  kk[u].append([i,v])
  kk[v].append([i,u])
input()
  u,v=map(int,input().split())
  u,v=u-1,v-1
  uv.append([u,v])
  v=todo.pop()
  ka.add(v)
    if nv not in ka:
      ki[v].append([i,nv])
      todo.append(nv)
    F[v]=len(S)
    depth[v]=d
    S.append(v)
        if w==pare:
        dfs(w,v,d+1)
        S.append(v)
dfs(0,-1,0)
    data[M0-1+i]= (depth[v],i)
    data[i]=min(data[2*i+1],data[2*i+2])
    yield INF
    a+=M0;b+=M0
        if b & 1:
            b-=1
            yield data[b-1]
        if a & 1:
            yield data[a-1]
            a+=1
        a>>=1;b>>=1
    fu=F[u];fv=F[v]
    if fu > fv:
        fu,fv=fv,fu
     
[MASK]
  chk=[]
    if (i>>j)&1:
      chk.append(j)
  if not chk:
  must_w=set(())
    u,v=uv[c]
    d=query(u,v)
    tmp=path[u].union(path[v])
    tmp=tmp-path[d]
    must_w=must_w.union(tmp)
  t=n-1-len(must_w)
  if len(chk)%2==1:
    ans-=pow(2,t)
  else:
    ans+=pow(2,t)
print(ans)