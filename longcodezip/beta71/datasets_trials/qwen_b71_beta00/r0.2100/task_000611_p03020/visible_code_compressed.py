# ... 


 

def min_cost_flow(links, s, t, flow, n, n2, INF, REV):

    remain = flow
    ans = 0
 

    # ... 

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

    # ... 

    return ans
 

    # ... 

print(min_cost_flow(links, 0, t, flow, n, n2, INF, REV))