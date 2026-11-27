import sys

sys.setrecursionlimit(10000)
INF = float('inf')


        """
        :param collections.Iterable nodes:
        """
               
               
               
               

        """
        x が属する木と y が属する木を併合
        :param x:
        :param y:
        :param w: x と y の重みの差; (重み y) - (重み x)
        :return:
        """
          
          

          
          
        if x == y:
            return

        [MASK]

        """
        x が属する木の root
        :param x:
        :return:
        """
        if self._parents[x] == x:
            return x
          
          
          
        return root

        """
        x が属する木のノード数
        :param x:
        :return:
        """
        return self._sizes[self.find(x)]

        """
        :param x:
        :return:
        """
        self.find(x)
        return self._weights[x]

        """
        (y の重み) - (x の重み)
        :param x:
        :param y:
        :return:
        """
        if self.find(x) == self.find(y):
            return self.weight(y) - self.weight(x)
        return float('inf')


N, M = list(map(int, input().split()))
P = list(map(int, input().split()))

uf = WeightedUnionFind(range(N + 1))
for _ in range(M):
        input()
    uf.unite(x, y, 0)

ans = 0
for i in range(N):
    if uf.find(P[i]) == uf.find(i + 1):
          

print(ans)