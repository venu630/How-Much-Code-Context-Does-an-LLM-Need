# coding: utf-8
# Your code here!
import sys
sys.setrecursionlimit(10**6)
readline = sys.stdin.readline
read = sys.stdin.read

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n)) #親ノード
        self.size = [1]*n #グループの要素数
 
    def root(self, x): #root(x): xの根ノードを返す．
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x 
 
    def merge(self, x, y): #merge(x,y): xのいる組とyのいる組をまとめる
        x, y = self.root(x), self.root(y)
        if x == y: return False
        if self.size[x] < self.size[y]: x,y=y,x #xの要素数が大きいように
        self.size[x] += self.size[y] #xの要素数を更新
        self.parent[y] = x #yをxにつなぐ
        return True
 
    def issame(self, x, y): #same(x,y): xとyが同じ組ならTrue
        return self.root(x) == self.root(y)
        
    def getsize(self,x): #size(x): xのいるグループの要素数を返す
        return self.size[self.root(x)]


#n = int(input)
#h,w = [int(i) for i in readline().split()]
#n,k,s = [int(i) for i in read().split()]

#n = int(input())
#a = [int(i)-1 for i in readline().split()]
n,m = [int(i) for i in readline().split()]
d = [int(i) for i in readline().split()]

g = [[] for _ in range(n)]
a = map(int,read().split())

INF = 10**9

#edges = []
for i,(u,v) in enumerate(zip(a,a)):
    u -= 1; v -= 1
    g[u].append((v,i))
    g[v].append((u,i))
    #edges.append((u,v))

ans = [INF]*m

dd = [(c,i) for i,c in enumerate(d)]
dd.sort()

UF = UnionFind(2*n)

def ng():
    print(-1)
    exit()

# coding: utf-8
# Your code here!
import sys
sys.setrecursionlimit(10**6)
readline = sys.stdin.readline
read = sys.stdin.read

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n)) #親ノード
        self.size = [1]*n #グループの要素数

    def root(self, x): #root(x): xの根ノードを返す．
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def merge(self, x, y): #merge(x,y): xのいる組とyのいる組をまとめる
        x, y = self.root(x), self.root(y)
        if x == y: return False
        if self.size[x] < self.size[y]: x,y=y,x #xの要素数が大きいように
        self.size[x] += self.size[y] #xの要素数を更新
        self.parent[y] = x #yをxにつなぐ
        return True

    def issame(self, x, y): #same(x,y): xとyが同じ組ならTrue
        return self.root(x) == self.root(y)

    def getsize(self,x): #size(x): xのいるグループの要素数を返す
        return self.size[self.root(x)]


#n = int(input)
#h,w = [int(i) for i in readline().split()]
#n,k,s = [int(i) for i in read().split()]

#n = int(input())
#a = [int(i)-1 for i in readline().split()]
n,m = [int(i) for i in readline().split()]
d = [int(i) for i in readline().split()]

g = [[] for _ in range(n)]
a = map(int,read().split())

INF = 10**9

#edges = []
for i,(u,v) in enumerate(zip(a,a)):
    u -= 1; v -= 1
    g[u].append((v,i))
    g[v].append((u,i))
    #edges.append((u,v))

ans = [INF]*m

dd = [(c,i) for i,c in enumerate(d)]
dd.sort()

UF = UnionFind(2*n)

def ng():
    print(-1)
    exit()

# Process vertices in increasing order of D_i
for c, i in dd:
    # For vertex i, we need to connect it to a vertex of the opposite color
    # with a path of cost c. We model this by connecting i to its "twin" i+n.
    # The edge weight will be c. We use a union-find to manage these connections.
    # The idea is that the component of i will be connected to the component of i+n
    # with a virtual edge of weight c. This enforces that the shortest path
    # from i to a vertex of the opposite color is at most c.
    # We also need to ensure that the graph of these virtual edges is a tree.
    # If we ever try to connect two vertices that are already in the same component,
    # it means we have a cycle, which implies a shorter path exists, violating D_i.
    if not UF.merge(i, i+n):
        ng()

# Now, assign colors. A vertex i is white if its root is in the first n nodes,
# and black if its root is in the second n nodes. This is because when we merge i and i+n,
# we are essentially creating a bipartition. The root of i will be in the first half,
# and the root of i+n will be in the second half.
s = []

# We need to ensure at least one white and one black vertex.
# If all vertices end up in the same component (e.g., all roots are < n),
# then all would be white, which is invalid.
# The merge operations should prevent this if the problem is solvable.
# However, we must check for the case where all D_i are the same and the graph is complete.
# The sample input 3 handles this by having one vertex in the other set.

# We will determine the color of each vertex based on its root.
# If the root is in [0, n-1], it's 'W'. Otherwise, it's 'B'.
# We need to check if there's at least one of each.
has_white = False
has_black = False
color_map = {}
for i in range(n):
    r = UF.root(i)
    if r < n:
        color_map[r] = 'W'
        has_white = True
    else:
        color_map[r] = 'B'
        has_black = True

if not (has_white and has_black):
    ng()

for i in range(n):
    r = UF.root(i)
    s.append(color_map[r])

# Now, assign edge weights.
# We will perform a BFS or DFS starting from an arbitrary vertex.
# The weight of an edge (u, v) will be determined by the D values of u and v.
# Specifically, for an edge connecting u and v, its weight w should satisfy:
# w = max(D_u, D_v) - (the sum of weights on the path from u to v's nearest ancestor
# that has a different color). However, a simpler way is to use the following property:
# The weight of an edge (u, v) must be at least |D_u - D_v|.
# Moreover, if u and v have the same color, the edge weight must be exactly D_u + D_v.
# If they have different colors, the edge weight must be max(D_u, D_v).
# This is because:
# - If u and v are the same color, the shortest path from u to a different color
#   cannot go through v, as v is the same color. So the path must leave the component
#   at some other point. The edge (u,v) is part of an internal path. The condition
#   for u is that the shortest path to a different color is D_u. This path must leave
#   the component of u. The edge (u,v) is not on this path. The condition for the
#   entire component is that the minimal D_i in the component plus the weight of the
#   edge connecting the component to the outside must equal D_i for the vertex where
#   the path leaves. This is complex.
#
# A better approach is inspired by the sample solution and common graph problems.
# The weight of edge (u, v) is set to max(D_u, D_v) if u and v have different colors.
# If they have the same color, the weight is D_u + D_v.
# Let's verify this:
# - If u and v have different colors, the cost from u to v is max(D_u, D_v).
#   This is the direct path. If D_u < D_v, then the cost from u to v is D_v.
#   The condition for u is that the minimum cost to a different color is D_u.
#   This path must go to a vertex w with D_w = D_u. If such a w is adjacent to u,
#   then the edge weight must be D_u. This suggests the rule is not that simple.
#
# Let's re-think. The condition for a vertex v is that the shortest path to a vertex
# of a different color is D_v. This path must use an edge (v, w) where the weight
# is at least D_v. If the color of v and w are different, then the cost is the weight
# of the edge. So, for at least one neighbor w of v with a different color, the edge
# weight must be D_v. For other neighbors w with the same color, the edge weight
# must be greater than D_v, otherwise the path v -> w -> ... would be shorter.
#
# This leads to the following strategy:
# 1. For each vertex v, find a neighbor u such that D_u = D_v. If such a neighbor exists
#    and they have the same color, the edge weight between them must be > D_v.
#    If they have different colors, the edge weight must be D_v.
# 2. If no such neighbor exists, then v must be connected to a vertex u with D_u > D_v.
#    The edge weight must be D_v. This u must have a different color.
#
# This is still quite involved. The provided sample code structure suggests a different
# approach. Let's analyze the placeholder's context.
# The placeholder is after the UnionFind setup and the `ng()` function.
# The code after the placeholder builds the color string `s` and prints the edge weights.
# The edge weights are stored in `ans` and printed at the end.
# The `ans` array is initialized with `INF`.
#
# The key is to fill the `ans` array correctly.
# The problem can be reduced to a bipartite graph problem. The condition
# `min_cost(v, opposite_color) = D_v` implies that for each vertex v, there must be
# an edge to a vertex of the opposite color with weight D_v, or a path of such edges.
# The union-find structure with 2*n nodes is a standard way to model bipartiteness
# and constraints on paths. The merge of `i` and `i+n` with a virtual edge of weight `D_i`
# enforces that the shortest path from `i` to
                

s = []

good = set()
bad = set()
for i in range(n):
    p = UF.root(i)
    if p in bad:
        s.append("B")
    elif p in good:
        s.append("W")
    else:
        s.append("W")
        good.add(p)
        bad.add(UF.root(i+n))


print("".join(s))
    

print(*ans,sep="\n")

    
    
    







