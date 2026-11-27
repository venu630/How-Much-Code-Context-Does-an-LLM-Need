from collections import defaultdict
from heapq import heappop, heappush
from itertools import combinations

class Graph:
    def __init__(self, n, edges, weight=False):
          
              
            
           
        [MASK]

    def dijkstra(self, start, goal=None):  
          
            
          
             
              
        while heap:
               
                continue
            for adj in self.adj[v]:
                   
                        
                      
                    heappush(heap, (dist[adj], adj))

                return dist, []
                  
                  
                while v != start:
                      
                    path.append(v)
                path.reverse()
                return dist, path
            return dist, sp_prev

    def warshall_floyd(self):  
          
                
        for u in range(self.n):
              
            for v in self.adj[u]:
                   
        for k in range(self.n):
            for u in range(self.n):
                for v in range(self.n):
                         
        return dist


n = int(input())
A = [tuple(int(x) for x in input().split()) for _ in range(n)]
dist = []
for i in range(n):
    for j in range(n):
            dist.append((i, j, A[i][j]))

G = Graph(n, dist, weight=True)
wf = G.warshall_floyd()

for i in range(n):
    for j in range(n):
            print(-1)
            exit()

ans = 0
for i, j in combinations(range(n), 2):
    for k in range(n):
            continue
            break
    else:
          

print(ans)