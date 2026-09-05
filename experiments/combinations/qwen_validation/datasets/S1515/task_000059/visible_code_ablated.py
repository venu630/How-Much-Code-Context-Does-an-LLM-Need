
def dot3(O, A, B):
    ;;
        
def cross3(O, A, B):
    ;;
        
def dist2(A, B):
    ;
      
def is_intersection(P0, P1, Q0, Q1):
    
    
        
        
            
          
    
    
      
def convex_hull(ps):
     
    
    for p in ps:
        while len(qs) > 1 and cross3(qs[-1], qs[-2], p) >= 0:
            qs.pop()
        qs.append(p)
    
    for i in range(n-2, -1, -1):
        
        while len(qs) > t and cross3(qs[-1], qs[-2], p) >= 0:
            qs.pop()
        qs.append(p)
     
def cross2(p, q):
     
def dot2(p, q):
     
def dist1(p):
     
def segment_line_dist_d(x, p0, p1):
     
     
         
     
     

def polygon_contain(x, ps):
         
    
     
           
           
    

def convex_polygon_contain(p0, qs):
    
         
    ;
    
    while left+1 < right:
         
            
            
        
    ;
    
    
    
        ;
         

def convex_polygons_intersection(ps, qs):
    ;
         
    
    while (i < pl or j < ql) and (i < 2*pl) and (j < 2*ql):
        ;
        ;

             

        ;
        ;

         
        
        

             
            
        [MASK]
     

def find_tangent(p0, qs):
    
    
     
     
     
    ;;;
    for i in range(L):
         
            
            
            
            
     

def tangent_polygon_dist(ps, qs):
    ;
    
    
        
        
    
        for i in range(pi, qi+1):
            
            for j in range(pj, qj+1):
                
        for j in range(pj, qj+1):
            
            for i in range(pi, qi+1):
                
     

def polygons_dist(ps, qs):
         
     

def solve():
    
         
        
     
    for i in range(N):
        
        
        
        for j in range(k):
            
            Pi.append((x,y))
    
    
    
    
    
    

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
    
     
while solve():
    ...