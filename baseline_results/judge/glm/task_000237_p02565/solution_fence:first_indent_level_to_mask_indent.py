class CSR:
    def __init__(self, n: int, edges: list):
        self.start = [0] * (n + 1)
        self.elist = [0] * len(edges)
        for e in edges:
            self.start[e[0] + 1] += 1

        for i in range(1, n + 1):
            self.start[i] += self.start[i - 1]

        counter = self.start[::]  # copy
        for e in edges:
            self.elist[counter[e[0]]] = e[1]
            counter[e[0]] += 1


class SccGraph:
    def __init__(self, n: int = 0):
        self.__n = n
        self.__edges = []

    def __len__(self):
        return self.__n

    def add_edge(self, s: int, t: int):
        assert 0 <= s < self.__n and 0 <= t < self.__n
        self.__edges.append([s, t])

    def scc_ids(self):
        g = CSR(self.__n, self.__edges)
        now_ord = group_num = 0
        visited = []
        low = [0] * self.__n
        order = [-1] * self.__n
        ids = [0] * self.__n
        parent = [-1] * self.__n
        for root in range(self.__n):
            if order[root] == -1:
                stack = [root, root]
                while stack:
                    v = stack.pop()
                    if order[v] == -1:
                        visited.append(v)
                        low[v] = order[v] = now_ord
                        now_ord += 1
                        for i in range(g.start[v], g.start[v + 1]):
                            t = g.elist[i]
                            if order[t] == -1:
                                stack += [t, t]
                                parent[t] = v
                            else:
                                low[v] = min(low[v], order[t])

                    else:
                        if low[v] == order[v]:
                            while True:
                                u = visited.pop()
                                order[u] = self.__n
                                ids[u] = group_num
                                if u == v:
                                    break

                            group_num += 1

                        if parent[v] != -1:
                            low[parent[v]] = min(low[parent[v]], low[v])

        for i, x in enumerate(ids):
            ids[i] = group_num - 1 - x

        return group_num, ids

    def scc(self):
        """
        強連結成分のリストを返す。この時、リストはトポロジカルソートされている
        [[強連結成分のリスト], [強連結成分のリスト], ...]
        """
        group_num, ids = self.scc_ids()
        counts = [0] * group_num
        for x in ids:
            counts[x] += 1

        groups = [[] for _ in range(group_num)]
        for i, x in enumerate(ids):
            groups[x].append(i)

        return groups


class TwoSAT():
    def __init__(self, n):
        self.n = n
        self.res = [0]*self.n
        self.scc = SccGraph(2*n)

    def add_clause(self, i, f, j, g):
        # assert 0 <= i < self.n
        # assert 0 <= j < self.n
        self.scc.add_edge(2*i + (not f), 2*j + g)
        self.scc.add_edge(2*j + (not g), 2*i + f)

    def satisfiable(self):
        """
        条件を足す割当が存在するかどうかを判定する。割当が存在するならばtrue、そうでないならfalseを返す。
        """
        group_num, ids = self.scc.scc_ids()
        for i in range(self.n):
            if ids[2*i] == ids[2*i + 1]: return False
            self.res[i] = (ids[2*i] < ids[2*i+1])
        return True

    def result(self):
        """
        最後に呼んだ satisfiable の、クローズを満たす割当を返す。
        """
        return self.res



#############################################################################

import sys
input = sys.stdin.buffer.readline

N, D = map(int, input().split())
XY = []
for _ in range(N):
    X, Y = map(int, input().split())
    XY.append((X, Y))
ts = TwoSAT(N)
    for i in range(N):
        x, y = XY[i]
        # Flag i can be placed at x (True) or y (False)
        # For any two flags i and j, the distance between them must be at least D.
        # We need to add constraints for every pair (i, j) where i < j.
        # If we choose x for i and x for j, then |x_i - x_j| >= D.
        # If we choose x for i and y for j, then |x_i - y_j| >= D.
        # If we choose y for i and x for j, then |y_i - x_j| >= D.
        # If we choose y for i and y for j, then |y_i - y_j| >= D.
        # We can model this with 2-SAT.
        # For each flag i, we have two variables: p_i (True if placed at x_i) and q_i (True if placed at y_i).
        # p_i is equivalent to not q_i.
        # The constraint for flags i and j is:
        # (p_i AND p_j) => (|x_i - x_j| >= D)
        # (p_i AND q_j) => (|x_i - y_j| >= D)
        # (q_i AND p_j) => (|y_i - x_j| >= D)
        # (q_i AND q_j) => (|y_i - y_j| >= D)
        # We can rewrite these implications as clauses.
        # (p_i AND p_j) => C  is equivalent to (not p_i OR not p_j OR C)
        # If C is false, then the clause becomes (not p_i OR not p_j).
        # If C is true, the clause is always satisfied and can be ignored.

        # Let's check for all pairs (i, j) where i < j.
        for j in range(i + 1, N):
            xj, yj = XY[j]
            # Case 1: i at x, j at x
            if abs(x - xj) < D:
                # If both are true, it's invalid. So at least one must be false.
                # not p_i OR not p_j
                # p_i is 2*i, p_j is 2*j
                ts.add_clause(i, True, j, True)

            # Case 2: i at x, j at y
            if abs(x - yj) < D:
                # not p_i OR not q_j
                # q_j is 2*j + 1
                ts.add_clause(i, True, j, False)

            # Case 3: i at y, j at x
            if abs(y - xj) < D:
                # not q_i OR not p_j
                # q_i is 2*i + 1
                ts.add_clause(i, False, j, True)

            # Case 4: i at y, j at y
            if abs(y - yj) < D:
                # not q_i OR not q_j
                ts.add_clause(i, False, j, False)

if ts.satisfiable():
    print('Yes')
    print('\n'.join(map(str, (xy[r] for r, xy in zip(ts.result(), XY)))))
else:
    print('No')
