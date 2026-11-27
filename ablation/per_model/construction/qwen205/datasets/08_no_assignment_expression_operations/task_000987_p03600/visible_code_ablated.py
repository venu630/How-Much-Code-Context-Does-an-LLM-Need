from collections import defaultdict
from heapq import heappop, heappush
from itertools import combinations

class Graph:
    def __init__(self, n, edges, weight=False):
          
              
            
           
        [MASK]

    def dijkstra(self, start, goal=None):  # O((n+m)log(n))
          
            
          
             # (dist, v)
              # previous node in shortest path (sp)
        while heap:
               
            if dist[v] < dist_v:
                continue
            for adj in self.adj[v]:
                   
                if dist[v] + edge_weight < dist[adj]:
                        
                      
                    heappush(heap, (dist[adj], adj))

        if goal is not None:
            if dist[goal] == INF:
                return dist, []
            else:
                  
                  
                while v != start:
                      
                    path.append(v)
                path.reverse()
                return dist, path
        else:
            return dist, sp_prev

    def warshall_floyd(self):  # O(n^3)
        # dist[u][v]: uからvへの最短距離
          
                
        for u in range(self.n):
              
            for v in self.adj[u]:
                   
        for k in range(self.n):
            for u in range(self.n):
                for v in range(self.n):
                         
        return dist

# ---------------------- #

n = int(input())
A = [tuple(int(x) for x in input().split()) for _ in range(n)]
dist = []
for i in range(n):
    for j in range(n):
        if i < j:
            dist.append((i, j, A[i][j]))

G = Graph(n, dist, weight=True)
wf = G.warshall_floyd()

for i in range(n):
    for j in range(n):
        if A[i][j] != wf[i][j]:
            print(-1)
            exit()

ans = 0
for i, j in combinations(range(n), 2):
    for k in range(n):
        if i == k or j == k:
            continue
        if A[i][j] == A[i][k] + A[k][j]:
            break
    else:
          

print(ans)