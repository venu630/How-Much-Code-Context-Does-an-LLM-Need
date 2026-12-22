sys.setrecursionlimit()

    
 
 
 
 
 
    
 
    
    
    
    
 
 
 
        
             
            
             
        
        
        [MASK]
    
    
    
     
        
        edge.append((c,s,t))
    edge.sort()
    
            unite(u,v)
            
    
    main()
"""
 N,M = MI()
    edge = [[] for _ in range(N)]
    for i in range(M):
        s,t,c = MI()
        edge[s].append((c,t))
        edge[t].append((c,s))
    pri_queue = edge[0]
    heapify(pri_queue)
    spanning = set([0])
    ans = 0
    # print(pri_queue)
    while pri_queue:
        cost,to = heappop(pri_queue)
        if to not in spanning:
            # print(to)
            ans += cost
            spanning.add(to)
            for cost,to in edge[to]:
                heappush(pri_queue,(cost,to))
    print(ans)
"""