import os
import sys

if os.getenv("LOCAL"):
      open("_in.txt", "r")

sys.setrecursionlimit(  )
INF = float("inf")
IINF = 10 ** 18
MOD = 10 ** 9 + 7




class UnionFind:
    def __init__(self, size=None, nodes=None):
        """
        size か nodes どっちか指定。
        nodes は set、size は list を使う。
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
        """
          
          
        if x == y:
            return

        [MASK]

    def root(self, x):
        """
        x が属する木の root
        :param x:
        """
        if self._parents[x] == x:
            return x
          
        return self._parents[x]

    def size(self, x):
        """
        x が属する木のノード数
        :param x:
        """
        return self._sizes[self.root(x)]


def argsort(li, key=None, reverse=False):
    return [i for _, i in sorted(
        [(a, i) for i, a in enumerate(li)], key=(lambda t: key(t[0])) if key else None, reverse=reverse
    )]


N, M = list(map(int, sys.stdin.buffer.readline().split()))
A, B = list(zip(*[map(int, sys.stdin.buffer.readline().split()) for _ in range(N)]))
VU = [list(map(int, sys.stdin.buffer.readline().split())) for _ in range(M)]


graph = [[] for _ in range(M)]
for v, u in VU:
      
      
    graph[v].append(u)
    graph[u].append(v)

reqs = [max(0, a - b) for a, b in zip(A, B)]
uses = list(B)

idx = argsort(reqs)
uf = UnionFind(size=N)
seen = [False] * N
ans = [INF] * N
for v in idx:
      
      
    for u in graph[v]:
        if not seen[u]:
            continue
        roots.add(uf.root(u))

      
    for r in roots:
          
        
    for r in roots:
                

    for r in roots:
        uf.unite(v, r)
      
      
ans = reqs[uf.root(0)]
print(ans)