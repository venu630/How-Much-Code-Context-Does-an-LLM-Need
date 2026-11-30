# ... 







 
class LCA:

# ... 



    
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
 

    # ... 

lca = LCA(edge, 0)
memo = [dict() for _ in range(n)]
lca_memo = dict()
 

    # ... 

    for key in memo[p].keys():
        if memo[p][key] != None:
            break

        memo[p][key] = (colors[key], c_depth[key])
    memo[p][0] = depth 
 

ans = []
for x, y, ca, u, v in query:
    # Calc basic distance

    # ... 