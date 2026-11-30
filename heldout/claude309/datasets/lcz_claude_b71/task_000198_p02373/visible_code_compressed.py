# ... 



class LCA:
    N = 0
    depth = []
    table = []


    
    def init(N, par):
        LCA.N = N
        LCA.depth = [-1] * (N+1)
        max_depth = 0
        

        # set depth
        [MASK]
                

    # ... 



    
    def same(v, u):
        # v　と uのLCA
        v_d = LCA.depth[v]
        u_d = LCA.depth[u]
        

    # ... 

        if v == u: return v
        

    # ... 

        return LCA.move(v, l)


    
    def same2(v, u):
        # v の祖先に u がいるか
        if v == u: return True
        

    # ... 

        if v_d <= u_d: return False
        

        if LCA.move(v, v_d-u_d) == u: return True
        else: return False
 

    # ... 