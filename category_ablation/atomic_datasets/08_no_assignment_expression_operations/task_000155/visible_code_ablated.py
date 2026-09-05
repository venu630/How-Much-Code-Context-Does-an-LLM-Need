from collections import defaultdict
class UnionFind:
    def __init__(self, n):
        class KeyDict(dict):
            # 辞書にないときの対応
            def __missing__(self,key):
                  
                return key
          
          
          

    # 根を探す
    def find(self, x):
        if self.parent[x] == x:
            return x
        else:
            # 経路圧縮
            # 自分自身じゃない場合は、上にさかのぼって検索(再帰的に)
                         
                 #圧縮時にweightを更新(和)
                    #親の置き換え(圧縮)
            return self.parent[x]

    # 結合
    def union(self, x, y):
          
          
        # 低い方を高い方につなげる(親のランクによる)
        if self.rank[x] < self.rank[y]:
              
        else:
              
        
        if self.rank[x] == self.rank[y]:
              

    ### 重み付き
    def weighted_union(self, x, y, w):
        # print("unite",x,y,w,self.weight)
          
          
        # 低い方を高い方につなげる(親のランクによる)
        # if px == py: return 0
        if self.rank[px] < self.rank[py]:
              
                   
        else:
              
                   
        if self.rank[px] == self.rank[py]:
              
        return 0

    # 判定
    def judge(self, x, y):
        return self.find(x) == self.find(y)
n = int(input())
Ps = list(map(int, input().split()))
def hw(p):
      
      
    return h,w

def toP(h,w):
    return h * n + w + 1

fs = [[0]*n for i in range(n)]
for i in range(n):
      
    for j in range(n):
          
          

ans = 0
mvs = [(1,0),(-1,0),(0,1),(0,-1)]

uf = UnionFind(n**2)

dists = [0] * (n**2+1)
for i in range(1,n**2+1):
      
      
visited = [False] * (n**2+1)

for p in Ps:
       
    # a = dists[uf.find(p)]
      
    for dh,dw in mvs:   
        [MASK]
      
print(ans)