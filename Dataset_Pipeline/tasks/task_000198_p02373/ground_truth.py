        for i in range(1, N+1):
            if LCA.depth[i] != -1: continue
        
            q = []
            v = i
            
            while True:
                q.append(v)
                if v == par[v]:
                    d = 1
                    break
                if LCA.depth[v] != -1:
                    d = LCA.depth[v]
                    break
                v = par[v]
                
            for v in q[::-1]:
                LCA.depth[v] = d
                d += 1
            max_depth = max(max_depth, d)
