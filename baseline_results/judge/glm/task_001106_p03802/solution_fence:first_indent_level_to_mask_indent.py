#-------最強ライブラリ2-SAT(Python)------
#最強ライブラリSCC(Python)が必要
 
class two_sat:
  def __init__(s):
    s._n = 0
    s.scc = scc_graph(0)
  def __init__(s, n):
    s._n = n
    s._answer = [False] * n
    s.scc = scc_graph(2 * n)
 
  # クローズを足す
  # クローズってなに
  def add_clause(s, i, f, j, g):
    s.scc.add_edge(2 * i + (not f), 2 * j + (g))
    s.scc.add_edge(2 * j + (not g), 2 * i + (f))
  
  # 判定
  # O(n + m)
  def satisfiable(s):
    id = s.scc.scc_ids()[1]
    for i in range(s._n):
      if id[2 * i] == id[2 * i + 1]: return False
      s._answer[i] = id[2 * i] < id[2 * i + 1]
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
    s.start = [0] * (n + 1)
    s.elist = [[] for _ in range(len(edges))]
    for e in edges:
      s.start[e[0] + 1] += 1
    for i in range(1, n + 1):
      s.start[i] += s.start[i - 1]
    counter = copy.deepcopy(s.start)
    for e in edges:
      s.elist[counter[e[0]]] = e[1]
      counter[e[0]] += 1
 
class scc_graph:
 
  # n 頂点数
  def __init__(s, n):
    s._n = n
    s.edges = []
  def num_vertices(s): return s._n
  # 辺を追加 frm 矢元 to 矢先
  # O(1)
  def add_edge(s, frm, to): s.edges.append([frm, [to]])
 
  # グループの個数と各頂点のグループidを返す
  def scc_ids(s):
    g = csr(s._n, s.edges)
    now_ord = group_num = 0
    visited = []
    low = [0] * s._n
    ord = [-1] * s._n
    ids = [0] * s._n
    # 再帰関数 
    def dfs(self, v, now_ord, group_num):
      low[v] = ord[v] = now_ord
      now_ord += 1
      visited.append(v)
      for i in range(g.start[v], g.start[v + 1]):
        to = g.elist[i][0]
        if ord[to] == -1:
          now_ord, group_num = self(self, to, now_ord, group_num)
          low[v] = min(low[v], low[to])
        else:
          low[v] = min(low[v], ord[to])
      if low[v] == ord[v]:
        while True:
          u = visited.pop()
          ord[u] = s._n
          ids[u] = group_num
          if u == v: break
        group_num += 1
      return now_ord, group_num
 
    for i in range(s._n):
      if ord[i] == -1: now_ord, group_num = dfs(dfs, i, now_ord, group_num)
    for i in range(s._n):
      ids[i] = group_num - 1 - ids[i]
    return [group_num, ids]
 
  # 強連結成分となっている頂点のリストのリスト トポロジカルソート済み
  # O(n + m)
  def scc(s):
    ids = s.scc_ids()
    group_num = ids[0]
    counts = [0] * group_num
    for x in ids[1]: counts[x] += 1
    groups = [[] for _ in range(group_num)]
    for i in range(s._n):
      groups[ids[1][i]].append(i)
    return groups
 
def nasu(D, XY):
  ts = two_sat(N)
  for i in range(N):
    x, y = XY[i]
    # If we choose x_i, then we cannot choose any flag within [x_i - D, x_i + D] from other flags.
    # Similarly for y_i.
    # We can model this as a 2-SAT problem.
    # For each flag i, we have two choices: x_i (represented as 2*i) or y_i (represented as 2*i+1).
    # We add clauses to ensure that if we choose a position for flag i, no other flag j can choose a position within D.
    # For flag i, if we choose x_i, then for any other flag j, we must not choose x_j if |x_i - x_j| < D.
    # This is equivalent to: (x_i -> not x_j) if |x_i - x_j| < D.
    # In 2-SAT, (a -> b) is represented as (~a OR b).
    # So, (x_i -> not x_j) becomes (~x_i OR ~x_j).
    # Similarly, (x_i -> not y_j) if |x_i - y_j| < D.
    # And so on for y_i.
    for j in range(i + 1, N):
      xj, yj = XY[j]
      # Check for conflict between x_i and x_j
      if abs(x - xj) < D:
        # If we choose x_i, we cannot choose x_j. (x_i -> ~x_j)
        # If we choose x_j, we cannot choose x_i. (x_j -> ~x_i)
        ts.add_clause(i, True, j, False)
        ts.add_clause(j, True, i, False)
      # Check for conflict between x_i and y_j
      if abs(x - yj) < D:
        ts.add_clause(i, True, j, True)
        ts.add_clause(j, True, i, False)
      # Check for conflict between y_i and x_j
      if abs(y - xj) < D:
        ts.add_clause(i, False, j, False)
        ts.add_clause(j, True, i, True)
      # Check for conflict between y_i and y_j
      if abs(y - yj) < D:
        ts.add_clause(i, False, j, True)
        ts.add_clause(j, False, i, True)
  if ts.satisfiable():
    return True
  return False

N = int(input())
XY = [list(map(int, input().split())) for _ in range(N)]

ok = 0
ng = 10 ** 9 + 1

while abs(ok - ng) > 1:
  mid = (ok + ng) // 2
  if nasu(mid, XY):
    ok = mid
  else:
    ng = mid

print(ok)
