INF = float("inf")
    
    for i, v in enumerate(a):
            
     
        
        
            
        """辺を加える。edgeは(始点, 終点、重み)からなるリスト
        重みがなければ、重み1とする。
        """
            edge.append(1)
            print("error in add_edge")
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
    while len(Q) > 0:
        
        for v, w in g.E[u]:
                
                
                heapq.heappush(Q, (dist[v],v))
     
    
    for _f, _t in zip(a, b):
        g.add_edge([,])
    
    
    
    
    c.sort()
    
     
    [MASK]
     
    for i in range(N):
            buf.append(i)
    buf.sort(key=lambda x:dist[x])
    for b in buf:
        
        
    print(ans)
    print(*haichi)
    
        for line in sys.stdin:
            for word in line.split():
                yield word
    
    
      
      
    for i in range(N-1):
        
        
        
    solve(N,a,b,c)
    main()