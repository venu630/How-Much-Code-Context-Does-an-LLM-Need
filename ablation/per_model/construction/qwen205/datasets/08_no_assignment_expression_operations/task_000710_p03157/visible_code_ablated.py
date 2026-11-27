import sys,collections as cl,bisect as bs
sys.setrecursionlimit(100000)
mod = 10**9+7
Max = sys.maxsize
def l(): #intのlist
    return list(map(int,input().split()))
def m(): #複数文字
    return map(int,input().split())
def onem(): #Nとかの取得
    return int(input())
def s(x): #圧縮
      
      
      
    for i in range(len(x)-1):
        if aa != x[i+1]:
            a.append([aa,su])
              
              
        else:
              
    a.append([aa,su])
    return a
def jo(x): #listをスペースごとに分ける
    return " ".join(map(str,x))
def max2(x): #他のときもどうように作成可能
    return max(map(max,x))
def In(x,a): #aがリスト(sorted)
      
    if k != len(a) and a[k] ==  x:
        return True
    else:
        return False
import collections
import itertools
import operator


class UnionFind:
    def __init__(self, x):
        class KeyDict(dict):
            def __missing__(self, key):
                  
                return key

          
          
           
        if x is not None:
            for elem in range(x+1):
                     

    def find(self, x):
        if self.parent[x] == x:
            return x
        else:
              
            return self.parent[x]

    def unite(self, x, y):
          
          
        if not self.are_same(x,y):
              
              
            if self.rank[x] < self.rank[y]:
                  
                  
            else:
                  
                  
        if self.rank[x] == self.rank[y]:
              

    def Size(self,x):
        return self.size[self.find(x)]

    def are_same(self, x, y):
        '''print(x,y,self.find(x),self.find(y),self.find(x) == self.find(y))'''
        return self.find(x) == self.find(y)

    def grouper(self):
                
          
        for _, group in itertools.groupby(sorted(roots, key=root), root):
            yield [x for x, _ in group]


h,w = m()
uf = UnionFind(h*w-1)
s = [list(input()) for i in range(h)]


[MASK]
kkk = list(uf.grouper())
ans = 0

for i in range(len(kkk)):
      
      
    for j in kkk[i]:
        if s[j//w][j%w] == ".":
              
        else:
              
      
print(ans)