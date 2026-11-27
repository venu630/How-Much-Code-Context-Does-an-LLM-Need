#!/usr/bin/env python3
# GRL_3_C: Connected Components - Strongly Connected Components


from collections import namedtuple


DirectedEdge = namedtuple('DirectedEdge', ('src', 'dest'))


def revert(edge):
    return edge._replace(src=edge.dest, dest=edge.src)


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

    def reversed(self):
          
        for e in self.edges():
            g.add(revert(e))

        return g


def reverse_post(graph):
    def visit(v):
        if not visited[v]:
              
            return True
        else:
            return False

    def leave(v):
        if not left[v]:
              
            vs.append(v)
        return False

        
        
      

    [MASK]
    return reversed(vs)


def scc_kosaraju_sharir(graph):
    class CC:
        def __init__(self, v):
                  

        def id(self, v, c):
              

        def connected(self, u, v):
            return self._id[u] == self._id[v]

    def dfs(v):
          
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


def run():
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