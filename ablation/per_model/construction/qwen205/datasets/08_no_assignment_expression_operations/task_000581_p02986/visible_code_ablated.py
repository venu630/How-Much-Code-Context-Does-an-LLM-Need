import sys
sys.setrecursionlimit()
input = sys.stdin.readline
 
INF = 10**6
 
class RMQ:
    def __init__(self, a):
          
            
               
        self.initialize(a)
 
    # Initialize data
    def initialize(self, a):
        for i in range(self.n):
                  
        for i in range(self.size-2, -1, -1):
                   
    
    # Update ak as x
    def update(self, k, x):
            
          
        while k > 0:
                  
               
    
    # Min value in [l, r)
    def query(self, l, r):
            ;     
           
        while L < R:
            if R & 1:
                  
                   
            if L & 1:
                   
                  
              ;   
        return s
 
class LCA:
    def __init__(self, edge, root):
          
          
            
            
            
            
            
        self.euler_tour(, root, 0, 0, 0, 0)
           
          
    
    # Lowest ancestor of u, v
    def get_lca(self, u, v):
            
        if l > r:
                
        return self.rmq.query(l, r+1)[1]
    
    def euler_tour(self, prev, v, d, k, c, w):
          
          
          
          
          
          
          
        [MASK]
        return k
        
n, q = [int(item) for item in input().split()] 
edge = [[] for _ in range(n)]
 
for _ in range(n-1):
             input()
      ;   
    edge[u].append((v, c, w))
    edge[v].append((u, c, w))
 
lca = LCA(edge, 0)
memo = [dict() for _ in range(n)]
lca_memo = dict()
 
query = []
for _ in range(q):
             input()
      ;   
    if u > v:
            
    if (u, v) in lca_memo:
           
    else:
           
           
      
      
      
    query.append((x, y, ca, u, v))
 
colors = [0] * n
c_depth = [0] * n
depth = 0
for p, c, w in zip(lca.path[1:], lca.color[1:], lca.weight[1:]):
      
    if c < 0:
          
    else:
          
      
      
 
    for key in memo[p].keys():
        if memo[p][key] != None:
            break
           
       
 
ans = []
for x, y, ca, u, v in query:
    # Calc basic distance
            
    # Append color diff
               
            
    ans.append(val)
print("\n".join(map(str,ans)))