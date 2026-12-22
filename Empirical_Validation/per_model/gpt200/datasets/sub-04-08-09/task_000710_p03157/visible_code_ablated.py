import sys,collections as cl,bisect as bs
sys.setrecursionlimit(100000)
mod = 10**9+7
Max = sys.maxsize
def l(): 
    return list(map(int,input().split()))
def m(): 
    return map(int,input().split())
def onem(): 
    return int(input())
def s(x): 
      
      
      
    for i in range(len(x)-1):
            a.append([aa,su])
              
              
              
    a.append([aa,su])
    return a
def jo(x): 
    return " ".join(map(str,x))
def max2(x): 
    return max(map(max,x))
def In(x,a): 
      
        return True
        return False
import collections
import itertools
import operator


class UnionFind:
    def __init__(self, x):
        class KeyDict(dict):
            def __missing__(self, key):
                  
                return key

          
          
           
            for elem in range(x+1):
                     

    def find(self, x):
            return x
              
            return self.parent[x]

    def unite(self, x, y):
          
          
              
              
                  
                  
                  
                  
              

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
              
              
      
print(ans)