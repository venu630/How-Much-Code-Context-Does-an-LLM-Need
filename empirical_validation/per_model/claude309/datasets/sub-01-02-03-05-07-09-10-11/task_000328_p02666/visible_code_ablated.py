
sys.setrecursionlimit(2147483647)
sys.stdin.readline()
        fact,invfact= [1]* (n+1), [1]* (n+1)
        fact[i]=i*fact[i-1]%MOD
        invfact[n]=pow(fact[n],MOD-2,MOD)
        invfact[i]=invfact[i+1]* (i+1)%MOD
        self._fact,self._invfact=fact,invfact
         
         
         
        if k < 0 or n < k:  
         
        if k < 0 or n < k:  
         
        self._par=list(range(n))
        self._size= [1]*n
        self._recursion=recursion
        [MASK]
        i,j=self.root(i),self.root(j)
        if i == j:  
        if self._size[i] < self._size[j]: i,j=j,i
        self._par[j]=i
        self._size[i]+=self._size[j]
         
         
         
    n=int(input())
    P= [a-1if a!=-1else-1for a in map(int,input().split())]
    k=P.count(-1)
    E= [[]for _ in range(n)]
        if v != -1:
            E[u].append(v)
            E[v].append(u)
    color= [-1]*n
    cnt=0
        if color[v] != -1:
             
        color[v]=cnt
        stack= [v]
            v=stack.pop()
                if color[nv] == -1:
                    color[nv]=cnt
                    stack.append(nv)
         
        cnt+=dfs(v)
    has_loop= [False]*cnt
    uf=UnionFind(n)
        nv=P[v]
        if nv == -1:
            
        if not uf.unite(v, nv):
            has_loop[color[v]]=True
    S= []
        if not has_loop[color[root]]:
            S.append(uf.size(root))
    ans=pow(n-1,k,MOD)* (n-sum(has_loop))
    l=len(S)
    dp= [0]* (l+1)
    dp[0]=1
        ndp=dp[:]
            ndp[i]+=s*dp[i-1]
            ndp[i]%=MOD
        dp=ndp
    mf=modfact(5001)
        if i == 1:
            ans-=sum(s-1for s in S)%MOD*pow(n-1,k-1,MOD)
        else:
            ans-=dp[i]*mf.fact(i-1)%MOD*pow(n-1,k-i,MOD)
        ans%=MOD
    print(ans)
resolve()