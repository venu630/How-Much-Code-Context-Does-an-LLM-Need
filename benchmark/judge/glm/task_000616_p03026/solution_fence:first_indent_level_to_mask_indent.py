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
    # Find the diameter of the tree (the longest path between any two nodes)
    # The first BFS finds one end of the diameter (s)
    # The second BFS finds the other end (g) and the distances from s to all nodes
    # The third BFS finds the distances from g to all nodes
    # The node with the maximum distance from g is the other end of the diameter
    # The diameter is the path between s and g
    # The maximum score is achieved by placing the largest numbers on the nodes of the diameter
    # and the remaining numbers on the other nodes in any order.
    # The score is the sum of the numbers on the edges of the diameter.
    # The numbers on the diameter should be the largest N-1 numbers, with the smallest number
    # on one of the ends of the diameter and the rest in increasing order along the path.
    # The remaining numbers can be placed arbitrarily on the other nodes.

    # We need to reconstruct the path from s to g
    # We have the prev array from the second BFS (from s)
    path = []
    cur = g
    while cur is not None:
        path.append(cur)
        cur = prev[cur]
    path.reverse()

    # The path now contains the nodes of the diameter in order from s to g
    # The length of the path is the number of nodes in the diameter
    # The number of edges in the diameter is len(path) - 1
    # We need to assign the largest len(path) - 1 numbers to the edges
    # This is done by assigning the largest numbers to the internal nodes of the path
    # and the smallest of these to one of the ends.
    # The optimal assignment is to sort the list c in ascending order.
    # Then, assign the smallest number in the path to one end (s or g),
    # and the next largest numbers to the adjacent nodes, and so on.
    # The remaining numbers can be assigned to the other nodes.

    # Sort the list c in ascending order
    c.sort()

    # The largest numbers will be used for the internal nodes of the diameter
    # The smallest number in the path will be at one of the ends.
    # We will assign the numbers to the path nodes in increasing order.
    # The numbers for the path are the largest len(path) numbers.
    path_nums = c[-len(path):]
    other_nums = c[:-len(path)]

    # Assign the numbers to the path nodes in increasing order
    # The smallest number in path_nums goes to one end (s)
    # The next smallest goes to the next node, and so on.
    # This ensures that the edge values (min of two adjacent nodes) are as large as possible.
    for i, node in enumerate(path):
        haichi[node] = path_nums[i]

    # The score is the sum of the edge values on the diameter.
    # The edge value is the minimum of the two adjacent nodes.
    # For the path, the edge values are path_nums[0], path_nums[1], ..., path_nums[len(path)-2]
    # because path_nums is sorted in increasing order.
    ans = sum(path_nums[:-1])

    # Assign the remaining numbers to the other nodes.
    # The order does not matter for the score, as these nodes are not on the diameter
    # and their values will not be used in the score calculation.
    other_idx = 0
    for i in range(N):
        if haichi[i] == 0:
            haichi[i] = other_nums[other_idx]
            other_idx += 1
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
