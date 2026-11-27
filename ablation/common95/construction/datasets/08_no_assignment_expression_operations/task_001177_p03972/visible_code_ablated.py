#C問題
#UnionFind(normal)
class UnionFind():
    # 作りたい要素数nで初期化
    # 使用するインスタンス変数の初期化
    def __init__(self, n):
          
        # root[x]<0ならそのノードが根かつその値が木の要素数
        # rootノードでその木の要素数を記録する
          
        # 木をくっつける時にアンバランスにならないように調整する
          

    # ノードxのrootノードを見つける
    def Find_Root(self, x):
        if(self.root[x] < 0):
            return x
        else:
            # ここで代入しておくことで、後の繰り返しを避ける
              
            return self.root[x]
    # 木の併合、入力は併合したい各ノード
    def Unite(self, x, y):
        # 入力ノードのrootノードを見つける
          
          
        # すでに同じ木に属していた場合
        [MASK]
    # xとyが同じグループに属するか判断
    def isSameGroup(self, x, y):
        return self.Find_Root(x) == self.Find_Root(y)

    # ノードxが属する木のサイズを返す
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
        if s < W+1: #P
            
            
        else:#Q
            
            
            
print(ans)