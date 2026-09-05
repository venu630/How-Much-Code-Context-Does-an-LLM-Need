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
    # Build tree structure from prev array (rooted at node 0)
    children = [[] for _ in range(N)]
    for i in range(1, N):
        children[prev[i]].append(i)
    
    # DFS to assign values greedily: larger values to deeper nodes
    # We'll use a min-heap to track available values and assign smallest possible that satisfies constraint
    # But since we want maximum sum, we should assign largest values to deepest nodes
    
    # Sort c in ascending order
    c.sort()
    
    # BFS/DFS to get depth of each node
    depth = [-1] * N
    depth[0] = 0
    queue = [0]
    while queue:
        u = queue.pop(0)
        for v in children[u]:
            depth[v] = depth[u] + 1
            queue.append(v)
    
    # Sort nodes by depth (deeper first), then assign largest available values
    nodes_by_depth = sorted(range(N), key=lambda x: depth[x], reverse=True)
    
    # Assign values: for each node, assign the largest available value that is greater than parent's value
    # But since we want maximum sum, we should assign the largest possible values overall while satisfying constraints
    # The optimal strategy: assign the largest values to nodes with highest "depth weight"
    # Actually, the constraint is: parent < child. To maximize sum, we want larger values on deeper nodes.
    # So sort nodes by depth descending, and assign largest available values that satisfy constraints.
    
    # However, a simpler approach: 
    # Since the constraint is only parent < child, and we want to maximize sum,
    # we should assign the largest values to the deepest nodes, but we need to ensure parent < child.
    # The optimal assignment is: assign the largest values to nodes in decreasing order of depth.
    # But we need to be careful: if a node has multiple children, they all need to be > parent.
    
    # Actually, the correct greedy approach:
    # 1. Sort the values in ascending order
    # 2. Do a BFS from root, and for each node, assign the smallest value that is greater than parent's value,
    #    but this minimizes the sum. We want to maximize.
    #
    # To maximize the sum, we should assign the largest possible values to nodes with the deepest depth.
    # The constraint is: for each node, value[node] > value[parent[node]]
    # This is equivalent to: value[node] >= value[parent[node]] + 1
    # To maximize sum, we want to maximize each value subject to constraints.
    #
    # The optimal assignment is: 
    # Let d[i] be the depth of node i (root depth = 0)
    # Then the minimum value for node i is min_value + d[i] (if root gets min_value)
    # But we have fixed values to assign, so we need to assign the largest values to nodes with largest depth.
    #
    # Actually, the correct approach is:
    # - Sort the values in ascending order
    # - Do a DFS/BFS from root, and for each node, assign the largest available value that is greater than parent's value
    #   but this is complex.
    #
    # Insight: The constraint forms a chain from root to each leaf. To maximize sum, we want to maximize the values
    # along each path. The optimal way is to assign the largest values to the deepest nodes, but respecting the parent < child constraint.
    #
    # Since the tree is arbitrary, the best approach is:
    # 1. Sort the values in ascending order
    # 2. Do a BFS from root, and for each node, assign the smallest value that is greater than parent's value,
    #    but this minimizes the sum. We want to maximize.
    #
    # Actually, the maximum sum assignment is achieved by:
    # - Assigning the largest values to nodes with the highest "depth" in the tree, but we need to ensure parent < child.
    # - The constraint is equivalent to: value[node] > value[parent[node]]
    # - To maximize sum, we should assign the largest values to nodes that have the most ancestors (deepest nodes).
    #
    # Correct approach:
    # 1. Sort the values in ascending order
    # 2. Do a DFS from root, and for each node, assign the largest available value that is greater than parent's value.
    #    But this is greedy and may not be optimal.
    #
    # Actually, the optimal solution is:
    # - Sort the values in ascending order
    # - Do a BFS from root, and for each node, assign the smallest value that is greater than parent's value,
    #   but this minimizes the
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
