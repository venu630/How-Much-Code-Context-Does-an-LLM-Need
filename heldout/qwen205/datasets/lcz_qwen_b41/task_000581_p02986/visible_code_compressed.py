import sys
sys.setrecursionlimit(10**6)
input = sys.stdin.readline
 
INF = 10**6

# ... 





    def query(self, l, r):
        L = l + self.size; R = r + self.size
        s = (INF, INF)
        while L < R:
            if R & 1:
                R -= 1
                s = min(s, self.data[R-1])[:]
            if L & 1:
                s = min(s, self.data[L-1])[:]
                L += 1
            L >>= 1; R >>= 1
        return s


 
class LCA:

# ... 


    def get_lca(self, u, v):
        l, r = self.index[u], self.index[v]
        if l > r:
            l, r = r, l
        return self.rmq.query(l, r+1)[1]


    
    def euler_tour(self, prev, v, d, k, c, w):
        self.index[v] = k
        self.path[self.itr] = v
        self.depth[self.itr] = d
        self.color[self.itr] = c
        self.weight[self.itr] = w
        self.itr += 1
        k += 1
        [MASK]

        return k
        

n, q = [int(item) for item in input().split()] 
edge = [[] for _ in range(n)]
 

for _ in range(n-1):
    u, v, c, w = [int(item) for item in input().split()]
    u -= 1; v -= 1
    edge[u].append((v, c, w))
    edge[v].append((u, c, w))
 

lca = LCA(edge, 0)
memo = [dict() for _ in range(n)]
lca_memo = dict()
 

    # ... 

        colors[color] += 1
    c_depth[color] += w
    depth += w
 

    for key in memo[p].keys():
        if memo[p][key] != None:
            break

        memo[p][key] = (colors[key], c_depth[key])
    memo[p][0] = depth 
 

ans = []
for x, y, ca, u, v in query:
    # Calc basic distance

    val = memo[u][0] + memo[v][0] - memo[ca][0] * 2
    # Append color diff

    val += (memo[v][x][0] + memo[u][x][0] - memo[ca][x][0] * 2) * y 
    val -= (memo[v][x][1] + memo[u][x][1] - memo[ca][x][1] * 2)
    ans.append(val)
print("\n".join(map(str,ans)))