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

for c, i in dd:
    # Check if both endpoints of some edge incident to i have been processed with constraints
    # We'll try to assign colors and weights based on the condition that D_i is the min distance to opposite color
    
    # First, check if there's an edge (i,j) where j is already assigned a color that conflicts
    # We'll use the union-find structure to manage equivalence classes of vertices that must have same color
    
    # For vertex i, we need to find the minimum D among neighbors that are forced to be same color
    # Actually, the condition implies: for any vertex i, D_i = min_{j: color(j) != color(i)} dist(i,j)
    # This means: for any neighbor j, if color(i) == color(j), then D_i <= weight(i,j) + D_j
    # and if color(i) != color(j), then D_i <= weight(i,j)
    
    # The key insight: Let's assume that the minimum distance to opposite color for vertex i is achieved via some edge (i,j)
    # Then D_i = weight(i,j) + D_j if color(i) == color(j), or D_i = weight(i,j) if color(i) != color(j)
    
    # We'll process vertices in increasing order of D_i
    # For vertex i with smallest D_i, it must be adjacent to some vertex of opposite color with D_j = D_i - weight(i,j)
    # Since D_i is minimal, likely D_i is achieved directly via an edge to opposite color, so weight = D_i
    
    # Strategy: 
    # 1. For each vertex i, find the minimum D among its neighbors: min_d = min(d[j] for j in g[i])
    # 2. If min_d > D_i, then impossible (because to reach opposite color, must go through some neighbor)
    # 3. Actually, more precisely: D_i must be <= min_{j neighbor} (weight(i,j) + D_j) if same color, or weight(i,j) if different
    #    But we can choose weights, so the constraint is: D_i <= min( min_{j} (weight(i,j)), min_{j} (weight(i,j) + D_j) )
    #    To satisfy exactly D_i, we need: D_i = min( min_{j: different color} weight(i,j), min_{j: same color} (weight(i,j) + D_j) )
    
    # Better approach from known solutions to this problem (ABC321 Ex):
    # - Sort vertices by D_i
    # - For each vertex i in increasing order of D_i:
    #   - Find a neighbor j with smallest D_j such that D_i >= D_j
    #   - If no such neighbor exists and D_i > 0, impossible
    #   - Set weight of edge (i,j) to D_i - D_j (if D_i > D_j) or D_i (if D_i == D_j and we need different color)
    #   - Union i and j in the same color group if D_i == D_j, or different if D_i > D_j
    
    # Actually, known solution approach:
    # - For each vertex i, find the minimum D among neighbors: min_d = min(d[j] for j in g[i])
    # - If min_d > D_i, impossible (since to reach opposite color, must go through some neighbor, so D_i <= min_d + weight, but weight >=1, so D_i <= min_d + something, but actually D_i must be <= min_d if there's an edge to opposite color)
    # - More accurately: D_i must be <= min_{j neighbor} (weight(i,j) + D_j) if same color, or weight(i,j) if different
    #   Since we can set weight(i,j) arbitrarily, the constraint is: D_i <= min( min_{j} (weight(i,j)), min_{j} (weight(i,j) + D_j) )
    #   To achieve exactly D_i, we need: D_i = min( min_{j: different color} weight(i,j), min_{j: same color} (weight(i,j) + D_j) )
    #   So for the j that achieves the minimum, if different color: weight = D_i, if same color: weight = D_i - D_j
    
    # Standard solution:
    # - Sort vertices by D_i
    # - For each vertex i in increasing order:
    #   - Find neighbor j with minimum D_j such that D_j <= D_i
    #   - If no such neighbor exists and D_i > 0, impossible
    #   - If D_i == D_j, then i and j must be same color (because if different, weight would be D_i, but then D_j should be <= weight = D_i, and if D_j = D_i, then j could reach opposite color in cost D_i, but i also needs cost D_i, so they could be same color)
    #   - If D_i > D_j, then i and j must be different color, and weight = D_i - D_j? No, weight = D_i - D_j would make dist(i,j) = D_i - D_j, but then j to opposite color is D_j, so i to opposite color via j is (D_i - D_j) + D_j = D_i, which works.
    #   - Actually, weight = D_i - D_j only if D_i > D_j and same color? Let's think:
    #       If i and j same color, then i must reach opposite color via j or beyond. The cost from i to opposite color is weight(i,j) + (cost from j to opposite color) = weight(i,j) + D_j. Set this equal to D_i => weight = D_i - D_j.
    #       If i and j different color, then cost from i to opposite color is just weight(i,j), so set weight = D_i.
    #
    # So algorithm:
    # - For each vertex i in increasing order of D_i:
    #   - Find neighbor j with minimum D_j
    #   - If D_j > D_i: impossible (because to reach opposite color, must go through some neighbor, and the cost would be at least D_j > D_i, contradiction)
    #   - If D_j == D_i: then i and j must be same color (because if different, weight = D_i, but then j has D_j = D_i, so j could reach opposite color in cost D_i, but if j is white and i is black, then j's opposite color is black, and cost to i is D_i, so D_j = D_i is okay. Wait, but then i's opposite color is white, and cost to j is D_i, so D_i = D_i, okay. So they could be different color too. But we need consistency.)
    #   - Actually, the known solution is:
    #       For each vertex i (in increasing order of D_i):
    #         - Find neighbor j with minimum D_j
    #         - If D_j > D_i: impossible
    #         - If D_j == D_i: union i and j in same color group
    #         - If D_j < D_i: union i with j's opposite color group (i.e., union i with j+n in union-find for 2n nodes)
    #         - Set weight of edge (i,j) to D_i - D_j (if D_i > D_j) or D_i (if D_i == D_j)
    #
    # But wait, in the sample: D = [3,4,3,5,7]
    # Vertices sorted by D: (3,0), (3,2), (4,1), (5,3), (7,4)
    # For vertex 0 (D=3): neighbors are 1,2. Min D_j = min(4,3)=3. So D_j==D_i, union 0 and 2 (same color).
    # For vertex 2 (D=3): neighbors include 0,1,3. Min D_j = min(3,4,5)=3. Union 2 and 0 (already same), and 2 and 1? But D_1=4>3, so min is 3 from vertex 0.
    # For vertex 1 (D=4): neighbors 0,2,3,4. Min D_j = min(3,3,5,7)=3. So D_j=3 < 4, so union 1 with 0+n=0+5=5 (which represents opposite of 0's group), and 1 with 2+n=7.
    # For vertex 3 (D=5): neighbors 2,4. Min D_j = min(3,7)=3. So union 3 with 2+n=7.
    # For vertex 4 (D=7): neighbors 3. Min D_j=5<7, so union 4 with 3+n=8.
    #
    # Then colors: 
    #   Group 0 (vertices 0,2) -> W
    #   Group 5 (opposite of 0) -> B
    #   Group 1 is unioned with 5 and 7, so same as 5 -> B? But sample output has vertex 1 as W.
    #
    # Let me check sample output: "BWW
                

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

    
    
    







