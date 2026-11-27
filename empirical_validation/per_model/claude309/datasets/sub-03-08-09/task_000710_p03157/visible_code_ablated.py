import sys,collections as cl,bisect as bs
sys.setrecursionlimit(100000)
mod = 10**9+7
Max = sys.maxsize

    return list(map(int,input().split()))

    return map(int,input().split())

    return int(input())

      
      
      
    for i in range(len(x)-1):
        if aa != x[i+1]:
            a.append([aa,su])
              
              
        else:
              
    a.append([aa,su])
    return a

    return " ".join(map(str,x))

    return max(map(max,x))

      
    if k != len(a) and a[k] ==  x:
        return True
    else:
        return False
import collections
import itertools
import operator


                  
                return key

          
          
           
        if x is not None:
            for elem in range(x+1):
                     

        if self.parent[x] == x:
            return x
        else:
              
            return self.parent[x]

          
          
        if not self.are_same(x,y):
              
              
            if self.rank[x] < self.rank[y]:
                  
                  
            else:
                  
                  
        if self.rank[x] == self.rank[y]:
              

        return self.size[self.find(x)]

        '''print(x,y,self.find(x),self.find(y),self.find(x) == self.find(y))'''
        return self.find(x) == self.find(y)

                
          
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