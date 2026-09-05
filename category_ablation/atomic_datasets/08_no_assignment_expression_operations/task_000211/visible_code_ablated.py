import heapq


class Dijkstra:

    def __init__(self, rote_map, start_point, goal_point=None):
          
          
          

    def execute(self):
          
              
              

          
          
        heapq.heappush(heap_q, (0, self.start_point))
        [MASK]
        if self.goal_point is not None:
            return self.get_path(self.goal_point, prev)
        else:
            return dist

    def get_path(self, goal, prev):
          
          

        while prev[dest] != float("inf"):
            path.append(prev[dest])
              

        return list(reversed(path))

n,m=map(int, input().split()) 
route_map = [dict() for _ in range(n)]
for i in range(m):
         input()
            
      
    
for i in range(n-1):
        
      
    
    


# ゴールまでの最短経路
dijkstra_result = Dijkstra(route_map,0).execute()
print(dijkstra_result[-1])