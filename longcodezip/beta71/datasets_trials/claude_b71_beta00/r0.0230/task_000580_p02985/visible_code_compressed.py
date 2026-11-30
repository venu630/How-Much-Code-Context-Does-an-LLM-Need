# ... 



class Tree:


    def __init__(self, n, edges, weight=False):
        self.n = n
        self.adj = [[] for _ in range(n)]
        self.parent = [-1] * self.n
        self.children = [[] for _ in range(self.n)]
        self.dist = [0] * self.n  # 根からの距離
        self.depth = [0] * self.n  # 根からの深さ(cost=1での距離)
        self.order = []
        self.weight = defaultdict(lambda: 10**18)
        if weight:
            for u, v, weight in edges:
                self.adj[u].append(v)
                self.adj[v].append(u)
                self.weight[(u, v)] = weight
                self.weight[(v, u)] = weight
        else:
            for u, v in edges:
                self.adj[u].append(v)
                self.adj[v].append(u)
                self.weight[(u, v)] = 1
                self.weight[(v, u)] = 1



    def set_root(self, root):  # O(n)
        self.order.append(root)
        self.root = root
        stack = [root]
        [MASK]

# ... 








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
    u = stack.pop()
    if u == tree.root:
        for i, v in enumerate(tree.children[u]):
            ans *= k - 1 - i
            ans %= MOD
            stack.append(v)
    else:
        for i, v in enumerate(tree.children[u]):
            ans *= k - 2 - i
            ans %= MOD
            stack.append(v)

print(ans)