import sys
import math
import string
import fractions
import random
from operator import itemgetter
import itertools
from collections import deque
import copy
import heapq
import bisect

MOD = 10 ** 9 + 7
INF = float('inf')
input = lambda: sys.stdin.readline().strip()


def minimum_spanning_tree(n, info):
    """
    頂点の数:nと辺の情報i:infoから最小全域木([[辺の始点の頂点,辺の終点の頂点, 重み], ...])を返す。
    info:[[辺の始点の頂点,辺の終点の頂点, 重み], ...](bellman_ford()の入力形式)
    """
    ans = []
    info.sort(key=itemgetter(2))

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

    uf = UnionFind(n)
    for i in info:
        if not uf.same(i[0], i[1]):
            ans.append(i)
            uf.union(i[0], i[1])
    return ans


def digit_print(num, digit):  # digitは小数何桁まで表示するか。 >= 0
    if digit == 0:
        if type(num) is int:
            return num
        else:
            num = str(num)
            return num[:num.index(".")]
    else:
        if type(num) is int:
            return str(num) + "." + "0" * digit
        else:
            num = str(num) + "0" * digit
            return num[:num.index(".") + digit + 1]


def main():
    data = sys.stdin.read().split()
    index = 0
    while True:
        n = int(data[index]); index += 1
        if n == 0:
            break
        cells = []
        for i in range(n):
            x = float(data[index]); y = float(data[index+1]); z = float(data[index+2]); r = float(data[index+3])
            index += 4
            cells.append((x, y, z, r))
        
        edges = []
        for i in range(n):
            for j in range(i+1, n):
                x1, y1, z1, r1 = cells[i]
                x2, y2, z2, r2 = cells[j]
                dist = math.sqrt((x1-x2)**2 + (y1-y2)**2 + (z1-z2)**2)
                # The corridor length is max(0, distance between centers - sum of radii)
                corridor_length = max(0, dist - r1 - r2)
                edges.append((i, j, corridor_length))
        
        mst_edges = minimum_spanning_tree(n, edges)
        total_length = sum(edge[2] for edge in mst_edges)
        print("{0:.3f}".format(total_length))

if __name__ == '__main__':
    main()

