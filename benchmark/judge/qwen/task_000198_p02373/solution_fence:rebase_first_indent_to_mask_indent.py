from math import log2

class LCA:
    N = 0
    depth = []
    table = []
    
    def init(N, par):
        LCA.N = N
        LCA.depth = [-1] * (N+1)
        max_depth = 0
        
        # set depth
        def dfs(v, d):
            LCA.depth[v] = d
            nonlocal max_depth
            max_depth = max(max_depth, d)
            # children are stored in the input order, but we need to get them from the tree structure
            # However, the tree structure isn't explicitly built. We can infer children from the input processing.
            # Since we're processing node i in order, and we know children from the input lines,
            # but we don't have an explicit children list. Let's build it first.
            pass

        # Build children list first
        children = [[] for _ in range(N+1)]
        for i in range(N):
            c = list(map(int, input().split()))
            children[i] = c[1:]

        # Then do DFS
        def dfs(v, d):
            LCA.depth[v] = d
            nonlocal max_depth
            max_depth = max(max_depth, d)
            for child in children[v]:
                dfs(child, d+1)

        max_depth = 0
        dfs(0, 0)
                
        t_size = int(log2(max_depth))+1
        LCA.table = [[i for i in range(N+1)] for j in range(t_size)]
        
        for i in range(N+1):
            LCA.table[0][i] = par[i]
        
        for i in range(1, t_size):
            for j in range(1, N+1):
                LCA.table[i][j] = LCA.table[i-1][LCA.table[i-1][j]]
                
    def move(v, m):
        # v の m代の祖先
        i = 0
        while m:
            if m % 2: v = LCA.table[i][v]
            i += 1
            m //= 2
        return v
    
    def same(v, u):
        # v　と uのLCA
        v_d = LCA.depth[v]
        u_d = LCA.depth[u]
        
        if v_d > u_d:
            v, u = u, v
            v_d, u_d = u_d, v_d
            
        diff = u_d - v_d
        
        u = LCA.move(u, diff)
        
        if v == u: return v
        
        l, r = 1, v_d
        
        while l < r:
            mid = (l+r) // 2
            
            v_p = LCA.move(v, mid)
            u_p = LCA.move(u, mid)
            
            if v_p == u_p: r = mid
            else: l = mid+1
        
        return LCA.move(v, l)
    
    def same2(v, u):
        # v の祖先に u がいるか
        if v == u: return True
        
        v_d = LCA.depth[v]
        u_d = LCA.depth[u]
        
        if v_d <= u_d: return False
        
        if LCA.move(v, v_d-u_d) == u: return True
        else: return False

N = int(input())
par = [i for i in range(N+1)]

for i in range(N):
    c = list(map(int, input().split()))

    for j in c[1:]:
        par[j] = i

LCA.init(N, par)

for i in range(int(input())):
    a, b = list(map(int, input().split()))
    print(LCA.same(a, b))
