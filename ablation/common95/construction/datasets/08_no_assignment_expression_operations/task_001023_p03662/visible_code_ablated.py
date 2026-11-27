import heapq
# v:頂点数, s:始点, path[i]:[[cost,to]...] i=fromの隣接リスト
def dijkstra(v,s,path):
      

    # 距離をinfで初期化
          
      

    # sへの距離は0
      
    heapq.heapify(q)

    # 距離が最小の頂点から更新していけば
    # p[1]から行ける
    [MASK]
    return d

def path_recovery(e,d,path):
    # 経路
      
    # 残りの距離
      
    while a!=0:
        for i in range(len(path[e])):
            if d[path[e][i][1]]+path[e][i][0]==a:
                route.append(path[e][i][1])
                  
                  
                break
    route.reverse()
    return route

class UnionFind:
    # 初期化
    def __init__(self, n):
        # 根なら-size, 子なら親の頂点
            
        # 木の高さ
            

    # 検索
    def find(self, x):
        if self.par[x] < 0:
            return x
        else:
              
            return self.par[x]

    # 併合
    def unite(self, x, y):
          
          
        # 異なる集合に属する場合のみ併合
        if x != y:
            # 高い方をxとする。
            if self.rank[x] < self.rank[y]:
                  
            # 同じ高さの時は高さ+1
            if self.rank[x] == self.rank[y]:
                  
            # yの親をxとし、xのサイズにyのサイズを加える
              
              

    # 同集合判定
    def same(self, x, y):
        return self.find(x) == self.find(y)

    # 集合の大きさ
    def size(self, x):
        return -self.par[self.find(x)]

n = int(input())

l = [[] for i in range(n)]
for i in range(n-1):
       input()
    # dijkstraのlibraryに合わせるため、距離1を追加
    l[].append([1,])
    l[].append([1,])

d = dijkstra(n,0,l)

p = path_recovery(n-1,d,l)

x = p[(len(p)-1)//2]
y = p[(len(p)-1)//2+1]

for i in range(len(l[x])):
    if l[x][i][1]==y:
        l[x].pop(i)
        break
for i in range(len(l[y])):
    if l[y][i][1]==x:
        l[y].pop(i)
        break

u = UnionFind(n)

for i in range(len(l)):
    for j in range(len(l[i])):
        u.unite(i,l[i][j][1])


if u.size(0)>u.size(n-1):
    print('Fennec')
else:
    print('Snuke')