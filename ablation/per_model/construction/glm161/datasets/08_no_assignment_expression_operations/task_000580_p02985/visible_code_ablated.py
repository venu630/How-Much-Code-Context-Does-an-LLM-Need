from collections import defaultdict

class Tree:
    def __init__(self, n, edges, weight=False):
          
              
            
              
              # 根からの距離
              # 根からの深さ(cost=1での距離)
          
           
        if weight:
            for u, v, weight in edges:
                self.adj[u].append(v)
                self.adj[v].append(u)
                   
                   
        else:
            for u, v in edges:
                self.adj[u].append(v)
                self.adj[v].append(u)
                   
                   

    def set_root(self, root):  # O(n)
        self.order.append(root)
          
          
        [MASK]

    def get_root_path(self, target):
          
          
        while v != self.root:
            path.append(self.parent[v])
              
        path.reverse()
        return path

    def get_diameter(self, restore=False):  # double-sweepで求める  O(n)
            # 根から一番遠いものを根とし、そこから一番遠いものを見つける
            
          
          
              
        while stack:
              
            for child in self.adj[v]:
                if dist_u[child] == -1:
                         
                      
                    stack.append(child)
          
          
        if restore:
              
            while v != u:
                  
                path.append(v)
            path.reverse()  # [u,...,v]
            return diameter, path
        else:
            return diameter, u, v

    # --- Heavy Light Decomposition --- #

    def heavy_light_decompose(self):  # O(n)
              # 部分木の要素数(自分含む)
              # 分割された各部分木の先頭
            

        # 末端の方から各頂点の部分木の要素数(subsize)を計算していって、
        # heavy-nodeがchildren[v][0]に来るようにする
        for v in reversed(self.order):
                # 名前が長いのでalias
            for i, child in enumerate(v_kids):
                  
                if self.subsize[child] > self.subsize[v_kids[0]]:
                        

        # それぞれのnodeについて分割されたchianの先頭(head)を記録
        # また、DFSの行きがけ順をtree_orderとする headの浅い順でchainが入る
          
          
        while stack:
              
              
              
            for child in reversed(self.children[v]):  # スタックを使ったdfsのため逆にしておく
                if child == self.children[v][0]:
                      
                else:
                        # light-nodeは切り離されたsub-treeのheadになる
                stack.append(child)

    def get_hld_chain_paths(self, u, v):  # (u,v)間の経路をchainごとに返す [l,r)
          
        while True:
            if self.tree_order[u] > self.tree_order[v]:
                    
            if self.head[u] == self.head[v]:
                ret.append((self.tree_order[u],   ))
                return ret
            else:
                ret.append((self.tree_order[self.head[v]],   ))
                  

    def get_hld_lca(self, u, v):  # Lowest Common Ancestor
        while True:  # head[u] = head[v] になるまで遡る
            if self.tree_order[u] > self.tree_order[v]:
                    
            if self.head[u] == self.head[v]:
                return u
              

    def get_hld_distance(self, u, v):
        return self.dist[u] + self.dist[v] - (2 * self.dist[self.get_hld_lca(u, v)])

    def exist_on_path_hld(self, u, v, x):  # u,v間の最短経路上にxがあるかどうか
        return self.get_hld_distance(u, x) + self.get_hld_distance(x, v) == self.get_hld_distance(u, v)

# ---------------------- #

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