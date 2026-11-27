#-------最強ライブラリ2-SAT(Python)------
#最強ライブラリSCC(Python)が必要
 
class two_sat:
  def __init__(s):
      
      
  def __init__(s, n):
      
        
        
 
  # クローズを足す
  # クローズってなに
  def add_clause(s, i, f, j, g):
    s.scc.add_edge(     ,     )
    s.scc.add_edge(     ,     )
  
  # 判定
  # O(n + m)
  def satisfiable(s):
      
    for i in range(s._n):
      if id[2 * i] == id[2 * i + 1]: return False
                
    return True
 
  # クローズを満たす割当を返す
  # satisfiableがTrueとなった後に呼ばないと意味ない
  # O(1だよね？）
  def answer(s): return s._answer
 
 
#-------最強ライブラリここまで------
 
 
#-------最強ライブラリSCC(Python)ver25252------
 
import copy
import sys
sys.setrecursionlimit(1000000)
 
class csr:
  # start 頂点iまでの頂点が、矢元として現れた回数
  # elist 矢先のリストを矢元の昇順にしたもの
  def __init__(s, n, edges):
          
          
    for e in edges:
          
    for i in range(1, n + 1):
          
      
    for e in edges:
        
        
 
class scc_graph:
 
  # n 頂点数
  def __init__(s, n):
      
      
  def num_vertices(s): return s._n
  # 辺を追加 frm 矢元 to 矢先
  # O(1)
  def add_edge(s, frm, to): s.edges.append([frm, [to]])
 
  # グループの個数と各頂点のグループidを返す
  def scc_ids(s):
       
        
      
        
        
        
    # 再帰関数 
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
 
  # 強連結成分となっている頂点のリストのリスト トポロジカルソート済み
  # O(n + m)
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