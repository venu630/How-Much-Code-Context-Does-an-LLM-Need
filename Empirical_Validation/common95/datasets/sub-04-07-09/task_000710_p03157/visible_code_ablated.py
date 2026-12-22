import sys,collections as cl,bisect as bs
sys.setrecursionlimit(100000)
mod = 10**9+7
Max = sys.maxsize
def l(): 
     input()
def m(): 
     input()
def onem(): 
     input()
def s(x): 
    a = []
    aa = x[0]
    su = 1
    for i in range(len(x)-1):
            a.append([aa,su])
            aa = x[i+1]
            su = 1
            su += 1
    a.append([aa,su])
     
def jo(x): 
      
def max2(x): 
     
def In(x,a): 
    k = bs.bisect_left(a,x)
         
         
import collections
import itertools
import operator


class UnionFind:
    def __init__(self, x):
        class KeyDict(dict):
            def __missing__(self, key):
                self[key] = key
                 

        self.parent = KeyDict()
        self.rank = collections.defaultdict(int)
        self.size = collections.defaultdict(lambda: 1)
            for elem in range(x+1):
                _, _, _ = self.parent[elem], self.rank[elem],self.size[elem]

    def find(self, x):
             
            self.parent[x] = self.find(self.parent[x])
             

    def unite(self, x, y):
        x = self.find(x)
        y = self.find(y)
            xx = self.size[x]
            yy = self.size[y]
                self.parent[x] = y
                self.size[y] += xx
                self.parent[y] = x
                self.size[x] += yy
            self.rank[x] += 1

    def Size(self,x):
         

    def are_same(self, x, y):
        '''print(x,y,self.find(x),self.find(y),self.find(x) == self.find(y))'''
           

    def grouper(self):
        roots = [(x, self.find(x_par)) for x, x_par in self.parent.items()]
        root = operator.itemgetter(1)
        for _, group in itertools.groupby(sorted(roots, key=root), root):
            yield [x for x, _ in group]


h,w = m()
uf = UnionFind(h*w-1)
s = [list(input()) for i in range(h)]


[MASK]
kkk = list(uf.grouper())
ans = 0

for i in range(len(kkk)):
    black = 0
    white = 0
    for j in kkk[i]:
            white += 1
            black += 1
    ans += black*white
print(ans)