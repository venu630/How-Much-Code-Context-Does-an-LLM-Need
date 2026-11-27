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

for di, i in dd:
    for j, eidx in g[i]:
        if UF.issame(i, j+n):
            # different color
            if d[i] + d[j] != ans[eidx] and ans[eidx] != INF:
                ng()
            ans[eidx] = d[i] + d[j]
        elif UF.issame(i, j):
            # same color
            diff = abs(d[i]-d[j])
            if diff == 0:
                diff = INF  # can't have weight 0, use large value but must not create shorter path
            if ans[eidx] == INF:
                ans[eidx] = diff if diff >= 1 else INF
        else:
            # decide: if d[i]+d[j] <= abs(d[i]-d[j]) ... cross color is better
            # merge as same color if |d[i]-d[j]| < d[i]+d[j], always true for positive d
            # so prefer same color unless forced
            diff = abs(d[i]-d[j])
            ans[eidx] = diff if diff >= 1 else d[i]+d[j]
            if diff >= 1:
                UF.merge(i, j)
                UF.merge(i+n, j+n)
            else:
                UF.merge(i, j+n)
                UF.merge(i+n, j)
                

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

    
    
    







