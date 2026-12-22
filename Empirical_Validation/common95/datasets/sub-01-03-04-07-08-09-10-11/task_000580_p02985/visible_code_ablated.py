        
            
         
            
         
         
         
        
            for u, v, weight in edges:
                self.adj[u].append(v)
                self.adj[v].append(u)
                
                
            for u, v in edges:
                self.adj[u].append(v)
                self.adj[v].append(u)
                
                
    
        self.order.append(root)
        
         
        [MASK]
         
        
        while v != self.root:
            path.append(self.parent[v])
            
        path.reverse()
         
    
        
         
        
         
             
        while stack:
            
            for child in self.adj[v]:
                    
                    
                    stack.append(child)
        
        
             
            while v != u:
                
                path.append(v)
            path.reverse()
             
             
    
         
         
         
        for v in reversed(self.order):
            
            for i, child in enumerate(v_kids):
                
                    
         
        
        while stack:
            
            
            
            for child in reversed(self.children[v]):  
                    
                    
                stack.append(child)
    
         
        while True:
                
                ret.append((self.tree_order[u],))
                 
                ret.append((self.tree_order[self.head[v]],))
                
    
        while True:  
                
                 
            
          
    
         
n,k= (int(x)for x in input().split())
edges= [tuple(int(x)-1for x in input().split())for _ in range(n-1)]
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