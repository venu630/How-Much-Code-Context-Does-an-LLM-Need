while q:
    nq = []
    for v in q:
        for nv in inv_ABs[v]:
            if pseudo_parent[nv] == 0:
                pseudo_parent[nv] = v
                pseudo_adj[v-1].append(nv-1)
                pseudo_adj[nv-1].append(v-1)
                nq.append(nv)
    q = nq
