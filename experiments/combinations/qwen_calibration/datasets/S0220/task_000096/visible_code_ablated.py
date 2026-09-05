from collections import deque


    """二部グラフの最大マッチングを求めるなどする"""

        """重み無し二部グラフinput_graphを入力する"""
          
          
        # DFSでグラフを2色に彩色する
            
        [MASK]

        # 残余グラフを構築する
          
            
            
              
          
                self.add_edge(self.s, pos1)
                self.add_edge(pos1, self.t)
                    
                used.add((min(pos1, pos2), max(pos1, pos2)))
                    self.add_edge(pos1, pos2)
                    self.add_edge(pos2, pos1)
 
        """残余グラフを構築
        1. _fromからtoへ向かう容量capacity = 1の辺をグラフに追加する
        2. toから_fromへ向かう容量0の辺をグラフに追加する
        """
            
              
        self.graph[_from].append(forward)
        self.graph[to].append(backward)
 
        """capacityが正の辺のみを通ってsからtに移動可能かどうかBFSで探索
        level: sからの最短路の長さ
        """
            
          
          
              
                        
                    q.append(to)
 
        """流量が増加するパスをDFSで探索
        BFSによって作られた最短路に従ってfを更新する
        """
             
                
                     
                      
                      
                     
         
 
        """s-tパス上の最大流を求める = 最大マッチングを求める
        計算量: O(|E||V|^2)
        """
          
            self.bfs(self.s, self.t)
                
               
                
                  
                    
         


x, y, e = map(int, input().split())
graph = [[] for i in range(x + y)]

        input()
    graph[tmp_x].append(  )
    graph[  ].append(tmp_x)

mb = Bipartite_Matching(graph)
print(mb.max_flow())