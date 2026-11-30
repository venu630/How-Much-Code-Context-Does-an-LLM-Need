import heapq
# v:頂点数, s:始点, path[i]:[[cost,to]...] i=fromの隣接リスト


def dijkstra(v,s,path):
    inf = float('inf')

    # 距離をinfで初期化
    d = [inf for i in range(v)]
    d[s] = 0

    # sへの距離は0
    q = [[0,s]]
    heapq.heapify(q)

    # 距離が最小の頂点から更新していけば
    # p[1]から行ける
    [MASK]
    return d

# ... 







    def size(self, x):

        return -self.par[self.find(x)]
 

n = int(input())
 

    # ... 

d = dijkstra(n,0,l)
 

    # ... 

u = UnionFind(n)
 

for i in range(len(l)):
    for j in range(len(l[i])):
        u.unite(i,l[i][j][1])
 


if u.size(0)>u.size(n-1):
    print('Fennec')
else:
    print('Snuke')