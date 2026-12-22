class UnionFind():
    def __init__(self, n):
          
          
          

    def Find_Root(self, x):
        if(self.root[x] < 0):
            return x
        else:
              
            return self.root[x]
    def Unite(self, x, y):
          
          
        [MASK]
    def isSameGroup(self, x, y):
        return self.Find_Root(x) == self.Find_Root(y)

    def Count(self, x):
        return -self.root[self.Find_Root(x)]

    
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

import heapq

H,W = map(int,input().split())
PQ = []
P = []
for i in range(W):
      input()
    P.append([p,i,])
    heapq.heappush(PQ,[p,i,])
Q = []
for i in range(H):
      input()
    Q.append([q,i,])
    heapq.heappush(PQ,[q,,])

uf = UnionFind(H+W+2)
a = W+1
b = H+1
ans = 0

while PQ:
      
      
    if not uf.isSameGroup(s,t):
        uf.Unite(s,t)
        if s < W+1: 
            
            
        else:
            
            
            
print(ans)