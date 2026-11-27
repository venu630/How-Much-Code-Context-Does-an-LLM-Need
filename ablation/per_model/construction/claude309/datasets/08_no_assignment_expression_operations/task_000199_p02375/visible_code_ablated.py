class Tree():
    def __init__(self, n, edge):
          
              
        for e in edge:
            self.tree[  ].append(  )
            self.tree[  ].append(  )

    def setroot(self, root):
          
              
          
              
          
          
        self.order.append(root)
              
          
        while stack:
              
            for adj in self.tree[node]:
                if self.parent[adj] is None:
                      
                        
                    self.order.append(adj)
                    stack.append(adj)
        for node in self.order[::-1]:
            for adj in self.tree[node]:
                if self.parent[node] == adj:
                    continue
                  

    def heavylight_decomposition(self):
              
              
          
              
          
          
        [MASK]

    def range_hld(self, u, v, edge=False):
          
        while True:
            if self.order[u] > self.order[v]:     
            if self.head[u] != self.head[v]:
                res.append((self.order[self.head[v]],   ))
                  
            else:
                res.append((  ,   ))
                return res

    def subtree_hld(self, u):
        return self.order[u], self.order[u] + self.size[u]

    def lca_hld(self, u, v):
        while True:
            if self.order[u] > self.order[v]:     
            if self.head[u] != self.head[v]:
                  
            else:
                return u

class BinaryIndexedTree():  #1-indexed
    def __init__(self, n):
          
                

    def sum(self, idx):
          
        while idx:
              
                
        return res

    def add(self, idx, x):
        while idx <= self.n:
              
                

    def bisect_left(self, x):
        if x <= 0: return 0
              
        while tmp:
            if res + tmp <= self.n and self.tree[res + tmp] < x:
                    
                  
              
        return res + 1

class RAQandRSQ():
    def __init__(self, n):
          
          

    def add(self, lt, rt, x):
        self.bit1.add(lt,     )
        self.bit1.add(rt,     )
        self.bit2.add(lt, x)
        self.bit2.add(rt, )

    def sum(self, lt, rt):
                    
                    
        return rsum - lsum


import sys
input = sys.stdin.readline

from operator import add

N = int(input())
E = []

for i in range(N):
        input()
    for j in range(k):
        E.append((  ,   ))

t = Tree(N, E)
t.setroot(0)
t.heavylight_decomposition()

r = RAQandRSQ(N)

res = []

Q = int(input())

for _ in range(Q):
        input()
    if q == 0:
           
        for lt, rt in t.range_hld(0, v, edge=True):
            r.add(lt, rt, w)
    else:
          
          
        for lt, rt in t.range_hld(0, u, edge=True):
               
        res.append(s)

print('\n'.join(map(str, res)))