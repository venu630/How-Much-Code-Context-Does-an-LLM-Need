from collections import defaultdict

class Tree:
    def __init__(self, n, edges, weight=False):
        self.n = n
        self.adj = [[] for _ in range(n)]
        self.parent = [-1] * self.n
        self.children = [[] for _ in range(self.n)]
        self.dist = [0] * self.n  
        self.depth = [0] * self.n  
        self.order = []
        self.weight = defaultdict(lambda: 10**18)
            for u, v, weight in edges:
                self.adj[u].append(v)
                self.adj[v].append(u)
                self.weight[(u, v)] = weight
                self.weight[(v, u)] = weight
            for u, v in edges:
                self.adj[u].append(v)
                self.adj[v].append(u)
                self.weight[(u, v)] = 1
                self.weight[(v, u)] = 1

    def set_root(self, root):  
        self.order.append(root)
        self.root = root
        stack = [root]
        [MASK]

    def get_root_path(self, target):
        path = [target]
        v = target
        while v != self.root:
            path.append(self.parent[v])
            v = self.parent[v]
        path.reverse()
        return path

    def get_diameter(self, restore=False):  
        u = self.dist.index(max(self.dist))  
        dist_u = [-1] * self.n
        dist_u[u] = 0
        stack = [u]
        parent_u = [None for _ in range(self.n)]
        while stack:
            v = stack.pop()
            for child in self.adj[v]:
                    dist_u[child] = dist_u[v] + self.weight[(v, child)]
                    parent_u[child] = v
                    stack.append(child)
        diameter = max(dist_u)
        v = dist_u.index(diameter)
            path = [v]
            while v != u:
                v = parent_u[v]
                path.append(v)
            path.reverse()  
            return diameter, path
            return diameter, u, v


    def heavy_light_decompose(self):  
        self.subsize = [1] * self.n  
        self.head = [self.root] * self.n  
        self.tree_order = [0] * self.n

        for v in reversed(self.order):
            v_kids = self.children[v]  
            for i, child in enumerate(v_kids):
                self.subsize[v] += self.subsize[child]
                    v_kids[i], v_kids[0] = v_kids[0], v_kids[i]

        stack = [self.root]
        tree_label = 0
        while stack:
            v = stack.pop()
            self.tree_order[v] = tree_label
            tree_label += 1
            for child in reversed(self.children[v]):  
                    self.head[child] = self.head[v]
                    self.head[child] = child  
                stack.append(child)

    def get_hld_chain_paths(self, u, v):  
        ret = []
        while True:
                u, v = v, u
                ret.append((self.tree_order[u], self.tree_order[v] + 1))
                return ret
                ret.append((self.tree_order[self.head[v]], self.tree_order[v] + 1))
                v = self.parent[self.head[v]]

    def get_hld_lca(self, u, v):  
        while True:  
                u, v = v, u
                return u
            v = self.parent[self.head[v]]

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
    u = stack.pop()
        for i, v in enumerate(tree.children[u]):
            ans *= k - 1 - i
            ans %= MOD
            stack.append(v)
        for i, v in enumerate(tree.children[u]):
            ans *= k - 2 - i
            ans %= MOD
            stack.append(v)

print(ans)