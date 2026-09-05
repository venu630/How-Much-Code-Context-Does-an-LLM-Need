from math import sin, cos, tan, radians
from heapq import heappush, heappop
import sys
readline = sys.stdin.readline
write = sys.stdout.write

def dot3(O, A, B):
       ;    ;    
    return (ax - ox) * (bx - ox) + (ay - oy) * (by - oy)
def cross3(O, A, B):
       ;    ;    
    return (ax - ox) * (by - oy) - (bx - ox) * (ay - oy)
def dist2(A, B):
       ;    
    return (ax - bx) ** 2 + (ay - by) ** 2
def is_intersection(P0, P1, Q0, Q1):
        
        
            
            
                
        return E0 <= dist2(P0, P1) and 0 <= E1
        
        
    return C0 * C1 <= 0 and D0 * D1 <= 0
def convex_hull(ps):
      
      
    for p in ps:
        while len(qs) > 1 and cross3(qs[-1], qs[-2], p) >= 0:
            qs.pop()
        qs.append(p)
      
    for i in range(n-2, -1, -1):
          
        while len(qs) > t and cross3(qs[-1], qs[-2], p) >= 0:
            qs.pop()
        qs.append(p)
    return qs
def cross2(p, q):
    return p[0]*q[1] - p[1]*q[0]
def dot2(p, q):
    return p[0]*q[0] + p[1]*q[1]
def dist1(p):
    return p[0]**2 + p[1]**2
def segment_line_dist_d(x, p0, p1):
           
           
        return cross2(z0, z1)**2 / dist1(z0)
           
    return min(dist1(z1), dist1(z2))

def polygon_contain(x, ps):
        return 0
      
    return (
        all(cross3(ps[i-1], ps[i], x) > 0 for i in range(pl)) or
        all(cross3(ps[i-1], ps[i], x) < 0 for i in range(pl))
    )

def convex_polygon_contain(p0, qs):
      
        return False
      ;   
         
    while left+1 < right:
              
              
              
          
      ;   
        
        
        
          ;   
    return 0 <= v1 and 0 <= v2 and v1 + v2 <= v0

def convex_polygons_intersection(ps, qs):
      ;   
        return 0
        
    while (i < pl or j < ql) and (i < 2*pl) and (j < 2*ql):
             ;      
             ;      

            return 1

            ;     
            ;     

            
            
            

            return 0
              
        [MASK]
    return 0

def find_tangent(p0, qs):
      
      
            
            
       
      ;   ;   ;   
    for i in range(L):
                  
              
              
              
              
    return k0, k1

def tangent_polygon_dist(ps, qs):
      ;   
        
        
          
          
       
        for i in range(pi, qi+1):
              
            for j in range(pj, qj+1):
                     
        for j in range(pj, qj+1):
              
            for i in range(pi, qi+1):
                     
    return res**.5

def polygons_dist(ps, qs):
        return 0
    return tangent_polygon_dist(ps, qs)

def solve():
      readline()
        return False
          
      
    for i in range(N):
             readline()
          
          
        for j in range(k):
               
            Pi.append((x, y))
        readline()
      
        
      
      
          readline()

    for i in range(N):
          
          
        for j in range(len(Pi)):
               
            Pi.append((  ,   ))
        Pi.sort()
          
        #print(P[i])
    P.append([(sx, sy)])
    P.append([(tx, ty)])

          
      
    for i in range(N+2):
        for j in range(i+1, N+2):
                 
       
      
    while que:
           
            continue
        for w in range(N+2):
                
                  
                heappush(que, (n_cost, w))
    print("%.16f" % dist[N+1])
    return True
while solve():
    ...