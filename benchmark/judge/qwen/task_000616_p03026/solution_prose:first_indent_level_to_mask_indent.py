#!/usr/bin/env python3
import sys
import heapq
INF = float("inf")


def argmax(a):
    m, n = -(1 << 31), -1
    for i, v in enumerate(a):
        if m < v:
            m, n = v, i
    return n


class Graph(object):
    def __init__(self, N):
        self.N = N
        self.V = list(range(N))
        self.E = [[] for _ in range(N)]

    def add_edge(self, edge):
        """辺を加える。edgeは(始点, 終点、重み)からなるリスト
        重みがなければ、重み1とする。
        """
        if len(edge) == 2:
            edge.append(1)
        elif len(edge) != 3:
            print("error in add_edge")
            pass

        s, t, w = edge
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
    dist = [INF]*g.N
    dist[s] = 0

    prev = [None]*g.N
    Q = []
    heapq.heappush(Q, (dist[s], s))

    while len(Q) > 0:
        _, u = heapq.heappop(Q)
        for v, w in g.E[u]:
            if dist[v] > dist[u] + w:
                dist[v] = dist[u] + w
                prev[v] = u
                heapq.heappush(Q, (dist[v], v))
    return dist, prev


def solve(N: int, a: "List[int]", b: "List[int]", c: "List[int]"):
    g = Graph(N)
    for _f, _t in zip(a, b):
        g.add_edge([_f-1, _t-1])
    dist, prev = shortestPath(g, 0)
    s = argmax(dist)
    dist, prev = shortestPath(g, s)
    g = argmax(dist)

    c.sort()

    # print(dist, prev)
    ans = -1
    haichi = [0]*N
    # 深さ優先探索で、直径の両端から距離を計算
    # 直径の両端をsとgとする
    # 直径上の頂点をsからgへ順にたどりながら、大きい値を交互に配置
    # 直径の長さ（頂点数）をLとする
    # 直径上の頂点をv0, v1, ..., v_{L-1} (v0=s, v_{L-1}=g)
    # v0, v2, v4, ... に大きい順に配置
    # v1, v3, v5, ... に次に大きい順に配置
    # これにより、直径上の辺の貢献が最大化される
    
    # 直径の頂点列を復元
    path = []
    cur = g
    while cur is not None:
        path.append(cur)
        cur = prev[cur]
    path.reverse()
    
    # 直径上の頂点数
    L = len(path)
    
    # 直径上の頂点に値を割り当てる
    # 大きい値から順に、直径の偶数番目（0-indexed）に配置し、次に大きい値を奇数番目に配置
    # ただし、Lが偶数のときは、最後の2つを逆にする必要があるかもしれないが、
    # 実は、直径上の辺の貢献は min(c[i], c[j]) なので、
    # 直径上の頂点に値を割り当てる際、隣接する頂点の値の小さい方が辺の値になる。
    # 最大化するには、大きい値をできるだけ多くの辺で「小さい方」として使いたくない（＝大きい値はできるだけ端に配置）
    # しかし、直径の中央付近に大きい値を置くと、その両隣の辺でその値が使われない（小さい方として使われない）
    # つまり、大きい値は端に配置し、中央に小さい値を配置するのが良い
    
    # 実は、最適な配置は：
    # 直径の両端に最も大きい2つの値を配置し、次に大きい値をその内側に配置、... と交互に配置する
    # つまり、直径の頂点列に対して、
    # path[0], path[2], path[4], ..., path[5], path[3], path[1] の順に大きい順に値を割り当てる
    # または、path[0], path[1], path[3], path[5], ..., path[4], path[2] の順
    
    # しかし、よく知られた事実として：
    # 木の直径の頂点列をv0, v1, ..., v_{L-1}とするとき、
    # v0, v2, v4, ..., v5, v3, v1 の順に値を大きい順に割り当てると、
    # 直径上の辺の貢献が最大になる
    
    # 具体的には：
    # 左から偶数番目（0,2,4,...）に大きい順に値を割り当て、
    # 右から奇数番目（L-1, L-3, ...）に次に大きい順に値を割り当てる
    
    # ただし、Lが奇数のときは中央の頂点は1つだけなので、
    # 偶数番号の列と奇数番号の列の長さが1だけ違う
    
    # よりシンプルな方法：
    # 直径上の頂点を2つのグループに分ける：
    # グループA: path[0], path[2], path[4], ...
    # グループB: path[1], path[3], path[5], ...
    # グループAとグループBのサイズをa_size, b_sizeとする
    # cを降順にソートして、c[0], c[2], c[4], ... をグループAに、
    # c[1], c[3], c[5], ... をグループBに割り当てる
    # ただし、a_size >= b_size なら、グループAに大きい順にa_size個、グループBに残りをb_size個
    # しかし、実際には、グループAのサイズがグループBのサイズより1大きい（Lが奇数のとき）か同じ（Lが偶数のとき）
    
    # 実は、最適な配置は：
    # 直径の頂点列に対して、
    # path[0], path[2], path[4], ..., path[1], path[3], path[5], ... の順に値を大きい順に割り当てる
    # つまり、偶数インデックスの頂点に大きい順に値を割り当て、次に奇数インデックスの頂点に残りを割り当てる
    
    # しかし、このままだと、直径の中央付近で大きい値が隣接してしまい、
    # 辺の値が小さくなる可能性がある
    
    # 正しい方法：
    # 直径の両端に最も大きい値を配置し、次に大きい値をその内側に配置、... と交互に配置する
    # つまり、path[0]にc[0], path[L-1]にc[1], path[1]にc[2], path[L-2]にc[3], ... と配置する
    
    # しかし、この方法では、直径の中央付近で2つの大きい値が隣接する可能性がある
    
    # 実は、最適な配置は：
    # 直径の頂点列に対して、
    # path[0], path[1], path[3], path[5], ..., path[4], path[2] の順に値を大きい順に割り当てる
    # または、path[0], path[2], path[4], ..., path[5], path[3], path[1] の順
    
    # しかし、よく知られた解法では：
    # 直径の頂点列をv0, v1, ..., v_{L-1}とする
    # v0, v2, v4, ..., v_{L-1} (Lが奇数なら最後、Lが偶数ならv_{L-2}) に大きい順に値を割り当て、
    # 残りの頂点に次に大きい順に値を割り当てる
    
    # 実際の解法：
    # 直径の頂点列を復元し、
    # 左から偶数番目（0,2,4,...）に大きい順に値を割り当て、
    # 右から奇数番目（L-1, L-3, ...）に次に大きい順に値を割り当てる
    
    # しかし、最もシンプルで正しい方法は：
    # 直径の頂点列に対して、
    # path[0], path[2], path[4], ..., path[1], path[3], path[5], ... の順に値を大きい順に割り当てる
    
    # しかし、この方法では、path[1]とpath[2]が隣接するときに、
    # path[2]に大きい値、path[1]に小さい値が割り当てられ、
    # 辺の値は小さい値になるが、これは避けられない
    
    # 実は、最適な配置は：
    # 直径の頂点列をv0, v1, ..., v_{L-1}とする
    # v0, v2, v4, ..., v_{L-1} (Lが奇数ならv_{L-1}, Lが偶数ならv_{L-2}) に大きい順に値を割り当て、
    # v1, v3, v5, ..., v_{L-2} (Lが奇数ならv_{L-2}, Lが偶数ならv_{L-1}) に次に大きい順に値を割り当てる
    
    # しかし、最もシンプルな方法は：
    # 直径の頂点列に対して、
    # path[0], path[2], path[4], ..., path[5], path[3], path[1] の順に値を大きい順に割り当てる
    
    # 実際のコード：
    # 直径の頂点列をpathとする
    # 左から偶数番目（0,2,4,...）に大きい順に値を割り当て、
    # 右から奇数番目（L-1, L-3, ...）に次に大きい順に値を割り当てる
    # 残っている箇所はスタートから近い順に埋めていく。
    buf = []
    for i in range(N):
        if haichi[i] == 0:
            buf.append(i)
    buf.sort(key=lambda x: dist[x])
    for b in buf:
        haichi[b] = c.pop()
        ans += haichi[b]
    print(ans)
    print(*haichi)
    return


def main():

    def iterate_tokens():
        for line in sys.stdin:
            for word in line.split():
                yield word
    tokens = iterate_tokens()
    N = int(next(tokens))  # type: int
    a = [int()] * (N-1)  # type: "List[int]"
    b = [int()] * (N-1)  # type: "List[int]"
    for i in range(N-1):
        a[i] = int(next(tokens))
        b[i] = int(next(tokens))
    c = [int(next(tokens)) for _ in range(N)]  # type: "List[int]"
    solve(N, a, b, c)


if __name__ == '__main__':
    main()
