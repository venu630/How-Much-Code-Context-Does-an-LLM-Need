import sys

from heapq import heappop, heappush
import itertools

"""
・最小費用流。流量2を流せばよい。
・頂点xをx_in,x_outに拡張。x_inからx_outにcapacity1で、価値 a と 0 の辺を貼る
・このままだと最大化問題になっているので、辺のコストをX - a_{ij}とする感じで
"""

    """
    最小費用流。負辺がないと仮定して、BellmanFordを省略している。
    """
        self.N = N
        self.G = [[] for _ in range(N)]
        self.source = source
        self.sink = sink
        
        n1 = len(self.G[fr])
        n2 = len(self.G[to])
        self.G[fr].append([to, cap, cost, n2])
        self.G[to].append([fr, 0, -cost, n1])

             
        N = self.N; G = self.G; source = self.source; sink = self.sink
        INF = 10 ** 18
        prev_v = [0] * N; prev_e = [0] * N 
        H = [0] * N 
        mincost=0
            dist=[INF] * N
            dist[source]=0
            q = [source]
            mask = (1 << 20) - 1
            [MASK]
                   
                H[v] += d
            d = flow; v = sink
                pv = prev_v[v]; pe = prev_e[v]
                cap = G[pv][pe][1]
                    d = cap
                v = pv
            mincost += d * H[sink]
            flow -= d
            v = sink
                pv = prev_v[v]; pe = prev_e[v]
                G[pv][pe][1] -= d
                rev = G[pv][pe][3]
                G[v][rev][1] += d
                v = pv
         

  readline()
  read()



add(fr=source, to=0, cap=2, cost=0)
add(2*H*W-1, sink, 2, 0)

    add(x+x,x+x+1,1,X) 
    add(x+x,x+x+1,1,X - a) 

    x = W * i + j; y = x + 1
    add(x+x+1,y+y,1,0)
    x = W * i + j; y = x + W
    add(x+x+1,y+y,1,0)



print(answer)