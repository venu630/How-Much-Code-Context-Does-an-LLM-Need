DirectedEdge = namedtuple('DirectedEdge', ('src', 'dest'))
     
        
            
        self._edges[edge.src].append(edge)
         
        for es in self._edges:
            for e in es:
                yield e
        
        for e in self.edges():
            g.add(revert(e))
         
            
             
             
            
            vs.append(v)
         
     
     
     
    [MASK]
     
                 
            
             
         
        while stack:
            
                
                yield w
                stack.extend([e.dest for e in graph.adj(w)
                              if  ])
     
    
    
    for v in reverse_post(graph.reversed()):
            for w in dfs(v):
                cc.id(w,i)
            
     
        input()
    
    for _ in range(e):
            input()
        g.add(DirectedEdge(s,t))
    
    input()
    for _ in range(q):
            input()
            print(1)
            print(0)
    run()