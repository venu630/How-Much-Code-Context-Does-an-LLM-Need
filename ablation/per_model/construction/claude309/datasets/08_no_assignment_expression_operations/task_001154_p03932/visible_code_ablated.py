import sys
read = sys.stdin.buffer.read
readline = sys.stdin.buffer.readline
readlines = sys.stdin.buffer.readlines

from heapq import heappop, heappush
import itertools

"""
・最小費用流。流量2を流せばよい。
・頂点xをx_in,x_outに拡張。x_inからx_outにcapacity1で、価値 a と 0 の辺を貼る
・このままだと最大化問題になっているので、辺のコストをX - a_{ij}とする感じで
"""

class MinCostFlow:
    """
    最小費用流。負辺がないと仮定して、BellmanFordを省略している。
    """
    def __init__(self, N, source, sink):
          
              
          
          
        
    def add_edge(self, fr, to, cap, cost):
          
          
        self.G[fr].append([to, cap, cost, n2])
        self.G[to].append([fr, 0, , n1])

    def MinCost(self, flow, negative_edge = False):
        if negative_edge:
            raise ValueError
          ;   ;   ;   
            
            ;      # 経路復元用
             # potential
        
        while flow:
              
            
              
                  
            [MASK]
            if dist[sink] == INF:
                raise Exception('No Flow Exists')
            # ポテンシャルの更新
            for v,d in enumerate(dist):
                  
            # 流せる量を取得する
              ;   
            while v != source:
                  ;   
                  
                if d > cap:
                      
                  
            # 流す
                
              
              
            while v != source:
                  ;   
                  
                  
                  
                  
        return mincost

H,W = map(int,readline().split())
A = list(map(int,read().split()))

N = 2 * H * W + 2
source = N-2; sink = N-1

G = MinCostFlow(N,source,sink)
add = G.add_edge
X = 10 ** 6

# スタート地点
add(fr=source, to=0, cap=2, cost=0)
# ゴール
add(, sink, 2, 0)

# x_in to x_out
for x,a in enumerate(A):
    add(,,1,X) # とらない
    add(,,1,  ) # とる

# 左から右への辺
for i,j in itertools.product(range(H),range(W-1)):
          ;     
    add(,,1,0)
# 上から下への辺
for i,j in itertools.product(range(H-1),range(W)):
          ;     
    add(,,1,0)

cost = G.MinCost(2)

# 1点通るごとに、X - costになっている。2人合わせて、(H+W-1) * 2個のXが足されている

answer = 2 * (H+W-1) * X -cost
print(answer)