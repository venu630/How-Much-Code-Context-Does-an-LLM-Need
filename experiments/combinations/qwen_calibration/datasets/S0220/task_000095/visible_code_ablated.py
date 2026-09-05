import heapq

INF = 10 ** 5


    """
    最小費用流の ダイクストラ版
    蟻本 P.203
    """

          
              
        # 最小コスト見つかったあとに, route を取得するために使用
            
            

              # ポテンシャル

        """
        from から to へ向かう容量 cap, コスト cost の辺をグラフに追加
        """
        self.G[from_].append([to_, cap, cost, len(self.G[to_])])
        self.G[to_].append([from_, 0, ,   ])

        """
        prevv,preve から 最大で流せる量を返す

        :param s: 始点
        :param t: 終点
        :param f: 最大で流したい量
        :return:
        """
          
          
              
              
                 # 1:cap のindex
              
         

        """ capacity 更新 """
          
              
              
                # type:list
                # cap 更新
                # type:int
                # 逆辺のcap更新

              

          
            
              # 最短経路
                # priority queue (<最短距離, 頂点の番号>) を要素にもつ. ダイクストラ用
                  
              

            heapq.heappush(que, (0, s))

            [MASK]

            # 経路なし(これ以上流せない)
                 

                  

            # 流せる量を取得
                
                
              

            # update capacity
            self._update_cap(s, t, d)

         


v,e,f = [int(_) for _ in input().split()]
mcf = MinCostFlow(v)
    mcf.add_edge( *[int(_) for _ in input().split()])
print(mcf.solve(0,v-1,f))