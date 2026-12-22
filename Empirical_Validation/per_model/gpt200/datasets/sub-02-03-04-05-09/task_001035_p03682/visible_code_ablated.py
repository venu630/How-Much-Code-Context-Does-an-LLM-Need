import sys
sys.setrecursionlimit(10**7)
from collections import defaultdict

import collections
import itertools
import operator


                self[key] = key
                return key

        self.parent = KeyDict()
        self.rank = collections.defaultdict(int)

                _, _ = self.parent[elem], self.rank[elem]

            return x
            self.parent[x] = self.find(self.parent[x])
            return self.parent[x]

        x = self.find(x)
        y = self.find(y)
            self.parent[x] = y
            self.parent[y] = x
            self.rank[x] += 1

        return self.find(x) == self.find(y)

        roots = [(x, self.find(x_par)) for x, x_par in self.parent.items()]
        root = operator.itemgetter(1)
            yield [x for x, _ in group]


'''
def init(n):
    return list(range(n+1))#
def find(lis, x):
    if lis[x] == x:
        return x
    else:
        lis[x] = find(lis, lis[x])
        return lis[x]

def sameset(lis, x, y):
    return find(lis, x) == find(lis, y)

def union(lis, x, y):
    x = find(lis, x)
    y = find(lis, y)
    if x != y:
        lis[x] = y
'''

  input()


    x, y = map(int, input().split())
    town.append((i, x, y))



[MASK]


        uf.unite(s,t)
        cost += w
print(cost)