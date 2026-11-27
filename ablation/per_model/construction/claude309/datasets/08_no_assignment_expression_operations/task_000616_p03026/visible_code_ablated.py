#!/usr/bin/env python3
import sys
import heapq
INF = float("inf")


def argmax(a):
          
    for i, v in enumerate(a):
        if m < v:
                
    return n


class Graph(object):
    def __init__(self, N):
          
          
              

    def add_edge(self, edge):
        """辺を加える。edgeは(始点, 終点、重み)からなるリスト
        重みがなければ、重み1とする。
        """
        if len(edge) == 2:
            edge.append(1)
        elif len(edge) != 3:
            print("error in add_edge")
            pass

            
        self.E[s].append([t, w])
        self.E[t].append([s, w])  # 無向グラフを仮定。逆向きにも辺を張る

        pass


def shortestPath(g: Graph, s: int):
    """ グラフgにおいて、始点sから各頂点への最短路を求める
    引数
    g: グラフ, s: 始点
    返り値
    dist: 始点からの距離が格納されたリスト
    prev: 始点から最短経路で移動する場合、各頂点に至る前の頂点のリスト
    """
      
      

      
      
    heapq.heappush(Q, (dist[s], s))

    while len(Q) > 0:
           
        for v, w in g.E[u]:
            if dist[v] > dist[u] + w:
                    
                  
                heapq.heappush(Q, (dist[v], v))
    return dist, prev


def solve(N: int, a: "List[int]", b: "List[int]", c: "List[int]"):
      
    for _f, _t in zip(a, b):
        g.add_edge([, ])
        
      
        
      

    c.sort()

    # print(dist, prev)
      
      
    [MASK]
    # 残っている箇所はスタートから近い順に埋めていく。
      
    for i in range(N):
        if haichi[i] == 0:
            buf.append(i)
    buf.sort(key=lambda x: dist[x])
    for b in buf:
          
          
    print(ans)
    print(*haichi)
    return


def main():

    def iterate_tokens():
        for line in sys.stdin:
            for word in line.split():
                yield word
      
        # type: int
          # type: "List[int]"
          # type: "List[int]"
    for i in range(N-1):
          
          
            # type: "List[int]"
    solve(N, a, b, c)


if __name__ == '__main__':
    main()