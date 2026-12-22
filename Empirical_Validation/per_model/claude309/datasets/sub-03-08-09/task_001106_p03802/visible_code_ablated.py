 
      
      
      
        
        
 
    s.scc.add_edge(     ,     )
    s.scc.add_edge(     ,     )
  
      
    for i in range(s._n):
      if id[2 * i] == id[2 * i + 1]: return False
                
    return True
 
  return s._answer
 
 
 
 
 
import copy
import sys
sys.setrecursionlimit(1000000)
 
          
          
    for e in edges:
          
    for i in range(1, n + 1):
          
      
    for e in edges:
        
        
 
 
      
      
  return s._n
  s.edges.append([frm, [to]])
 
       
        
      
        
        
        
          
        
      visited.append(v)
      for i in range(g.start[v], g.start[v + 1]):
          
        if ord[to] == -1:
                
             
        else:
             
      if low[v] == ord[v]:
        while True:
            
            
            
          if u == v: break
          
      return now_ord, group_num
 
    for i in range(s._n):
      if ord[i] == -1:       
    for i in range(s._n):
            
    return [group_num, ids]
 
      
      
        
    for x in ids[1]:   
          
    for i in range(s._n):
      groups[ids[1][i]].append(i)
    return groups
 
    
  [MASK]
  if ts.satisfiable():
    return True
  return False

N = int(input())
XY = [list(map(int, input().split())) for _ in range(N)]

ok = 0
ng = 10 ** 9 + 1

while abs(ok - ng) > 1:
        
  if nasu(mid, XY):
      
  else:
      

print(ok)