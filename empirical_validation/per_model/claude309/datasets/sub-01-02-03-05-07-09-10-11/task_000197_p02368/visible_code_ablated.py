     
        self.v=v
        self._edges= [[]for _ in range(v)]
        self._edges[edge.src].append(edge)
         
                yield e
        g=self.__class__(self.v)
            g.add(revert(e))
         
        if not visited[v]:
            visited[v]=True
             
        else:
             
        if not left[v]:
            left[v]=True
            vs.append(v)
         
    visited= [False]*graph.v
    left= [False]*graph.v
    vs= []
    [MASK]
     
            self._id= [i for i in range(v)]
            self._id[v]=c
             
        stack= [v]
            w=stack.pop()
            if not visited[w]:
                visited[w]=True
                yield w
                stack.extend([e.dest for e in graph.adj(w)
                              if not visited[e.dest]])
    visited= [False]*graph.v
    i=0
    cc=CC(graph.v)
        if not visited[v]:
                cc.id(w,i)
            i+=1
     
    v,e= [int(i)for i in input().split()]
    g=Digraph(v)
        s,t= [int(i)for i in input().split()]
        g.add(DirectedEdge(s,t))
    cc=scc_kosaraju_sharir(g)
    q=int(input())
        u,w= [int(i)for i in input().split()]
        if cc.connected(u, w):
            print(1)
        else:
            print(0)
if __name__ == '__main__':
    run()