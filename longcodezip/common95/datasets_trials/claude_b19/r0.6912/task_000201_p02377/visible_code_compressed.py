import heapq

INF = 10 ** 5




class MinCostFlow:
    """
    最小費用流の ダイクストラ版
    蟻本 P.203
    """



    def __init__(self, V):
        self.V = V
        self.G = [[] for _ in range(V)]
        # 最小コスト見つかったあとに, route を取得するために使用
        self.prevv = [INF] * V
        self.preve = [INF] * V

        self.h = [0] * V  # ポテンシャル



    def add_edge(self, from_, to_, cap, cost):
        """
        from から to へ向かう容量 cap, コスト cost の辺をグラフに追加
        """
        self.G[from_].append([to_, cap, cost, len(self.G[to_])])
        self.G[to_].append([from_, 0, -cost, len(self.G[from_]) - 1])



    def _get_dist(self, s, t, f):
        """
        prevv,preve から 最大で流せる量を返す

        :param s: 始点
        :param t: 終点
        :param f: 最大で流したい量
        :return:
        """
        d = f
        v = t
        while v != s:
            pre_v = self.prevv[v]
            pre_edge = self.preve[v]
            d = min(d, self.G[pre_v][pre_edge][1])  # 1:cap のindex
            v = pre_v
        return d

# ... 


 
    def solve(self, s, t, f):
        res = 0
        self.h = [0] * self.V
        dist = [INF] * self.V  # 最短経路
        while f > 0:
            que = []  # priority queue (<最短距離, 頂点の番号>) を要素にもつ. ダイクストラ用
            for i in range(self.V):
                dist[i] = INF
            dist[s] = 0
 

            heapq.heappush(que, (0, s))
 
            [MASK]

    # ... 

        return res
 

v,e,f = [int(_) for _ in input().split()]
mcf = MinCostFlow(v)
for i in range(e):
    mcf.add_edge( *[int(_) for _ in input().split()])
print(mcf.solve(0,v-1,f))