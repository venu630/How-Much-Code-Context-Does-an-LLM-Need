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




    def find(self, x):
        if self.par[x] < 0:
            return x
        else:
            self.par[x] = self.find(self.par[x])
            return self.par[x]

    # 併合

# ... 



    def size(self, x):

        return -self.par[self.find(x)]
 

n = int(input())
 

l = [[] for i in range(n)]
for i in range(n-1):
    a,b = map(int, input().split())
    # dijkstraのlibraryに合わせるため、距離1を追加

    # ... 

d = dijkstra(n,0,l)
 

p = path_recovery(n-1,d,l)
 

    # ... 

u = UnionFind(n)
 

    # ... 


if u.size(0)>u.size(n-1):
    print('Fennec')
else:
    print('Snuke')