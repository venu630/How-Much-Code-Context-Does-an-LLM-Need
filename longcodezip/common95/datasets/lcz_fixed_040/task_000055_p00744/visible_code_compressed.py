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

# ... 



    def bfs(self, s):
        self.level = [-1 for _ in range(self.V)]
        self.level[s] = 0
        que = queue.Queue()
        que.put(s)
        while not que.empty():
            v = que.get()
            for i in range(len(self.G[v])):
                e = self.G[v][i]
                if e['cap'] > 0 and self.level[e['to']] < 0:
                    self.level[e['to']] = self.level[v] + 1
                    que.put(e['to'])

    # 増加パスをdfsで探す


    def dfs(self, v, t, f):
        if v == t: return f
        for i in range(self.iter[v], len(self.G[v])):
            self.iter[v] = i
            e = self.G[v][i]
            if e['cap'] > 0 and self.level[v] < self.level[e['to']]: #流れているかつ、levelが大きいなら
                d = self.dfs(e['to'], t, min(f, e['cap'])) # d:流量
                if d > 0:
                    e['cap'] -= d #使用済みの分だけcapから引く
                    self.G[e['to']][e['rev']]['cap'] += d
                    return d

        return 0



    def max_flow(self, s, t):
        flow = 0
        [MASK]

"""素因数分解"""

# ... 



def lcm(a,b):

    return (a//gcd(a,b)*b)
while True:
    m,n = map(int,readline().split())
    if m == 0 and n == 0:
        break
 

    network = Dinic(m+n+2)
    source = 0
    sink = m+n+1
    blue = []

    red = []
    while len(blue) < m:
        blue += list(map(int,readline().split()))
    while len(red) < n:
        red += list(map(int,readline().split()))
    

    # ... 