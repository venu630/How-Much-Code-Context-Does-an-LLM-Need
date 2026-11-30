#-------最強ライブラリ2-SAT(Python)------
#最強ライブラリSCC(Python)が必要

# ... 





  def satisfiable(s):
    id = s.scc.scc_ids()[1]
    for i in range(s._n):
      if id[2 * i] == id[2 * i + 1]: return False
      s._answer[i] = id[2 * i] < id[2 * i + 1]
    return True
 
  # クローズを満たす割当を返す
  # satisfiableがTrueとなった後に呼ばないと意味ない
  # O(1だよね？）

# ... 


 
class csr:
  # start 頂点iまでの頂点が、矢元として現れた回数
  # elist 矢先のリストを矢元の昇順にしたもの

# ... 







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

# ... 


 
def nasu(D, XY):
  ts = two_sat(N)
  [MASK]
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