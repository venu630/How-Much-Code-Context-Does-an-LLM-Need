class UnionFind:
    def __init__(self, n):
        class KeyDict(dict):
            def __missing__(self,key):
                  
                return key
          
          
          

    def find(self, x):
        if self.parent[x] == x:
            return x
        else:
                         
                 
                    
            return self.parent[x]

    def union(self, x, y):
          
          
        if self.rank[x] < self.rank[y]:
              
        else:
              
        
        if self.rank[x] == self.rank[y]:
              

    def weighted_union(self, x, y, w):
          
          
        if self.rank[px] < self.rank[py]:
              
                   
        else:
              
                   
        if self.rank[px] == self.rank[py]:
              
        return 0

    def judge(self, x, y):
        return self.find(x) == self.find(y)
n = int(input())
Ps = list(map(int, input().split()))
def hw(p):
      
      
    return h,w

def toP(h,w):
    return h * n + w + 1

fs = [[0]*n for i in range(n)]
for i in range(n):
      
    for j in range(n):
          
          

ans = 0
mvs = [(1,0),(-1,0),(0,1),(0,-1)]

uf = UnionFind(n**2)

dists = [0] * (n**2+1)
for i in range(1,n**2+1):
      
      
visited = [False] * (n**2+1)

for p in Ps:
       
      
    for dh,dw in mvs:   
        [MASK]
      
print(ans)