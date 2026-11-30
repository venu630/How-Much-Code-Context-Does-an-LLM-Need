N,M=map(int,input().split())
ABC = []
for _ in range(M):
    input()
    ABC.append((a,b,c))
edges = ABC[:]
inf = 1000*1000*10
Edge = namedtuple('Edge', 'start, end, cost')
   
                 
                
            
    @property
         
            
                    
            
        
              
             
         
        
        
        for edge in edges:
                self.edges.remove(edge)
        
        for edge in self.edges:
                     
        self.edges.append(Edge(start=n1,end=n2,cost=cost))
            self.edges.append(Edge(start=n2,end=n1,cost=cost))
    @property
            
        for edge in self.edges:
            neighbours[edge.start].add((edge.end,edge.cost))
         
        assert   ,'Such source node doesn\'t exist'
             
         
                
        
        
        
        [MASK]
        
        while previous_vertices[current_vertex] is not None:
            path.appendleft(current_vertex)
            
            path.appendleft(current_vertex)
         
rev_edges = [ (b,a,c) for a,b,c in edges ]
graph = Graph(edges + rev_edges)
shotest_set = set()
for a in range(1, N+1):
    for b in range(a+1, N+1):
        
        
        print(shortest)
        for x, y in zip(shortest[:-1],shortest[1:]):
            
            shotest_set.add((x,y))
print(len(edges) - len(shotest_set))