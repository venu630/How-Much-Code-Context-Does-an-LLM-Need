    N=0
    depth= []
    table= []
        LCA.N=N
        LCA.depth= [-1]* (N+1)
        max_depth=0
        [MASK]
        t_size=int(log2(max_depth))+1
        LCA.table= [[i for i in range(N+1)]for j in range(t_size)]
            LCA.table[0][i]=par[i]
                LCA.table[i][j]=LCA.table[i-1][LCA.table[i-1][j]]
        i=0
            if m % 2: v=LCA.table[i][v]
            i+=1
            m//=2
         
        v_d=LCA.depth[v]
        u_d=LCA.depth[u]
        if v_d > u_d:
            v,u=u,v
            v_d,u_d=u_d,v_d
        diff=u_d-v_d
        u=LCA.move(u,diff)
        if v == u:  
        l,r=1,v_d
            mid= (l+r)//2
            v_p=LCA.move(v,mid)
            u_p=LCA.move(u,mid)
            if v_p == u_p: r=mid
            else: l=mid+1
         
        if v == u:  
        v_d=LCA.depth[v]
        u_d=LCA.depth[u]
        if v_d <= u_d:  
        if LCA.move(v, v_d-u_d) == u:  
        else:  
input()
    c=list(map(int,input().split()))
        par[j]=i
LCA.init(N,par)
    a,b=list(map(int,input().split()))
    print(LCA.same(a, b))