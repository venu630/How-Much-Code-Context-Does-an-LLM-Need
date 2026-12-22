          
              
        for e in edge:
            self.tree[  ].append(  )
            self.tree[  ].append(  )

          
              
          
              
          
          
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
                  

              
              
          
              
          
          
        [MASK]

          
        while True:
            if self.order[u] > self.order[v]:     
            if self.head[u] != self.head[v]:
                res.append((self.order[self.head[v]],   ))
                  
            else:
                res.append((  ,   ))
                return res

        return self.order[u], self.order[u] + self.size[u]

        while True:
            if self.order[u] > self.order[v]:     
            if self.head[u] != self.head[v]:
                  
            else:
                return u


          
                

          
        while idx:
              
                
        return res

        while idx <= self.n:
              
                

        if x <= 0: return 0
              
        while tmp:
            if res + tmp <= self.n and self.tree[res + tmp] < x:
                    
                  
              
        return res + 1

          
          

        self.bit1.add(lt,     )
        self.bit1.add(rt,     )
        self.bit2.add(lt, x)
        self.bit2.add(rt, )

                    
                    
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