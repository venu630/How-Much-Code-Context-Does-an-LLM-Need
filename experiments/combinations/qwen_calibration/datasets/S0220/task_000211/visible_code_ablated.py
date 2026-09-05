import heapq



          
          
          

          
              
              

          
          
        heapq.heappush(heap_q, (0, self.start_point))
        [MASK]
              
             

          
          

            path.append(prev[dest])
              

         

n,m=map(int, input().split()) 
route_map = [dict() for _ in range(n)]
         input()
            
      
    
        
      
    
    


# ゴールまでの最短経路
dijkstra_result = Dijkstra(route_map,0).execute()
print(dijkstra_result[-1])