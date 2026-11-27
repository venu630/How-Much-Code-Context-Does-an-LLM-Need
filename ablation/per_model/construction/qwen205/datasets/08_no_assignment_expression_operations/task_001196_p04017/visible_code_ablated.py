# verified: ABC014-D
# calculate LCA O(logN) for each query

# prev[i][k]: 2^k parent of node i 
# Depth[i]: Depth of node i from 0

class LCA():
    def __init__(self, graph, rootNode=0):
          
          
          
          
        # BFS
          
   
          
          
          
          
        [MASK]

        # construct
          
          
        for k in range(self.Log_N):
              
            for i in range(self.N):
                if S[i] is None:
                    continue
                  
            self.kprev.append(T)
              

    # LCA
    def query(self, u, v):
            
        if dd < 0:
                
              
        
        # set same Depth
        for k in range(self.Log_N+1):
            if dd & 1:
                  
              
        
        if u == v:
            return u
        
        for k in reversed(range(self.Log_N)):
              
              
            if pu != pv:
                    
        
        return self.kprev[0][u]

"""
if __name__ == "__main__":
    import sys
    input = sys.stdin.readline

    N = int(input())
    graph = [[] for _ in range(N)]
    for _ in range(N-1):
        a, b = map(int, input().split())
        graph[a-1].append(b-1)
        graph[b-1].append(a-1)
    
    Q = int(input())
    Query = [list(map(int, input().split())) for _ in range(Q)]

    lca = LCA(graph)
    for a, b in Query:
        r = lca.query(a-1, b-1)
        d = lca.Depth[a-1] + lca.Depth[b-1] - 2*lca.Depth[r]
        print(d+1)
"""

import sys
input = sys.stdin.readline
from bisect import bisect_right

N = int(input())
A = list(map(int, input().split()))
L = int(input())
Q = int(input())
Query = [list(map(int, input().split())) for _ in range(Q)]

graph = [[] for _ in range(N)]
for i, a in enumerate(A):
       
    graph[j].append(i)
    graph[i].append(j)


lca = LCA(graph, rootNode=N-1)
for a, b in Query:
      
      ;  
    if b < a:
            
    for k in reversed(range(lca.Log_N)):
          
        if nextnode is None:
            continue
        else:
            if nextnode == b:
                  
                break
            elif A[nextnode] < A[b]:
                  
                  
    if nextnode != b:
          
    print(d)