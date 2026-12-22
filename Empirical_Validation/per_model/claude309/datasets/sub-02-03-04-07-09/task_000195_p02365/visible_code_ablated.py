

from collections import namedtuple




        self.v = v
        self._edges = [[] for _ in range(v)]

        self._edges[edge.src].append(edge)

         

        for es in self._edges:
            for e in es:
                yield e


        es = [None] * graph.v
        for v in range(graph.v):
            for e in graph.adj(v):
                w = e.dest
                    
                    es[w] = e
         

        vs = [0 for _ in range(graph.v)]
        for e in es:
                
            vs[e.src] += 1
        leaves = [v for v, c in enumerate(vs) if c == 0]
        while leaves:
            leaf, *leaves = leaves
                w = es[leaf].src
                vs[w] -= 1
                    leaves.append(w)
        cycle = []
        for v, c in enumerate(vs):
                cycle.append(v)
                u = es[v].src
                while u != v:
                    cycle.append(u)
                    u = es[u].src
                
         

        vvs = []
        vv = 0
        c = graph.v - len(vs)
        for v in range(graph.v):
                vvs.append(c)
                vvs.append(vv)
                vv += 1
        g = Digraph(c+1)
        [MASK]
          

    edges = select_edges()
    cycle = find_cycle(edges)

        g, ss = contract(edges, cycle)
                
                  


    v, e, r = [int(i) for i in input().split()]
    graph = Digraph(v)

    for _ in range(e):
        s, t, w = [int(i) for i in input().split()]
        graph.add(WeightedEdge(s, t, w))

    print(mca_chu_liu_edmonds(graph, r))


    run()