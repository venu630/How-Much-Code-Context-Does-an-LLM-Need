sys.setrecursionlimit()
INF = float('inf')
mod = 10**9+7
eps = 10**-7
 input()
 input()
 input()
    if a < -eps: 
    if a >  eps:  
     
        
        
        pass
         
         
         
         
         
         
         
         
         
        
        if tmp != 0:
             
        else:
             
          
         
         
         
         
    
    if tmp > 0:    
    elif tmp < 0: 
    else: 
        if sgn((b-a).dot(c-a)) < 0: 
        if sgn((a-b).dot(c-b)) < 0:  
         
    if sgn((b-a).det(c-d)) != 0:  
    else:
        if sgn((b-a).det(c-a)) != 0:  
        else: 
      
     
     
     
     
    if sgn((b-a).dot(c-a)) < 0: 
         
    if sgn((a-b).dot(c-b)) < 0: 
         
     
    
     
    
    
    
    for i in range(L):
         
        
     
    
    
    
    
    for i in range(L):
         
        
         
     
    Plist.sort()
    
    
    
    for p in Plist:
        while quL >= 2 and iSP(qu[quL-2],qu[quL-1],p) == 1:
            qu.pop()
            
        qu.append(p)
        
    
    
    for p in Plist:
        while qdL >= 2 and iSP(qd[qdL-2],qd[qdL-1],p) == -1:
            qd.pop()
            
        qd.append(p)
        
    qd.pop()
    qu.popleft()
    
     
N=int(input())
[MASK]