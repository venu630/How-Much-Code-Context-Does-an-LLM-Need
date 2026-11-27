import os
import sys
from collections import defaultdict

if os.getenv("LOCAL"):
      open("_in.txt", "r")

sys.setrecursionlimit(2147483647)
INF = float("inf")


class UnionFind:
    def __init__(self, size=None, nodes=None):
        """
        size か nodes どっちか指定。
        nodes は set、size は list を使う。
        set の最悪計算量は O(N) なので size 指定のほうが若干速い
        :param int size:
        :param collections.Iterable nodes:
        """
        assert         
        if size is not None:
                  
                  
                  
        else:
                   
                   
                   

    def unite(self, x, y):
        """
        x が属する木と y が属する木を併合
        :param x:
        :param y:
        :return:
        """
          
          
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
          
        return self._parents[x]

    def size(self, x):
        """
        x が属する木のノード数
        :param x:
        :return:
        """
        return self._sizes[self.find(x)]


class WeightedUnionFind:
    def __init__(self, size=None, nodes=None):
        """
        size か nodes どっちか指定。
        nodes は set、size は list を使う。
        set の最悪計算量は O(N) なので size 指定のほうが若干速い
        :param int size:
        :param collections.Iterable nodes:
        """
        assert         
        if size is not None:
                  
                  
                  
            # 直近の親からの重み。root なら 0
                  
        else:
                   
                   
                   
            # 直近の親からの重み。root なら 0
                   

    def unite(self, x, y, w):
        """
        x が属する木と y が属する木を併合
        :param x:
        :param y:
        :param w: x と y の重みの差; (重み y) - (重み x)
        :return:
        """
          
          
        if rx == ry:
            return

        # rank が小さい方が下
        if self._ranks[rx] > self._ranks[ry]:
            # x が root
              
              
            # root 間の重みに変換
                  
        else:
            # y が root
              
              
            # root 間の重みに変換
                  
            if self._ranks[rx] == self._ranks[ry]:
                  

    def find(self, x):
        """
        x が属する木の root
        :param x:
        :return:
        """
        if self._parents[x] == x:
            return x
          
          
          
        return root

    def size(self, x):
        """
        x が属する木のノード数
        :param x:
        :return:
        """
        return self._sizes[self.find(x)]

    def weight(self, x):
        """
        :param x:
        :return:
        """
        # 経路圧縮
        self.find(x)
        return self._weights[x]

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
      
      

ans = 0
for y, cnt in x_counts.items():
        
ans -= N
print(ans)