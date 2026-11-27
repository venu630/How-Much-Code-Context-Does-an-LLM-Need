 
class two_sat:
  def __init__(s):
      
      
  def __init__(s, n):
      
        
        
 
  def add_clause(s, i, f, j, g):
    s.scc.add_edge(     ,     )
    s.scc.add_edge(     ,     )
  
  def satisfiable(s):
      
    for i in range(s._n):
      if id[2 * i] == id[2 * i + 1]: return False
                
    return True
 
  def answer(s): return s._answer
 
 
 
 
 
import copy
import sys
sys.setrecursionlimit(1000000)
 
class csr:
  def __init__(s, n, edges):
          
          
    for e in edges:
          
    for i in range(1, n + 1):
          
      
    for e in edges:
        
        
 
class scc_graph:
 
  def __init__(s, n):
      
      
  def num_vertices(s): return s._n
  def add_edge(s, frm, to): s.edges.append([frm, [to]])
 
  def scc_ids(s):
       
        
      
        
        
        
    def dfs(self, v, now_ord, group_num):
          
        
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
 
  def scc(s):
      
      
        
    for x in ids[1]:   
          
    for i in range(s._n):
      groups[ids[1][i]].append(i)
    return groups
 
def nasu(D, XY):
    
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