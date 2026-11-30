# ... 




class UnionFind:

# ... 



    def unite(self, x, y):
        """
        x が属する木と y が属する木を併合
        :param x:
        :param y:
        :return:
        """
        x = self.find(x)
        y = self.find(y)
        if x == y:
            return

        # rank が小さい方が下
        [MASK]

# ... 










    def diff(self, x, y):
        """
        (y の重み) - (x の重み)
        :param x:
        :param y:
        :return:
        """
        if self.find(x) == self.find(y):
            return self._weights[y] - self._weights[x]
        return float("inf")


N = int(sys.stdin.readline())
X, Y = list(zip(*[map(int, sys.stdin.readline().split()) for _ in range(N)]))

yx = defaultdict(lambda: [])
xy = defaultdict(lambda: [])
for x, y in zip(X, Y):
    xy[x].append(y)
    yx[y].append(y)

# x が同じである y をまとめる
uf = UnionFind(size=10 ** 5 + 1)
for ys in xy.values():
    for y1, y2 in zip(ys[1:], ys[:-1]):
        uf.unite(y1, y2)

x_counts = defaultdict(int)
for y, xs in yx.items():
    root = uf.find(y)
    x_counts[root] += 1

ans = 0
for y, cnt in x_counts.items():
    ans += uf.size(y) * cnt
ans -= N
print(ans)