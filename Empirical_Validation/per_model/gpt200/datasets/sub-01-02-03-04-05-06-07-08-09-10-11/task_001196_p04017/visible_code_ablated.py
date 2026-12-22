        
        
         
        
         
         
         
        
        
        [MASK]
         
        
             
                    
                
            self.kprev.append(T)
            
        
            
            
                
            
             
            
            
                
         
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




    
    
    graph[j].append(i)
    graph[i].append(j)
    
    ;
        
        
            
                
                
                
                
        
    