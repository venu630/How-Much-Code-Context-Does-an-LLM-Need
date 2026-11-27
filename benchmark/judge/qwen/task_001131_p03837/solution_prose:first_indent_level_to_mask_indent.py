import sys
import bisect

input = sys.stdin.readline
sys.setrecursionlimit(100000)
mod = 10 ** 9 + 7
# mod = 998244353


def read_values():
    return map(int, input().split())


def read_index():
    return map(lambda x: int(x) - 1, input().split())


def read_list():
    return list(read_values())


def read_lists(N):
    return [read_list() for n in range(N)]


class UF:
    def __init__(self, N):
        self.state = [-1] * N
        self.rank = [0] * N
        self.num_group = N

    def get_parent(self, a):
        p = self.state[a]
        if p < 0:
            return a

        q = self.get_parent(p)
        self.state[a] = q
        return q

    def make_pair(self, a, b):
        pa = self.get_parent(a)
        pb = self.get_parent(b)
        if pa == pb:
            return

        if self.rank[pa] > self.rank[pb]:
            pa, pb = pb, pa
            a, b = b, a
        elif self.rank[pa] == self.rank[pb]:
            self.rank[pb] += 1

        self.state[pb] += self.state[pa]
        self.state[pa] = pb
        self.state[a] = pb
        self.num_group -= 1

    def is_pair(self, a, b):
        return self.get_parent(a) == self.get_parent(b)

    def get_size(self, a):
        return -self.state[self.get_parent(a)]


class V:
    def __init__(self, f, v=None):
        self.f = f
        self.v = v

    def __str__(self):
        return str(self.v)

    def ud(self, n):
        if n is None:
            return

        if self.v is None:
            self.v = n
            return
        self.v = self.f(self.v, n)


def main():
    N, M = read_values()
    L = []
    for _ in range(M):
        a, b, c = read_values()
        a -= 1
        b -= 1
        L.append((c, a, b))
    L.sort()

    D = [[10 ** 10 for _ in range(N)] for __ in range(N)]
    for i in range(N):
        D[i][i] = 0

    res = 0
    for c, a, b in L:
        # Check if this edge is part of any shortest path
        is_shortest = False
        # For all pairs (i, j), check if going through this edge gives a shortest path
        for i in range(N):
            for j in range(N):
                if i == j:
                    continue
                # Current shortest distance without using this edge
                # But we need to check if using this edge gives the same shortest distance
                # Actually, we can check: if D[i][a] + c + D[b][j] == D[i][j] or D[i][b] + c + D[a][j] == D[i][j]
                # But initially D is large, so we need to compute all-pairs shortest paths first
                pass
        
    # First compute all-pairs shortest paths using Floyd-Warshall
    for i in range(N):
        for j in range(N):
            for k in range(N):
                D[j][k] = min(D[j][k], D[j][i] + D[i][k])
    
    # Now check each edge
    for c, a, b in L:
        # Check if this edge is used in any shortest path
        used = False
        for i in range(N):
            for j in range(N):
                if i == j:
                    continue
                # Check if the edge (a,b) is on a shortest path from i to j
                # Either i -> a -> b -> j or i -> b -> a -> j
                if D[i][a] + c + D[b][j] == D[i][j] or D[i][b] + c + D[a][j] == D[i][j]:
                    used = True
                    break
            if used:
                break
        if used:
            res += 1

    print(M - res)


if __name__ == "__main__":
    main()
