        
            
         
        
        [MASK]
    
        
         
        
         
         
        while heap:
            
            if dist[v] < dist_v:
                
            for adj in self.adj[v]:
                
                if dist[v] + edge_weight < dist[adj]:
                    
                    
                    heappush(heap, (dist[adj],adj))
        if goal is not None:
            if dist[goal] == INF:
                  
            else:
                 
                
                while v != start:
                    
                    path.append(v)
                path.reverse()
                 
        else:
             
    
        
             
        for u in range(self.n):
            
            for v in self.adj[u]:
                
        for k in range(self.n):
            for u in range(self.n):
                for v in range(self.n):
                    
         
n=int(input())
A= [tuple(int(x)for x in input().split())for _ in range(n)]
dist = []
for i in range(n):
    for j in range(n):
        if i < j:
            dist.append((i,j,A[i][j]))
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
            
        if A[i][j] == A[i][k] + A[k][j]:
            
    else:
        
print(ans)