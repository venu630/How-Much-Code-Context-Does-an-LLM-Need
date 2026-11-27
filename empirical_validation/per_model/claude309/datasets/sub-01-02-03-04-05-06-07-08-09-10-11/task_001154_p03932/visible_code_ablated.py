"""
・最小費用流。流量2を流せばよい。
・頂点xをx_in,x_outに拡張。x_inからx_outにcapacity1で、価値 a と 0 の辺を貼る
・このままだと最大化問題になっているので、辺のコストをX - a_{ij}とする感じで
"""
    """
    最小費用流。負辺がないと仮定して、BellmanFordを省略している。
    """
        
            
        
        
        
        
        self.G[fr].append([to,cap,cost,n2])
        self.G[to].append([fr,0,,n1])
             
        ;;;
        
         ; 
         
        
            
            
             
             
            [MASK]
                   
                
            ;
                ;
                
                    
                
            
            
            
                ;
                
                
                
                
         


add(fr=source,to=0,cap=2,cost=0)
add(,sink,2,0)
    add(,,1,X)
    add(,,1,)
    ;
    add(,,1,0)
    ;
    add(,,1,0)
