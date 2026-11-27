
    
            
            
            uselist[].append()
    
    
        
        
    
        [MASK]
            search(j,pointlist[])
        pass
search(1,0)
            
        """ 重み付き有向辺 """
            
            
        """ 重み付き有向辺
        無向辺を表現したいときは、_fromと_toを逆にした有向辺を加えればよい
        Args:
            V(int): 頂点の数
        """
            
        
        
    @property
        """ 辺数
        無向グラフのときは、辺数は有向グラフの倍になる
        """
         
    @property
        """ 頂点数 """
         
        """ 2頂点と、辺のコストを追加する """
        self.G[_from].append(self.Edge(_to,_cost))
        
        """ 始点sから頂点iまでの最短路を格納したリストを返す 
        Args:
            s(int): 始点s
        Returns:
            d(list): d[i] := 始点sから頂点iまでの最短コストを格納したリスト。
                     到達不可の場合、値はfloat("inf")
        """
         
         
        
        heapq.heappush(que, (0,s))
            
            
                
                    
                    heapq.heappush(que, (d[e.to],e.to))
         
        disdis.add(i,j,1)
        disdis.add(j,i,1)
del d[0]
    
    
        disdis.add(i,j,1)
        disdis.add(j,i,1)
del ddr[0]
	
 	