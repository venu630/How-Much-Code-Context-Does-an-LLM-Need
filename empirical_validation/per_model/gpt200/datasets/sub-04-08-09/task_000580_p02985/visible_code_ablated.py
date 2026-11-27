from collections import defaultdict

class Tree:
    def __init__(self, n, edges, weight=False):
          
              
            
              
              
              
          
           
            for u, v, weight in edges:
                self.adj[u].append(v)
                self.adj[v].append(u)
                   
                   
            for u, v in edges:
                self.adj[u].append(v)
                self.adj[v].append(u)
                   
                   

    def set_root(self, root):  
        self.order.append(root)
          
          
        [MASK]

    def get_root_path(self, target):
          
          
        while v != self.root:
            path.append(self.parent[v])
              
        path.reverse()
        return path

    def get_diameter(self, restore=False):  
            
            
          
          
              
        while stack:
              
            for child in self.adj[v]:
                         
                      
                    stack.append(child)
          
          
              
            while v != u:
                  
                path.append(v)
            path.reverse()  
            return diameter, path
            return diameter, u, v


    def heavy_light_decompose(self):  
              
              
            

        for v in reversed(self.order):
                
            for i, child in enumerate(v_kids):
                  
                        

          
          
        while stack:
              
              
              
            for child in reversed(self.children[v]):  
                      
                        
                stack.append(child)

    def get_hld_chain_paths(self, u, v):  
          
        while True:
                    
                ret.append((self.tree_order[u],   ))
                return ret
                ret.append((self.tree_order[self.head[v]],   ))
                  

    def get_hld_lca(self, u, v):  
        while True:  
                    
                return u
              

    def get_hld_distance(self, u, v):
        return self.dist[u] + self.dist[v] - (2 * self.dist[self.get_hld_lca(u, v)])

    def exist_on_path_hld(self, u, v, x):  
        return self.get_hld_distance(u, x) + self.get_hld_distance(x, v) == self.get_hld_distance(u, v)


n, k = (int(x) for x in input().split())
edges = [tuple(int(x) - 1 for x in input().split()) for _ in range(n - 1)]
MOD = 10**9 + 7
    print(k)
    exit()
    print(k * (k - 1))
    exit()

tree = Tree(n, edges)
tree.set_root(0)
ans = k
stack = [0]
while stack:
      
        for i, v in enumerate(tree.children[u]):
                  
              
            stack.append(v)
        for i, v in enumerate(tree.children[u]):
                  
              
            stack.append(v)

print(ans)