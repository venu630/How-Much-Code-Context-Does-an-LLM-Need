

from collections import namedtuple


WeightedEdge = namedtuple('WeightedEdge', ('src', 'dest', 'weight'))


          
              

        self._edges[edge.src].append(edge)

        return self._edges[v]

        for es in self._edges:
            for e in es:
                yield e


            
        for v in range(graph.v):
            for e in graph.adj(v):
                  
                if w == s:
                    continue
                if es[w] is None or e.weight < es[w].weight:
                      
        return es

              
        for e in es:
            if e is None:
                continue
              
                   
        while leaves:
               
            if es[leaf] is not None:
                  
                  
                if vs[w] == 0:
                    leaves.append(w)
          
        for v, c in enumerate(vs):
            if c > 0:
                cycle.append(v)
                  
                while u != v:
                    cycle.append(u)
                      
                break
        return cycle

          
          
            
        for v in range(graph.v):
            if v in vs:
                vvs.append(c)
            else:
                vvs.append(vv)
                  
          
        [MASK]
        return g, vvs[s]

      
      

    if cycle:
            
        return mca_chu_liu_edmonds(g, ss) + sum(edges[v].weight for v in cycle)
    else:
        return sum(e.weight for e in edges if e is not None)


            input()
      

    for _ in range(e):
                input()
        graph.add(WeightedEdge(s, t, w))

    print(mca_chu_liu_edmonds(graph, r))


if __name__ == '__main__':
    run()