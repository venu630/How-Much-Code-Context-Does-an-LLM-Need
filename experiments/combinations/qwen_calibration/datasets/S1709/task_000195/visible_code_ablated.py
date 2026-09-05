#!/usr/bin/env python3
INF = float("inf")
INF = float("inf")
EPS = 1e-9
    # 二つの円の共通接線の数
    # common tangent of circles
    # 2円の関係性は、同一(=INF), 離れている(=4)、外接(=3)、交わる(=2)、内接(=1)、内包(=0)がある
    # r1 <= r2として一般性を失わない
        
        
    
    # 同一の円
        return INF
    [MASK]
    
    
    return p1*coeff1+p2*coeff2
    
    
        return []
    # 外接
        return [inner(p1,r1,p2,r2)]
    # 内接
        return [p1+r1*(p1-p2)/d]
    # 交わっている場合
            
            
        
         
        
        
        return [
            p1+cmath.rect(r1,phi+angle),
            p1+cmath.rect(r1,phi-angle)
        ]
        return abs(o-p)-r1<EPS
        return abs(o-p)-r1<-EPS
         
    
    
    while right - left > 1e-7:
         
        # 半径をmidとする二つの円の交点を数え上げる
        
         
        for i in range(N):
            for j in range(i+1, N):
                
                    
                    break
                
                break
            
            continue
        # いずれかの交点で、N個全ての円の含まれるetんがあると良い
        for p in intsecs:       # O(N^3)
            
            for i in range(N):
                    
                    break
                
                break
            
            
    
    return
        for line in sys.stdin:
            for word in line.split():
                yield word
    
    # type: int
      # type: "List[int]"
      # type: "List[int]"
    for i in range(N):
        
        
    solve(N,x,y)
    main()