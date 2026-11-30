# ... 




class MinCostFlow:
    """
    最小費用流の ダイクストラ版
    蟻本 P.203
    """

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

            if dist[t] == INF:  # 経路なし(これ以上流せない)
                return -1

            for v in range(self.V):
                self.h[v] += dist[v]

            # 流せる量を取得
            d = self._get_dist(s, t, f)
            res += d * self.h[t]
            f -= d

            # update capacity
            self._update_cap(s, t, d)

        return res


v,e,f = [int(_) for _ in input().split()]
mcf = MinCostFlow(v)
for i in range(e):
    mcf.add_edge( *[int(_) for _ in input().split()])
print(mcf.solve(0,v-1,f))