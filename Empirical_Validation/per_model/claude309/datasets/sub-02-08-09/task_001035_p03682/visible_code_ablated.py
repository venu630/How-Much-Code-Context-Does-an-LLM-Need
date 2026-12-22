import sys
sys.setrecursionlimit()
from collections import defaultdict

import collections
import itertools
import operator


class UnionFind:
    def __init__(self, elems=None):
        class KeyDict(dict):
            def __missing__(self, key):
                  
                return key

          
          

        if elems is not None:
            for elem in elems:
                    

    def find(self, x):
        if self.parent[x] == x:
            return x
        else:
              
            return self.parent[x]

    def unite(self, x, y):
          
          
        if self.rank[x] < self.rank[y]:
              
        else:
              
        if self.rank[x] == self.rank[y]:
              

    def are_same(self, x, y):
        return self.find(x) == self.find(y)

    def grouper(self):
                
          
        for _, group in itertools.groupby(sorted(roots, key=root), root):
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


for i in range(N):
        input()
    town.append((i, x, y))



[MASK]


for (s,t,w) in sorted(graph, key=lambda x: x[2]):
    if not uf.are_same(s,t):
        uf.unite(s,t)
          
print(cost)