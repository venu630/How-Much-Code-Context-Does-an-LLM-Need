#ARC092-C 2D Plane 2N Points
"""
重みなし2部マッチング問題
"""
import sys
readline = sys.stdin.buffer.readline
     

#ネットワークフロー
#最大流,最小カット
import queue
    #Dinic法,O(|E||V|**2) ※但し、実際にはもっと高速な動作

        # v:頂点数
        # G:辺情報.各頂点に対し、[行き先,重み,(この辺を含めず)既に存在する行き先の辺数]
        # level:startからの距離(これはcapacityを考慮しない) bfsで毎回リセットされる
        # iter:各頂点について、どこまで調べ終わったかを記録する
          
          
              
              
              

        # to: 行き先, cap: 容量, rev: 反対側の辺

        # 無向グラフの場合、G[to]の方のcapを0→capにする必要があるので注意.('rev'はそのままで良い)

        self.G[from_].append({'to':to, 'cap':cap, 'rev':len(self.G[to])})
        self.G[to].append({'to':from_, 'cap':0, 'rev':})

    # sからの最短距離をbfsで計算
              
          
          
        que.put(s)
              
                  
                        
                    que.put(e['to'])

    # 増加パスをdfsで探す
         
              
              
            #流れているかつ、levelが大きいなら
                      # d:流量
                       #使用済みの分だけcapから引く
                      
                     

         

          
        [MASK]

"""素因数分解"""
      
      
              
            #もし素因数を重複させたくないならここを加えてfct.append(b)を消す
                fct.append(b)
          
        fct.append(n)
      #リストが帰る
         
         
     
      readline()
        

      
      
      
      
      
          readline()
          readline()
    
                network.add_edge(,,1)
        network.add_edge(source,,1)
        network.add_edge(,sink,1)
    print(network.max_flow(source,sink))