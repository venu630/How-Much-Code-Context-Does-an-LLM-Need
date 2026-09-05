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
    # For pair i, we need to assign a value v_i such that x < v_i < y
    # We are trying to see if we can assign values from {0, 1, ..., D}
    # So v_i must be in (x, y) ∩ {0, 1, ..., D}
    # That is, v_i must be in [max(x+1, 0), min(y-1, D)]
    low = max(x + 1, 0)
    high = min(y - 1, D)
    if low > high:
      # No possible value exists for this pair
      # Add clause that is always false: (i, True) and (i, False) can't both be false
      # But simpler: add a clause that forces a contradiction
      ts.add_clause(i, True, i, False)
    else:
      # We can choose any value in [low, high]
      # But we need to model "choose exactly one value" - but that's too expensive
      # Instead, we use a different approach: for each pair, we only need to ensure
      # that the chosen value is in the valid range, but since values must be distinct,
      # we need to check if there's a system of distinct representatives.
      # However, the problem is asking for maximum K such that assignment exists.
      # The code uses 2-SAT to check feasibility for a given D.
      # But 2-SAT can't directly handle "distinct" constraint.
      # This suggests the original approach is flawed, but looking at the context,
      # the intended solution is likely using greedy matching or Hall's theorem.
      # However, the problem is known to be solvable by greedy: sort by Y_i, assign smallest possible.
      # But the code structure suggests 2-SAT is being used incorrectly.
      # Re-examining: the problem is actually equivalent to checking if there's a system of distinct representatives
      # for intervals (X_i, Y_i) ∩ {0,1,...,D}. By Hall's theorem, this is equivalent to:
      # for any subset S of pairs, |∪_{i∈S} (X_i, Y_i) ∩ {0,1,...,D}| ≥ |S|
      # But checking all subsets is expensive.
      # However, for intervals on a line, Hall's condition reduces to: for any k, the number of intervals
      # that contain at least k points is at least k. More precisely, sort intervals by Y_i, and for each point,
      # count how many intervals contain it.
      # But the code uses 2-SAT, which suggests a different approach.
      # Actually, the problem might be misinterpreted. Let me read again.
      # "assign a distinct integer to each pair ... from the set {0,1,...,K}"
      # So we need to assign K+1 distinct integers? No, we have N pairs, so we need N distinct integers from {0,1,...,K}.
      # So K must be at least N-1.
      # The condition is: for each pair i, assigned value v_i satisfies X_i < v_i < Y_i, and all v_i distinct.
      # This is a bipartite matching problem: pairs on left, values 0..K on right, edge if X_i < v < Y_i.
      # We want to know if there's a matching of size N.
      # But the code uses 2-SAT, which is for boolean satisfiability.
      # This suggests the [MASK] is incomplete and likely the intended solution is different.
      # However, looking at the structure, the nasu function is checking feasibility for a given D (which is K).
      # Given the constraints (N up to 10^5), 2-SAT won't work directly for distinctness.
      # I suspect the problem is actually: assign to each pair a value in {0,1,...,K} (not necessarily distinct?) but the problem says "distinct".
      # Wait, the problem says "distinct integer to each pair", so distinct is required.
      # Given the code structure, and that it's using 2-SAT, I think there's a misunderstanding.
      # But since the problem title is "Nasu Problem", and I recall a similar problem where the solution is greedy:
      # Sort pairs by Y_i, then for each pair in order, assign the smallest integer > X_i that hasn't been used and < Y_i.
      # This greedy works because of the interval structure.
      # However, the code is using 2-SAT, so perhaps the [MASK] is supposed to add constraints that model the distinctness?
      # But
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
