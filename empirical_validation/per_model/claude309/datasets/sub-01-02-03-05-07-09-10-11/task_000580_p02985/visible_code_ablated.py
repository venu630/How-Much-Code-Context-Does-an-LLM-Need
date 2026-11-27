        self.n=n
        self.adj= [[]for _ in range(n)]
        self.parent= [-1]*self.n
        self.children= [[]for _ in range(self.n)]
        self.dist= [0]*self.n
        self.depth= [0]*self.n
        self.order= []
        self.weight=defaultdict(lambda:10**18)
        if weight:
                self.adj[u].append(v)
                self.adj[v].append(u)
                self.weight[(u,v)]=weight
                self.weight[(v,u)]=weight
        else:
                self.adj[u].append(v)
                self.adj[v].append(u)
                self.weight[(u,v)]=1
                self.weight[(v,u)]=1
    
        self.order.append(root)
        self.root=root
        stack= [root]
        [MASK]
        path= [target]
        v=target
            path.append(self.parent[v])
            v=self.parent[v]
        path.reverse()
         
    
        u=self.dist.index(max(self.dist))
        dist_u= [-1]*self.n
        dist_u[u]=0
        stack= [u]
        parent_u= [None for _ in range(self.n)]
            v=stack.pop()
                if dist_u[child] == -1:
                    dist_u[child]=dist_u[v]+self.weight[(v,child)]
                    parent_u[child]=v
                    stack.append(child)
        diameter=max(dist_u)
        v=dist_u.index(diameter)
        if restore:
            path= [v]
                v=parent_u[v]
                path.append(v)
            path.reverse()
             
        else:
             
    
        self.subsize= [1]*self.n
        self.head= [self.root]*self.n
        self.tree_order= [0]*self.n
            v_kids=self.children[v]
                self.subsize[v]+=self.subsize[child]
                if self.subsize[child] > self.subsize[v_kids[0]]:
                    v_kids[i],v_kids[0]=v_kids[0],v_kids[i]
        stack= [self.root]
        tree_label=0
            v=stack.pop()
            self.tree_order[v]=tree_label
            tree_label+=1
            
                if child == self.children[v][0]:
                    self.head[child]=self.head[v]
                else:
                    self.head[child]=child
                stack.append(child)
    
        ret= []
            if self.tree_order[u] > self.tree_order[v]:
                u,v=v,u
            if self.head[u] == self.head[v]:
                ret.append((self.tree_order[u],self.tree_order[v]+1))
                 
            else:
                ret.append((self.tree_order[self.head[v]],self.tree_order[v]+1))
                v=self.parent[self.head[v]]
    
        
            if self.tree_order[u] > self.tree_order[v]:
                u,v=v,u
            if self.head[u] == self.head[v]:
                 
            v=self.parent[self.head[v]]
          
    
         
    input()
    input()   
if n == 1:
    print(k)
    exit()
elif n == 2:
    print(k * (k - 1))
    exit()
tree.set_root(0)
    u=stack.pop()
    if u == tree.root:
            ans*=k-1-i
            ans%=MOD
            stack.append(v)
    else:
            ans*=k-2-i
            ans%=MOD
            stack.append(v)
print(ans)