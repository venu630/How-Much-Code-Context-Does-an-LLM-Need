from collections import defaultdict
class UnionFind:
    def __init__(self, n):
        class KeyDict(dict):
            def __missing__(self,key):
                self[key] = key
                return key
        self.parent = KeyDict()
        self.rank = defaultdict(int)
        self.weight = defaultdict(int)

    def find(self, x):
        if self.parent[x] == x:
            return x
        else:
            y = self.find(self.parent[x])           
            self.weight[x] += self.weight[self.parent[x]]   
            self.parent[x] = y      
            return self.parent[x]

    def union(self, x, y):
        x = self.find(x)
        y = self.find(y)
        if self.rank[x] < self.rank[y]:
            self.parent[x] = y
        else:
            self.parent[y] = x
        
        if self.rank[x] == self.rank[y]:
            self.rank[x] += 1

    def weighted_union(self, x, y, w):
        px = self.find(x)
        py = self.find(y)
        if self.rank[px] < self.rank[py]:
            self.parent[px] = py
            self.weight[px] = - w - self.weight[x] + self.weight[y]
        else:
            self.parent[py] = px
            self.weight[py] =  w + self.weight[x] - self.weight[y]
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1
        return 0

    def judge(self, x, y):
        return self.find(x) == self.find(y)
n = int(input())
Ps = list(map(int, input().split()))
def hw(p):
    h = (p-1)//n
    w = (p-1)%n
    return h,w

def toP(h,w):
    return h * n + w + 1

fs = [[0]*n for i in range(n)]
for i in range(n):
    x = min(i,n-1-i)
    for j in range(n):
        y = min(j,n-1-j)
        fs[i][j] = min(x,y)

ans = 0
mvs = [(1,0),(-1,0),(0,1),(0,-1)]

uf = UnionFind(n**2)

dists = [0] * (n**2+1)
for i in range(1,n**2+1):
    h,w = hw(i)
    dists[i] = fs[h][w]
visited = [False] * (n**2+1)

for p in Ps:
    h,w = hw(p) 
    a = dists[p]
    for dh,dw in mvs:   
        [MASK]
    ans += a
print(ans)