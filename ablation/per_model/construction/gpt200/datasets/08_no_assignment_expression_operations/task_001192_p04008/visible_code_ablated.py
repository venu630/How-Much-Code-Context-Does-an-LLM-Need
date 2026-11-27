import sys
from collections import defaultdict as dd
from collections import deque as dq
input = sys.stdin.readline
N, K = map(int, input().split())
a = list(map(int, input().split()))
if K >= N - 1:
  print(int(a[0] != 1))
  exit(0)
res = 0
if a[0] != 1:
    
    
e = dd(set)
for i in range(N):
  e[a[i]].add(  )
#print(e)
Q = dq([1])
d = [float("inf")] * (N + 1)
d[1] = 0
while len(Q):
    
  for q in e[p]:
    if d[q] > d[p] + 1:
          
      Q.append(q)
#print(d)

eulbase = pow(10, 6)
euler = []
depth = [0] * (N + 1)
table = [0] * (N + 1)
def eulerdfs(x, d):
  global euler
  global depth
  global table
    
    
  euler.append(    )
  for y in e[x]:
    if x == y: continue
    eulerdfs(y,   )
    euler.append(    )

for i in range(len(euler) - 1, -1, -1):     
eulerdfs(1, 0)
#print(euler)
#print(table)
class minSegTree:
  def segfunc(self, x, y):
    return min(x, y)
  def __init__(self, n, ide_ele, init_val):
    #####単位元######
      
    #num:n以上の最小の2のべき乗
          
          
    #set_val
    for i in range(n):
                
    #built
    for i in range(self.num - 2, -1, -1) :
                  
  def update(self, k, x):
        
      
    while k + 1:
            
                  
  def query(self, p, q):
    if q <= p:
      return self.ide_ele
        
        
      
    while q - p > 1:
      if p & 1 == 0:
           
      if q & 1 == 1:
           
          
          
            
    if p == q:
         
    else:
          
    return res

class maxSegTree:
  def segfunc(self, x, y):
    return max(x, y)
  def __init__(self, n, ide_ele, init_val):
    #####単位元######
      
    #num:n以上の最小の2のべき乗
          
          
    #set_val
    for i in range(n):
                
    #built
    for i in range(self.num - 2, -1, -1) :
                  
  def update(self, k, x):
        
      
    while k + 1:
            
                  
  def query(self, p, q):
    if q <= p:
      return self.ide_ele
        
        
      
    while q - p > 1:
      if p & 1 == 0:
           
      if q & 1 == 1:
           
          
          
            
    if p == q:
         
    else:
          
    return res
euler.pop()
minseg = minSegTree(len(euler), N * eulbase, euler)
maxseg = maxSegTree(len(euler), 0, euler)
#print(euler)
ex = dd(list)
for i in range(len(euler)):
      
      
  while ng - ok > 1:
          
    if (maxseg.query(i, m) // eulbase) - (minseg.query(i, m) // eulbase) <= K:   
    else:   
  ex[i].append((ok, 1))
for i in range(len(euler), 0, -1):
  ex[i].append((  , 0))
#print(ex)

import heapq
class dijkstra:
  def __init__(self, n, e):
      
      
  def path(self, s, t):
          
      
      
      
    [MASK]
    return d[t]

dij = dijkstra(len(euler), ex)
print(dij.path(0, len(euler)) - 1 + res)