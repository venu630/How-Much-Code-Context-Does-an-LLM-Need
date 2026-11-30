# ... 


 

def min_cost_flow(links, s, t, flow, n, n2, INF, REV):

    remain = flow
    ans = 0
 

    potentials = [0] * n2  # to adjust negative edge for dijkstra
    predecessors_v = [0] * n2
    predecessors_i = [0] * n2
 

    while remain:
        distances = [INF] * n2
        distances[s] = 0
        q = [(0, s)]  # (cost, v, (p, v_idx_in_p))
        [MASK]

 
        # print(potentials)
        # print(predecessors)
        # print(distances)
 

        # if distances[t] == INF:
        #     return -1
 

        # potentials = list(map(sum, zip(potentials, distances)))
        for i in range(n + 1, n2):
            potentials[i] += distances[i]
 

        # path = [t]
        min_cap = remain

        v = t
        while v != s:
            p = predecessors_v[v]
            i = predecessors_i[v]
            l = links[p][i]
            min_cap = min(min_cap, l[1])
            v = p
            # path.append(p)
        # path.reverse()
        # print(path, min_cap)
        v = t
        while v != s:
            p = predecessors_v[v]
            i = predecessors_i[v]
            l = links[p][i]
            l[1] -= min_cap
            if v != t:

                links[v][l[3]][1] += min_cap
            v = p
        remain -= min_cap
        ans += min_cap * (REV * 2 - potentials[t])

    return ans
 

    # ... 

print(min_cost_flow(links, 0, t, flow, n, n2, INF, REV))