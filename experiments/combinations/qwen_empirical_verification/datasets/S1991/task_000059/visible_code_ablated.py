    ;;
        
    ;;
        
    ;
      
    
    
    if C0 == C1 == 0:
        
        
        if not E0 < E1:
            
          
    
    
      
     
    
    for p in ps:
        while len(qs) > 1 and cross3(qs[-1], qs[-2], p) >= 0:
            qs.pop()
        qs.append(p)
    
    for i in range(n-2, -1, -1):
        
        while len(qs) > t and cross3(qs[-1], qs[-2], p) >= 0:
            qs.pop()
        qs.append(p)
     
     
     
     
     
     
    if 0 <= dot2(z0, z1) <= dist1(z0):
         
     
     
    if len(ps) == 1:
         
    
     
           
           
    
    
    if L < 3:
         
    ;
    
    while left+1 < right:
         
        if cross3(q0, p0, qs[mid]) <= 0:
            
        else:
            
    if left == L-1:
        
    ;
    
    
    
    if v0 < 0:
        ;
         
    ;
    if pl == 1 or ql == 1:
         
    
    while (i < pl or j < ql) and (i < 2*pl) and (j < 2*ql):
        ;
        ;
        if is_intersection(ps0, ps1, qs0, qs1):
             
        ;
        ;
         
        
        
        if v == 0 and va < 0 and vb < 0:
             
        if v == 0 and va == 0 and vb == 0:
            
        [MASK]
     
    
    
     
     
     
    ;;;
    for i in range(L):
         
        if v > ma:
            
            
        if v < mi:
            
            
     
    ;
    
    
    if qi < pi:
        
    if qj < pj:
        
    
    if pj < qj:
        for i in range(pi, qi+1):
            
            for j in range(pj, qj+1):
                
    if pi < qi:
        for j in range(pj, qj+1):
            
            for i in range(pi, qi+1):
                
     
    if (convex_polygons_intersection(ps, qs)
            or convex_polygon_contain(ps[0], qs)
            or convex_polygon_contain(qs[0], ps)):
         
     
    readline()
    if N == 0:
         
        
     
    for i in range(N):
        readline()
        
        
        for j in range(k):
            
            Pi.append((x,y))
    readline()
    
    
    
    
    readline()
    for i in range(N):
        
        
        for j in range(len(Pi)):
            
            Pi.append((,))
        Pi.sort()
        
    P.append([(sx,sy)])
    P.append([(tx,ty)])
        
     
    for i in range(N+2):
        for j in range(i+1, N+2):
            
     
    
    while que:
        
        if dist[v] < cost:
            
        for w in range(N+2):
            
            if n_cost < dist[w]:
                
                heappush(que, (n_cost,w))
    print("%.16f" % dist[N+1])
     
while solve():
    ...