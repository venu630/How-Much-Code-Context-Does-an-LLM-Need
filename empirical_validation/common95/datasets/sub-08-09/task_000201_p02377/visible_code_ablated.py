import heapq

INF = 10 ** 5


class MinCostFlow:
    """
    最小費用流の ダイクストラ版
    蟻本 P.203
    """

    def __init__(self, V):
          
              
            
            

              

    def add_edge(self, from_, to_, cap, cost):
        """
        from から to へ向かう容量 cap, コスト cost の辺をグラフに追加
        """
        self.G[from_].append([to_, cap, cost, len(self.G[to_])])
        self.G[to_].append([from_, 0, ,   ])

    def _get_dist(self, s, t, f):
        """
        prevv,preve から 最大で流せる量を返す

        :param s: 始点
        :param t: 終点
        :param f: 最大で流したい量
        :return:
        """
          
          
        while v != s:
              
              
                 
              
        return d

    def _update_cap(self, s, t, d):
        """ capacity 更新 """
          
        while v != s:
              
              
                
                
                
                

              

    def solve(self, s, t, f):
          
            
              
        while f > 0:
                
            for i in range(self.V):
                  
              

            heapq.heappush(que, (0, s))

            [MASK]

            if dist[t] == INF:  
                return -1

            for v in range(self.V):
                  

                
                
              

            self._update_cap(s, t, d)

        return res


v,e,f = [int(_) for _ in input().split()]
mcf = MinCostFlow(v)
for i in range(e):
    mcf.add_edge( *[int(_) for _ in input().split()])
print(mcf.solve(0,v-1,f))