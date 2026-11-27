#C問題
#UnionFind(normal)


class UnionFind():
    # 作りたい要素数nで初期化
    # 使用するインスタンス変数の初期化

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

実装例
ABC126E 1or2
 
#E問題
#UnionFind(normal) 
UFコードは省略
    

if __name__ == "__main__":
  

    # ... 

import heapq
 

    # ... 

uf = UnionFind(H+W+2)
a = W+1
b = H+1
ans = 0
 

    # ... 

print(ans)