from math import log2

    N = 0
    depth = []
    table = []
    
        LCA.N = N
        LCA.depth = [-1] * (N+1)
        max_depth = 0
        
        [MASK]
                
        t_size = int(log2(max_depth))+1
        LCA.table = [[i for i in range(N+1)] for j in range(t_size)]
        
        for i in range(N+1):
            LCA.table[0][i] = par[i]
        
        for i in range(1, t_size):
            for j in range(1, N+1):
                LCA.table[i][j] = LCA.table[i-1][LCA.table[i-1][j]]
                
        i = 0
        while m:
            v = LCA.table[i][v]
            i += 1
            m //= 2
         
    
        v_d = LCA.depth[v]
        u_d = LCA.depth[u]
        
            v, u = u, v
            v_d, u_d = u_d, v_d
            
        diff = u_d - v_d
        
        u = LCA.move(u, diff)
        
         
        
        l, r = 1, v_d
        
        while l < r:
            mid = (l+r) // 2
            
            v_p = LCA.move(v, mid)
            u_p = LCA.move(u, mid)
            
            r = mid
            l = mid+1
        
          
    
         
        
        v_d = LCA.depth[v]
        u_d = LCA.depth[u]
        
         
        
         
         

  input()

for i in range(N):
    c = list(map(int, input().split()))

    for j in c[1:]:
        par[j] = i

LCA.init(N, par)

for i in range(int(input())):
    a, b = list(map(int, input().split()))
    print(LCA.same(a, b))