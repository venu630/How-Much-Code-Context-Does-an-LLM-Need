    """
    最小費用流の ダイクストラ版
    蟻本 P.203
    """
        
            
         
         
         
        """
        from から to へ向かう容量 cap, コスト cost の辺をグラフに追加
        """
        self.G[from_].append([to_,cap,cost,len(self.G[to_])])
        self.G[to_].append([from_,0,,])
        """
        prevv,preve から 最大で流せる量を返す
        :param s: 始点
        :param t: 終点
        :param f: 最大で流したい量
        :return:
        """
        
        
            
            
            
            
         
        """ capacity 更新 """
        
            
            
            
            
            
            
            
        
         
         
             
                
            
            heapq.heappush(que, (0,s))
            [MASK]
            if dist[t] == INF:  
                
                
            
            
            
            self._update_cap(s,t,d)
         
    
    mcf.add_edge( *[int(_)for _ in .split()])
