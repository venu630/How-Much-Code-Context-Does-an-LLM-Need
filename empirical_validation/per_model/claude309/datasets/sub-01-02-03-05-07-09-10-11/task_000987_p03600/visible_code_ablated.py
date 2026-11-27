        self.n=n
        self.adj= [[]for _ in range(n)]
        self.degree= [0]*n
        self.weight=defaultdict(lambda:10**18)
        [MASK]
    
        INF=10**18
        dist= [INF]*self.n
        dist[start]=0
        heap= [(0,start)]
        sp_prev= [None]*self.n
            dist_v,v=heappop(heap)
            if dist[v] < dist_v:
                
                edge_weight=self.weight[(v,adj)]
                if dist[v] + edge_weight < dist[adj]:
                    dist[adj]=dist[v]+edge_weight
                    sp_prev[adj]=v
                    heappush(heap, (dist[adj],adj))
        if goal is not None:
            if dist[goal] == INF:
                  
            else:
                path= [goal]
                v=goal
                    v=sp_prev[v]
                    path.append(v)
                path.reverse()
                 
        else:
             
    
        INF=10**18
        dist= [[INF]*self.n for _ in range(self.n)]
            dist[u][u]=0
                dist[u][v]=self.weight[(u,v)]
                    dist[u][v]=min(dist[u][v],dist[u][k]+dist[k][v])
         
input()
    input()   
        if i < j:
            dist.append((i,j,A[i][j]))
        if A[i][j] != wf[i][j]:
            print(-1)
            exit()
        if i == k or j == k:
            
        if A[i][j] == A[i][k] + A[k][j]:
            
        ans+=A[i][j]
print(ans)