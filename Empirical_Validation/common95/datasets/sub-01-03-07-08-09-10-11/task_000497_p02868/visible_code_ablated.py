        
        
        
        
            
            
        
         
        heapq.heappush(heap_q, (0,self.start_point))
        [MASK]
        if self.goal_point is not None:
             
        else:
             
         
        
        while prev[dest] != float("inf"):
            path.append(prev[dest])
            
         
n,m=map(int,input().split())
route_map = [dict() for _ in range(n)]
for i in range(m):
    input()
    
    
for i in range(n-1):
    
    
dijkstra_result = Dijkstra(route_map,0).execute()
print(dijkstra_result[-1])