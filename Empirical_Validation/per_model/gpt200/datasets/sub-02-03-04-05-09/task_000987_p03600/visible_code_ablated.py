from collections import defaultdict
from heapq import heappop, heappush
from itertools import combinations

        self.n = n
        self.adj = [[] for _ in range(n)]
        self.degree = [0] * n
        self.weight = defaultdict(lambda: 10**18)
        [MASK]

    
        INF = 10**18
        dist = [INF] * self.n
        dist[start] = 0
        heap = [(0, start)]  
        sp_prev = [None] * self.n  
            dist_v, v = heappop(heap)
                continue
                edge_weight = self.weight[(v, adj)]
                    dist[adj] = dist[v] + edge_weight
                    sp_prev[adj] = v
                    heappush(heap, (dist[adj], adj))

                return dist, []
                path = [goal]
                v = goal
                    v = sp_prev[v]
                    path.append(v)
                path.reverse()
                return dist, path
            return dist, sp_prev

    
        INF = 10**18
        dist = [[INF] * self.n for _ in range(self.n)]
            dist[u][u] = 0
                dist[u][v] = self.weight[(u, v)]
                    dist[u][v] = min(dist[u][v], dist[u][k] + dist[k][v])
        return dist


  input()
      input()    
            dist.append((i, j, A[i][j]))


            print(-1)
            exit()

            continue
            break
        ans += A[i][j]

print(ans)