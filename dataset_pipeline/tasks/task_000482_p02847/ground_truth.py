for u,v,d,e1,e2 in roads:
    g[0][u].append((v,d+(1+P//4 if e1==5 else 0)))
    g[0][v].append((u,d+(1+P//4 if e2==5 else 0)))
    for dd in range(1,5):
        g[dd][u].append((v,(10 if e1==dd else 1)*d+(1+P//4 if e1==5 else 0)))
        g[dd][v].append((u,(10 if e2==dd else 1)*d+(1+P//4 if e2==5 else 0)))
    
    c.append((u,v,d,e1,e2))
    neighber[u].add(v)
    neighber[v].add(u)
    d_map[u][v]=d
    d_map[v][u]=d
