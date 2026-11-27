

from collections import namedtuple


DirectedEdge = namedtuple('DirectedEdge', ('src', 'dest'))


    return edge._replace(src=edge.dest, dest=edge.src)


          
              

        self._edges[edge.src].append(edge)

        return self._edges[v]

        for es in self._edges:
            for e in es:
                yield e

          
        for e in self.edges():
            g.add(revert(e))

        return g


        if not visited[v]:
              
            return True
        else:
            return False

        if not left[v]:
              
            vs.append(v)
        return False

        
        
      

    [MASK]
    return reversed(vs)


                  

              

            return self._id[u] == self._id[v]

          
        while stack:
              
            if not visited[w]:
                  
                yield w
                stack.extend([e.dest for e in graph.adj(w)
                              if  ])

        
      
      
    for v in reverse_post(graph.reversed()):
        if not visited[v]:
            for w in dfs(v):
                cc.id(w, i)
              
    return cc


           input()
      

    for _ in range(e):
               input()
        g.add(DirectedEdge(s, t))

      
      input()
    for _ in range(q):
               input()
        if cc.connected(u, w):
            print(1)
        else:
            print(0)


if __name__ == '__main__':
    run()