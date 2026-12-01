    while( len(A) < n ):
        dijkstra_greedy = 999999999999999999999
        v_star = -1
        w_star = -1
        for v in X:
            for w in graph.GetNeighbors(v):
                if( w not in X ):
                    current_dist = A[v] + graph.GetEdgeLength(v, w)
                    if( current_dist < dijkstra_greedy ):
                        v_star = v
                        w_star = w
                        dijkstra_greedy = current_dist
        X.append(w_star)
        A[w_star] = dijkstra_greedy
