sys.setrecursionlimit()
INF = float('inf')
mod = 10**9+7
eps = 10**-7
 input()
 input()
 input()
    
     
     
        
        
        pass
         
         
         
         
         
         
         
         
         
        
             
             
          
         
         
         
         
    
     
    
    
        
         
         
     
         
        
      
     
     
     
     
    
         
    
         
     
    
     
    
    
    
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