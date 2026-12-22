import sys
from collections import Counter
sys.setrecursionlimit(10**8)
INF = float("inf")


        self.n = n
        self.parents = [-1] * n

        if self.parents[x] < 0:
            return x
        else:
            self.parents[x] = self.find(self.parents[x])
            return self.parents[x]

        x = self.find(x)
        y = self.find(y)

        if x == y:
            return

        if self.parents[x] > self.parents[y]:
            x, y = y, x

        self.parents[x] += self.parents[y]
        self.parents[y] = x

        return -self.parents[self.find(x)]

        return self.find(x) == self.find(y)

        root = self.find(x)
        return [i for i in range(self.n) if self.find(i) == root]

        return [i for i, x in enumerate(self.parents) if x < 0]

        return len(self.roots())

        return {r: self.members(r) for r in self.roots()}

        return '\n'.join('{}: {}'.format(r, self.members(r)) for r in self.roots())


    N = int(input())
    A = list(map(int, input().split()))
    Q = int(input())
    B, C = [0]*Q, [0]*Q
    for i in range(Q):
        B[i], C[i] = map(int, input().split())

    group = [None]*(10**5+1)
    uf = UnionFind(N)


    for i, a in enumerate(A):
        if group[a] is None:
            group[a] = i
        else:
            uf.union(i, group[a])
            group[a] = uf.find(i)

    tot = sum(A)
    for i in range(Q):
        [MASK]
        tot = tot - B[i]*b + C[i]*b
        print(tot)

    return


if __name__ == '__main__':
    main()