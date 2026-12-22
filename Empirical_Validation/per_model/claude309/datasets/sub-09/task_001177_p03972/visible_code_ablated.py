class UnionFind():
    def __init__(self, n):
        self.n = n
        self.root = [-1]*(n+1)
        self.rnk = [0]*(n+1)

    def Find_Root(self, x):
        if(self.root[x] < 0):
            return x
        else:
            self.root[x] = self.Find_Root(self.root[x])
            return self.root[x]
    def Unite(self, x, y):
        x = self.Find_Root(x)
        y = self.Find_Root(y)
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
    p = int(input())
    P.append([p,i,i+1])
    heapq.heappush(PQ,[p,i,i+1])
Q = []
for i in range(H):
    q = int(input())
    Q.append([q,i,i+1])
    heapq.heappush(PQ,[q,i+W+1,i+W+2])

uf = UnionFind(H+W+2)
a = W+1
b = H+1
ans = 0

while PQ:
    edge = heapq.heappop(PQ)
    w,s,t = edge[0],edge[1],edge[2]
    if not uf.isSameGroup(s,t):
        uf.Unite(s,t)
        if s < W+1: 
            ans+=w*b
            a-=1
        else:
            ans+=w*a
            b-=1
            
print(ans)