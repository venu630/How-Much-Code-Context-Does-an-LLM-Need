import heapq


class Dijkstra:

    def __init__(self, rote_map, start_point, goal_point=None):
        self.rote_map = rote_map
        self.start_point = start_point
        self.goal_point = goal_point

    def execute(self):
        num_of_city = len(self.rote_map)
        dist = [float("inf") for _ in range(num_of_city)]
        prev = [float("inf") for _ in range(num_of_city)]

        dist[self.start_point] = 0
        heap_q = []
        heapq.heappush(heap_q, (0, self.start_point))
        while heap_q:
                    current_dist, current_city = heapq.heappop(heap_q)
                    if current_dist > dist[current_city]:
                        continue
                    for next_city, cost in self.rote_map[current_city].items():
                        new_dist = current_dist + cost
                        if new_dist < dist[next_city]:
                            dist[next_city] = new_dist
                            prev[next_city] = current_city
                            heapq.heappush(heap_q, (new_dist, next_city))
        if self.goal_point is not None:
            return self.get_path(self.goal_point, prev)
        else:
            return dist

    def get_path(self, goal, prev):
        path = [goal]
        dest = goal

        while prev[dest] != float("inf"):
            path.append(prev[dest])
            dest = prev[dest]

        return list(reversed(path))

n,m=map(int, input().split()) 
route_map = [dict() for _ in range(n)]
for i in range(m):
    u, v, a = map(int, input().split())
    u, v = u - 1, v - 1
    route_map[u][v] = a
    
for i in range(n-1):
    u, v = i+1, i
    route_map[u][v] = 0
    
    


# ゴールまでの最短経路
dijkstra_result = Dijkstra(route_map,0).execute()
print(dijkstra_result[-1])


    
    
    
    
        
    

 






        
    
    
    
    
    
        
    

 






        
        


        
    
    
    
    
    
        
    

 






        
    
    
    
    
    
        
    

 






        
        


        
    
    
    
    
    
        
    

 





