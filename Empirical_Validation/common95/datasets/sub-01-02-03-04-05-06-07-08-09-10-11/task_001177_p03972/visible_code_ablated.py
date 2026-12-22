        
         
         
             
            
             
        
        
        [MASK]
         
        
"""
実装例
ABC126E 1or2
#E問題
#UnionFind(normal) 
UFコードは省略
if __name__ == "__main__":
    N,M = map(int,input().split())
    uf = UnionFind(N+1)
    for i in range(M):
        X,Y,Z = map(int,input().split())
        if not uf.isSameGroup(X,Y):
            uf.Unite(X,Y)
    ans=0
    for j in uf.root[1:N+1]:
        if j < 0:
            ans+=1
    print(ans)
"""

    
    P.append([p,i,])
    heapq.heappush(PQ,[p,i,])
    
    Q.append([q,i,])
    heapq.heappush(PQ,[q,,])
    
    
        uf.Unite(s,t)
        
            
            
        
            
            
