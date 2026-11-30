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



    def find(self, x):
        """
        x が属する木の root
        :param x:
        :return:
        """
        if self._parents[x] == x:
            return x
        self._parents[x] = self.find(self._parents[x])
        return self._parents[x]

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
 

    # ... 

# x が同じである y をまとめる
uf = UnionFind(size=10 ** 5 + 1)
for ys in xy.values():
    for y1, y2 in zip(ys[1:], ys[:-1]):
        uf.unite(y1, y2)
 

    # ... 