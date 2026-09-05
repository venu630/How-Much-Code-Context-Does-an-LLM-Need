from math import sin, cos, tan, radians
from heapq import heappush, heappop
import sys

    ;;
        
    ;;
        
    ;
      
    
    
        
        
            
          
    
    
      
     
    
    for p in ps:
        while len(qs) > 1 and cross3(qs[-1], qs[-2], p) >= 0:
            qs.pop()
        qs.append(p)
    
    for i in range(n-2, -1, -1):
        
        while len(qs) > t and cross3(qs[-1], qs[-2], p) >= 0:
            qs.pop()
        qs.append(p)
     
     
     
     
     
     
         
     
     

         
    
     
           
           
    

    
         
    ;
    
    while left+1 < right:
         
            
            
        
    ;
    
    
    
        ;
         

    ;
         
    
    while (i < pl or j < ql) and (i < 2*pl) and (j < 2*ql):
        ;
        ;

             

        ;
        ;

         
        
        

             
            
        [MASK]
     

    
    
     
     
     
    ;;;
    for i in range(L):
         
            
            
            
            
     

    ;
    
    
        
        
    
        for i in range(pi, qi+1):
            
            for j in range(pj, qj+1):
                
        for j in range(pj, qj+1):
            
            for i in range(pi, qi+1):
                
     

         
     

    readline()
         
        
     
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
        
            
        for w in range(N+2):
            
                
                heappush(que, (n_cost,w))
    print("%.16f" % dist[N+1])
     
while solve():
    ...