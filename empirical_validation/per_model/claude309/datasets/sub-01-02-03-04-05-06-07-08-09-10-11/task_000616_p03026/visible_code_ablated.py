    
            
     
        
        
            
        """辺を加える。edgeは(始点, 終点、重み)からなるリスト
        重みがなければ、重み1とする。
        """
            edge.append(1)
            
            pass
        
        self.E[s].append([t,w])
        self.E[t].append([s,w])
        pass
    """ グラフgにおいて、始点sから各頂点への最短路を求める
    引数
    g: グラフ, s: 始点
    返り値
    dist: 始点からの距離が格納されたリスト
    prev: 始点から最短経路で移動する場合、各頂点に至る前の頂点のリスト
    """
     
    
     
     
    heapq.heappush(Q, (dist[s],s))
        
                
                
                heapq.heappush(Q, (dist[v],v))
     
    
        g.add_edge([,])
    
    
    
    
    c.sort()
    
     
    [MASK]
     
            buf.append(i)
    buf.sort(key=lambda x:dist[x])
        
        
    
    
    
                yield word
    
    
      
      
        
        
        
    solve(N,a,b,c)
    main()