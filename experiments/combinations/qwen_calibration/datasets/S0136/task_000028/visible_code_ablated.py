#ARC092-C 2D Plane 2N Points
"""
重みなし2部マッチング問題
"""
import sys
readline = sys.stdin.buffer.readline
def even(n): return 1 if n%2==0 else 0

#ネットワークフロー
#最大流,最小カット
import queue
class Dinic():
    #Dinic法,O(|E||V|**2) ※但し、実際にはもっと高速な動作

    def __init__(self, v, inf = 10**10):
        # v:頂点数
        # G:辺情報.各頂点に対し、[行き先,重み,(この辺を含めず)既に存在する行き先の辺数]
        # level:startからの距離(これはcapacityを考慮しない) bfsで毎回リセットされる
        # iter:各頂点について、どこまで調べ終わったかを記録する
          
          
              
              
              

    def add_edge(self, from_, to, cap):
        # to: 行き先, cap: 容量, rev: 反対側の辺

        # 無向グラフの場合、G[to]の方のcapを0→capにする必要があるので注意.('rev'はそのままで良い)

        self.G[from_].append({'to':to, 'cap':cap, 'rev':len(self.G[to])})
        self.G[to].append({'to':from_, 'cap':0, 'rev':})

    # sからの最短距離をbfsで計算
    def bfs(self, s):
              
          
          
        que.put(s)
        while not que.empty():
              
            for i in range(len(self.G[v])):
                  
                        
                    que.put(e['to'])

    # 増加パスをdfsで探す
    def dfs(self, v, t, f):
        return f
        for i in range(self.iter[v], len(self.G[v])):
              
              
            #流れているかつ、levelが大きいなら
                      # d:流量
                       #使用済みの分だけcapから引く
                      
                    return d

        return 0

    def max_flow(self, s, t):
          
        [MASK]

"""素因数分解"""
def factrize(n):
      
      
    while b*b <= n:
        while n % b == 0:
              
            #もし素因数を重複させたくないならここを加えてfct.append(b)を消す
                fct.append(b)
          
        fct.append(n)
    return fct #リストが帰る
def gcd(a,b):
        return a
        return gcd(b,a%b)
def lcm(a,b):
    return (a//gcd(a,b)*b)
while True:
      readline()
        break

      
      
      
      
      
    while len(blue) < m:
          readline()
    while len(red) < n:
          readline()
    
    for i in range(m):
        for j in range(n):
                network.add_edge(,,1)
    for i in range(m):
        network.add_edge(source,,1)
    for i in range(n):
        network.add_edge(,sink,1)
    print(network.max_flow(source,sink))