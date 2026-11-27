import sys
INF = 1 << 60
MOD = 10**9 + 7 
sys.setrecursionlimit(2147483647)
input = lambda:sys.stdin.readline().rstrip()

                    
        for i in range(1, n + 1):         
              
        for i in range(n - 1, -1, -1):           
            

        return self._fact[n - 1] * self._invfact[n] % MOD

        return self._fact[n]

        return self._invfact[n]

        if k < 0 or n < k: return 0
        return self._fact[n] * self._invfact[k] % MOD * self._invfact[n - k] % MOD

        if k < 0 or n < k: return 0
        return self._fact[n] * self._invfact[n - k] % MOD

          
            
          

        [MASK]

            
        if i == j: return False
        if self._size[i] < self._size[j]:     
          
          
        return True

        return self.root(i) == self.root(j)

        return self._size[self.root(k)]

      input()
                   input()
      

          
    for u, v in enumerate(P):
        if v != -1:
            E[u].append(v)
            E[v].append(u)

        
      
        if color[v] != -1:
            return False
          
          
        while stack:
              
            for nv in E[v]:
                if color[nv] == -1:
                      
                    stack.append(nv)
        return True
    for v in range(n):
          

        
      
    for v in range(n):
          
        if nv == -1:
            continue
        if not uf.unite(v, nv):
              

      
    for root in set(uf.root(v) for v in range(n)):
        if not has_loop[color[root]]:
            S.append(uf.size(root))

              
      
          
      
    for s in S:
          
        for i in range(1, l + 1):
                  
              
          

      
    for i in range(1, l + 1):
        if i == 1:
                              
        else:
                            
          

    print(ans)
resolve()