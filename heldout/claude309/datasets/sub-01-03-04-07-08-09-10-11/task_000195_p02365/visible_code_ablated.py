WeightedEdge = namedtuple('WeightedEdge', ('src', 'dest', 'weight'))
        
            
        self._edges[edge.src].append(edge)
         
        for es in self._edges:
            for e in es:
                yield e
         
        for v in range(graph.v):
            for e in graph.adj(v):
                
                    
                    
         
            
        for e in es:
                
            
              
        while leaves:
            
                
                
                    leaves.append(w)
         
        for v, c in enumerate(vs):
                cycle.append(v)
                
                while u != v:
                    cycle.append(u)
                    
                
         
         
        
        
        for v in range(graph.v):
                vvs.append(c)
                vvs.append(vv)
                
        
        [MASK]
         
    
    
        
             
                  
        input()
    
    for _ in range(e):
            input()
        graph.add(WeightedEdge(s,t,w))
    print(mca_chu_liu_edmonds(graph, r))
    run()