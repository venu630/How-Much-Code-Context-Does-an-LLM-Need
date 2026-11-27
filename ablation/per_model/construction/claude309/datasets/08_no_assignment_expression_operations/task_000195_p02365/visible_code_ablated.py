# Edige Weighted Digraph


from collections import namedtuple


WeightedEdge = namedtuple('WeightedEdge', ('src', 'dest', 'weight'))


class Digraph:
    def __init__(self, v):
          
              

    def add(self, edge):
        self._edges[edge.src].append(edge)

    def adj(self, v):
        return self._edges[v]

    def edges(self):
        for es in self._edges:
            for e in es:
                yield e


def mca_chu_liu_edmonds(graph, s):
    def select_edges():
            
        for v in range(graph.v):
            for e in graph.adj(v):
                  
                if w == s:
                    continue
                if es[w] is None or e.weight < es[w].weight:
                      
        return es

    def find_cycle(es):
              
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

    def contract(es, vs):
          
          
            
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


def run():
            input()
      

    for _ in range(e):
                input()
        graph.add(WeightedEdge(s, t, w))

    print(mca_chu_liu_edmonds(graph, r))


if __name__ == '__main__':
    run()