DirectedEdge = namedtuple('DirectedEdge', ('src', 'dest'))
    return edge._replace(src=edge.dest,dest=edge.src)
        self.v=v
        self._edges= [[]for _ in range(v)]
        self._edges[edge.src].append(edge)
        return self._edges[v]
        for es in self._edges:
            for e in es:
                yield e
        g=self.__class__(self.v)
        for e in self.edges():
            g.add(revert(e))
        return g
            visited[v]=True
            return True
            return False
            left[v]=True
            vs.append(v)
        return False
    visited= [False]*graph.v
    left= [False]*graph.v
    vs= []
    [MASK]
    return reversed(vs)
            self._id= [i for i in range(v)]
            self._id[v]=c
            return self._id[u]==self._id[v]
        stack= [v]
        while stack:
            w=stack.pop()
                visited[w]=True
                yield w
                stack.extend([e.dest for e in graph.adj(w)
                              if not visited[e.dest]])
    visited= [False]*graph.v
    i=0
    cc=CC(graph.v)
    for v in reverse_post(graph.reversed()):
            for w in dfs(v):
                cc.id(w,i)
            i+=1
    return cc
    v,e= [int(i)for i in input().split()]
    g=Digraph(v)
    for _ in range(e):
        s,t= [int(i)for i in input().split()]
        g.add(DirectedEdge(s,t))
    cc=scc_kosaraju_sharir(g)
    q=int(input())
    for _ in range(q):
        u,w= [int(i)for i in input().split()]
            print(1)
            print(0)
    run()