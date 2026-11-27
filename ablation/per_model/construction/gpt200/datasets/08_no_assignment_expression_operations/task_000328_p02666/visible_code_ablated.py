import sys
INF = 1 << 60
MOD = 10**9 + 7 # 998244353
sys.setrecursionlimit(2147483647)
input = lambda:sys.stdin.readline().rstrip()

class modfact(object):
    def __init__(self, n):
                    
        for i in range(1, n + 1):         
              
        for i in range(n - 1, -1, -1):           
            

    def inv(self, n):
        return self._fact[n - 1] * self._invfact[n] % MOD

    def fact(self, n):
        return self._fact[n]

    def invfact(self, n):
        return self._invfact[n]

    def comb(self, n, k):
        if k < 0 or n < k: return 0
        return self._fact[n] * self._invfact[k] % MOD * self._invfact[n - k] % MOD

    def perm(self, n, k):
        if k < 0 or n < k: return 0
        return self._fact[n] * self._invfact[n - k] % MOD

class UnionFind(object):
    def __init__(self, n, recursion = False):
          
            
          

    def root(self, k):
        [MASK]

    def unite(self, i, j):
            
        if i == j: return False
        if self._size[i] < self._size[j]:     
          
          
        return True

    def is_connected(self, i, j):
        return self.root(i) == self.root(j)

    def size(self, k):
        return self._size[self.root(k)]

def resolve():
      input()
                   input()
      

          
    for u, v in enumerate(P):
        if v != -1:
            E[u].append(v)
            E[v].append(u)

    # divide E into connected component
        
      
    def dfs(v):
        if color[v] != -1:
            return False
          
          
        while stack:
              
            for nv in E[v]:
                if color[nv] == -1:
                      
                    stack.append(nv)
        return True
    for v in range(n):
          

    # detect loops for each color with union find
        
      
    for v in range(n):
          
        if nv == -1:
            continue
        if not uf.unite(v, nv):
              

      
    for root in set(uf.root(v) for v in range(n)):
        if not has_loop[color[root]]:
            S.append(uf.size(root))

              
      
          
      
    for s in S:
          
        for i in range(1, l + 1):
                  
              
          

    # i >= 2
      
    for i in range(1, l + 1):
        if i == 1:
                              
        else:
                            
          

    print(ans)
resolve()