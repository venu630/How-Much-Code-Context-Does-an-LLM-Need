#C問題
#UnionFind(normal)


class UnionFind():
    # 作りたい要素数nで初期化
    # 使用するインスタンス変数の初期化


    def __init__(self, n):
        self.n = n
        # root[x]<0ならそのノードが根かつその値が木の要素数
        # rootノードでその木の要素数を記録する
        self.root = [-1]*(n+1)
        # 木をくっつける時にアンバランスにならないように調整する
        self.rnk = [0]*(n+1)

    # ノードxのrootノードを見つける

# ... 


    def Unite(self, x, y):
        # 入力ノードのrootノードを見つける
        x = self.Find_Root(x)
        y = self.Find_Root(y)
        # すでに同じ木に属していた場合
        [MASK]
    # xとyが同じグループに属するか判断

# ... 


    def Count(self, x):

        return -self.root[self.Find_Root(x)]
 

    
"""

    # ... 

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
 

    # ... 

print(ans)