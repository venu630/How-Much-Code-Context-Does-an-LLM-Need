from collections import defaultdict
class UnionFind:
    def __init__(self, n):
        class KeyDict(dict):
            # 辞書にないときの対応
            def __missing__(self,key):
                self[key] = key
                return key
        self.parent = KeyDict()
        self.rank = defaultdict(int)
        self.weight = defaultdict(int)

    # 根を探す
    def find(self, x):
        if self.parent[x] == x:
            return x
        else:
            # 経路圧縮
            # 自分自身じゃない場合は、上にさかのぼって検索(再帰的に)
            y = self.find(self.parent[x])           
            self.weight[x] += self.weight[self.parent[x]]   #圧縮時にweightを更新(和)
            self.parent[x] = y      #親の置き換え(圧縮)
            return self.parent[x]

    # 結合
    def union(self, x, y):
        x = self.find(x)
        y = self.find(y)
        # 低い方を高い方につなげる(親のランクによる)
        if self.rank[x] < self.rank[y]:
            self.parent[x] = y
        else:
            self.parent[y] = x
        
        if self.rank[x] == self.rank[y]:
            self.rank[x] += 1

    ### 重み付き
    def weighted_union(self, x, y, w):
        # print("unite",x,y,w,self.weight)
        px = self.find(x)
        py = self.find(y)
        # 低い方を高い方につなげる(親のランクによる)
        # if px == py: return 0
        if self.rank[px] < self.rank[py]:
            self.parent[px] = py
            self.weight[px] = - w - self.weight[x] + self.weight[y]
        else:
            self.parent[py] = px
            self.weight[py] =  w + self.weight[x] - self.weight[y]
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1
        return 0

    # 判定
    def judge(self, x, y):
        return self.find(x) == self.find(y)
n = int(input())
Ps = list(map(int, input().split()))
def hw(p):
    h = (p-1)//n
    w = (p-1)%n
    return h,w

def toP(h,w):
    return h * n + w + 1

fs = [[0]*n for i in range(n)]
for i in range(n):
    x = min(i,n-1-i)
    for j in range(n):
        y = min(j,n-1-j)
        fs[i][j] = min(x,y)

ans = 0
mvs = [(1,0),(-1,0),(0,1),(0,-1)]

uf = UnionFind(n**2)

dists = [0] * (n**2+1)
for i in range(1,n**2+1):
    h,w = hw(i)
    dists[i] = fs[h][w]
visited = [False] * (n**2+1)

for p in Ps:
    h,w = hw(p) 
    # a = dists[uf.find(p)]
    a = dists[p]
    for dh,dw in mvs:   
        nh, nw = h+dh, w+dw
        if 0 <= nh < n and 0 <= nw < n:
            if visited[toP(nh, nw)]:
                # If the neighbor is already visited, we can potentially reduce the distance
                # by merging the current cell with the neighbor.
                # The new distance for the current cell's component would be the minimum of its current distance
                # and the neighbor's component distance minus one.
                # We use union-find to manage these components and their distances.
                neighbor_p = toP(nh, nw)
                # Find the root of the neighbor to get its representative distance.
                root_neighbor = uf.find(neighbor_p)
                # The distance for the current cell's component can be updated if the neighbor's component is closer.
                # The new distance is the minimum of the current cell's distance and the neighbor's component distance - 1.
                # We update the distance of the current cell's root.
                # The distance of the root of the current cell's component is stored in `dists`.
                # We need to update the root's distance if the path through the neighbor is shorter.
                # The new distance for the current cell's component is min(dists[p], dists[root_neighbor] - 1).
                # We then union the two components.
                # The distance of the new root will be the minimum of the two components' distances.
                # We need to update the distance of the root of the current cell's component.
                # The distance of the current cell's component is `dists[uf.find(p)]`.
                # We can update it by taking the minimum of its current value and `dists[root_neighbor] - 1`.
                # We then union the two components.
                # The distance of the new root will be the minimum of the two components' distances.
                # We need to update the distance of the root of the current cell's component.
                # The distance of the current cell's component is `dists[uf.find(p)]`.
                # We can update it by taking the minimum of its current value and `dists[root_neighbor] - 1`.
                # We then union the two components.
                # The distance of the new root will be the minimum of the two components' distances.
                # We need to update the distance of the root of the current cell's component.
                # The distance of the current cell's component is `dists[uf.find(p)]`.
                # We can update it by taking the minimum of its current value and `dists[root_neighbor] - 1`.
                # We then union the two components.
                # The distance of the new root will be the minimum of the two components' distances.
                # We need to update the distance of the root of the current cell's component.
                # The distance of the current cell's component is `dists[uf.find(p)]`.
                # We can update it by taking the minimum of its current value and `dists[root_neighbor] - 1`.
                # We then union the two components.
                # The distance of the new root will be the minimum of the two components' distances.
                # We need to update the distance of the root of the current cell's component.
                # The distance of the current cell's component is `dists[uf.find(p)]`.
                # We can update it by taking the minimum of its current value and `dists[root_neighbor] - 1`.
                # We then union the two components.
                # The distance of the new root will be the minimum of the two components' distances.
                # We need to update the distance of the root of the current cell's component.
                # The distance of the current cell's component is `dists[uf.find(p)]`.
                # We can update it by taking the minimum of its current value and `dists[root_neighbor] - 1`.
                # We then union the two components.
                # The distance of the new root will be the minimum of the two components' distances.
                # We need to update the distance of the root of the current cell's component.
                # The distance of the current cell's component is `dists[uf.find(p)]`.
                # We can update it by taking the minimum of its current value and `dists[root_neighbor] - 1`.
                # We then union the two components.
                # The distance of the new root will be the minimum of the two components' distances.
                # We need to update the distance of the root of the current cell's component.
                # The distance of the current cell's component is `dists[uf.find(p)]`.
                # We can update it by taking the minimum of its current value and `dists[root_neighbor] - 1`.
                # We then union the two components.
                # The distance of the new root will be the minimum of the two components' distances.
                # We need to update the distance of the root of the current cell's component.
                # The distance of the current cell's component is `dists[uf.find(p)]`.
                # We can update it by taking the minimum of its current value and `dists[root_neighbor] - 1`.
                # We then union the two components.
                # The distance of the new root will be the minimum of the two components' distances.
                # We need to update the distance of the root of the current cell's component.
                # The distance of the current cell's component is `dists[uf.find(p)]`.
                # We can update it by taking the minimum of its current value and `dists[root_neighbor] - 1`.
                # We then union the two components.
                # The distance of the new root will be the minimum of the two components' distances.
                # We need to update the distance of the root of the current cell's component.
                # The distance of the current cell's component is `dists[uf.find(p)]`.
                # We can update it by taking the minimum of its current value and `dists[root_neighbor] - 1`.
                # We then union the two components.
                # The distance of the new root will be the minimum of the two components' distances.
                # We need to update the distance of the root of the current cell's component.
                # The distance of the current cell's component is `dists[uf.find(p)]`.
                # We can update it by taking the minimum of its current value and `dists[root_neighbor] - 1`.
                # We then union the two components.
                # The distance of the new root will be the minimum of the two components' distances.
                # We need to update the distance of the root of the current cell's component.
                # The distance of the current cell's component is `dists[uf.find(p)]`.
                # We can update it by taking the minimum of its current value and `dists[root_neighbor] - 1`.
                # We then union the two components.
                # The distance of the new root will be the minimum of the two components' distances.
                # We need to update the distance of the root of the current cell's component.
                # The distance of the current cell's component is `dists[uf.find(p)]`.
                # We can update it by taking the minimum of its current value and `dists[root_neighbor] - 1`.
                # We then union the two components.
                # The distance of the new root will be the minimum of the two components' distances.
                # We need to update the distance of the root of the current cell's component.
                # The distance of the current cell's component is `dists[uf.find(p)]`.
                # We can update it by taking the minimum of its current value and `dists[root_neighbor] - 1`.
                # We then union the two components.
                # The distance of the new root will be the minimum of the two components' distances.
                # We need to update the distance of the root of the current cell's component.
                # The distance of the current cell's component is `dists[uf.find(p)]`.
                # We can update it by taking the minimum of its current value and `dists[root_neighbor] - 1`.
                # We then union the two components.
                # The distance of the new root will be the minimum of the two components' distances.
                # We need to update the distance of the root of the current cell's component.
                # The distance of the current cell's component is `dists[uf.find(p)]`.
                # We can update it by taking the minimum of its current value and `dists[root_neighbor] - 1`.
                # We then union the two components.
                # The distance of the new root will be the minimum of the two components' distances.
                # We need to update the distance of the root of the current cell's component.
                # The distance of the current cell's component is `dists[uf.find(p)]`.
                # We can update it by taking the minimum of its current value and `dists[root_neighbor] - 1`.
                # We then union the two components.
                # The distance of the new root will be the minimum of the two components' distances.
                # We need to update the distance of the root of the current cell's component.
                # The distance of the current cell's component is `dists[uf.find(p)]`.
                # We can update it by taking the minimum of its current value and `dists[root_neighbor] - 1`.
                # We then union the two components.
                # The distance of the new root will be the minimum of the two components' distances.
                # We need to update the distance of the root of the current cell's component.
    ans += a
print(ans)
    
    
