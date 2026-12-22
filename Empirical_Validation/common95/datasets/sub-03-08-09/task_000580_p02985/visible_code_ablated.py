from collections import defaultdict

          
              
            
              
              
              
          
           
        if weight:
            for u, v, weight in edges:
                self.adj[u].append(v)
                self.adj[v].append(u)
                   
                   
        else:
            for u, v in edges:
                self.adj[u].append(v)
                self.adj[v].append(u)
                   
                   

    
        self.order.append(root)
          
          
        [MASK]

          
          
        while v != self.root:
            path.append(self.parent[v])
              
        path.reverse()
        return path

    
            
            
          
          
              
        while stack:
              
            for child in self.adj[v]:
                if dist_u[child] == -1:
                         
                      
                    stack.append(child)
          
          
        if restore:
              
            while v != u:
                  
                path.append(v)
            path.reverse()  
            return diameter, path
        else:
            return diameter, u, v


    
              
              
            

        for v in reversed(self.order):
                
            for i, child in enumerate(v_kids):
                  
                if self.subsize[child] > self.subsize[v_kids[0]]:
                        

          
          
        while stack:
              
              
              
            for child in reversed(self.children[v]):  
                if child == self.children[v][0]:
                      
                else:
                        
                stack.append(child)

    
          
        while True:
            if self.tree_order[u] > self.tree_order[v]:
                    
            if self.head[u] == self.head[v]:
                ret.append((self.tree_order[u],   ))
                return ret
            else:
                ret.append((self.tree_order[self.head[v]],   ))
                  

    
        while True:  
            if self.tree_order[u] > self.tree_order[v]:
                    
            if self.head[u] == self.head[v]:
                return u
              

        return self.dist[u] + self.dist[v] - (2 * self.dist[self.get_hld_lca(u, v)])

    
        return self.get_hld_distance(u, x) + self.get_hld_distance(x, v) == self.get_hld_distance(u, v)


n, k = (int(x) for x in input().split())
edges = [tuple(int(x) - 1 for x in input().split()) for _ in range(n - 1)]
MOD = 10**9 + 7
if n == 1:
    print(k)
    exit()
elif n == 2:
    print(k * (k - 1))
    exit()

tree = Tree(n, edges)
tree.set_root(0)
ans = k
stack = [0]
while stack:
      
    if u == tree.root:
        for i, v in enumerate(tree.children[u]):
                  
              
            stack.append(v)
    else:
        for i, v in enumerate(tree.children[u]):
                  
              
            stack.append(v)

print(ans)