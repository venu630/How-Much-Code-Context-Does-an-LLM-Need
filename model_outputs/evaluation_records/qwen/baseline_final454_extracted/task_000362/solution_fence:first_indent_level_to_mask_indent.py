from bisect import bisect_left
from operator import itemgetter

class UnionFind:
    def __init__(self, n):
        self.n = n
        self.parents = [-1] * n

    def find(self, x):
        if self.parents[x] < 0:
            return x
        else:
            self.parents[x] = self.find(self.parents[x])
            return self.parents[x]

    def union(self, x, y):
        x = self.find(x)
        y = self.find(y)

        if x == y:
            return

        if self.parents[x] > self.parents[y]:
            x, y = y, x

        self.parents[x] += self.parents[y]
        self.parents[y] = x

    def size(self, x):
        return -self.parents[self.find(x)]

    def same(self, x, y):
        return self.find(x) == self.find(y)

    def members(self, x):
        root = self.find(x)
        return [i for i in range(self.n) if self.find(i) == root]

    def roots(self):
        return [i for i, x in enumerate(self.parents) if x < 0]

    def group_count(self):
        return len(self.roots())

    def all_group_members(self):
        return {r: self.members(r) for r in self.roots()}

    def __str__(self):
        return '\n'.join('{}: {}'.format(r, self.members(r)) for r in self.roots())

    """
    n個の要素を0 ~ n - 1の番号で管理する。以下の属性およびメソッドを持つ。

    parents
    各要素の親要素の番号を格納するリスト
    要素が根（ルート）の場合は-(そのグループの要素数)を格納する

    find(x)
    要素xが属するグループの根を返す

    union(x, y)
    要素xが属するグループと要素yが属するグループとを併合する

    size(x)
    要素xが属するグループのサイズ（要素数）を返す

    same(x, y)
    要素x, yが同じグループに属するかどうかを返す

    members(x)
    要素xが属するグループに属する要素をリストで返す

    roots()
    すべての根の要素をリストで返す

    group_count()
    グループの数を返す

    all_group_members
    {ルート要素: [そのグループに含まれる要素のリスト], ...}の辞書を返す

    __str__()
    print()での表示用
    ルート要素: [そのグループに含まれる要素のリスト]を文字列で返す
    """

# --------------------- #

n, m = (int(x) for x in input().split())
LRD = [tuple(int(x) for x in input().split()) for _ in range(m)]
LRD.sort(key=itemgetter(0, 1))
INF = 10**18
flags = [False] * n

uf = UnionFind(n)
for l, r, _ in LRD:
    l -= 1
    r -= 1
    uf.union(l, r)

X = [INF] * n
for root in uf.roots():
    X[root] = 0

for l, r, d in LRD:
    l -= 1
    r -= 1
    if uf.same(l, r):
        if X[r] - X[l] != d:
            print("No")
            exit()
    else:
        # When connecting two different components, set the relative position
        root_l = uf.find(l)
        root_r = uf.find(r)
        # We want X[r] = X[l] + d
        # So shift the entire component of root_r so that this holds
        shift = X[l] + d - X[r]
        for i in uf.members(root_r):
            X[i] += shift
        uf.union(root_l, root_r)

X.sort()
xmax = X[bisect_left(X, INF) - 1]
xmin = X[0]
if xmax - xmin >= 10**9:
    print("No")
    exit()

print("Yes")
