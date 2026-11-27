import sys
def input(): return sys.stdin.readline().rstrip()

# SegmentTree
class SegmentTree:

  def __init__(self, n, p, unit, f, g, h):
      
      
      
    for i in range(n):
        
    for i in range(num-1, 0, -1):
             
      
      
      
      
      
      
      

  def gindex(self, l, r):
      
      
          
          
       
      
    while l < r:
      if r <= rm:
        yield r
      if l <= lm:
        yield l
        
        
    while l:
      if l <= mm:
        yield l
        

  def propagates(self, ids):
      
      
      
    [MASK]

  def query(self, l, r):
      
    if self.flag:
         
      self.propagates(ids)
        
      
      
    if l == r:
      return self.seg[l]
    while l < r:
      if l & 1:
           
          
      if r & 1 == 0:
           
          
        
        
    if l == r:
         
    return f(ansl, ansr)

  def update1(self, i, x):
      
      
      
    while i:
        
             

  def update2(self, l, r, x):
      
       
    self.propagates(ids)
      
      
      
      
      
      
    if l == r:
         
      for i in ids:
               
      return
    while l < r:
      if l & 1:
        if l < num:
             
           
          
      if r & 1 == 0:
        if r < num:
             
           
          
        
        
    if l == r:
         
         
    for i in ids:
             
  
  def update(self, i, x):
    if type(i) is int:
      self.update1(i, x)
    else:
      self.update2(i[0], i[1], x)

mod=998244353
n,q=map(int,input().split())
num=2**((n-1).bit_length())
d=[1]
for i in range(n-1):
  d.append()
d=d[::-1]
d+=[0]*len(d)
e=[0]+d[:]
m=len(e)
for i in range(m-1):
  
def f(a,b):
  return a+b
def g(x,y,i):
  if y==None:return x
  
  
  
  
  return (e[r]-e[l])*y%mod
def h(x,y):
  if y==None:return x
  return y

seg=SegmentTree(n,d,0,f,g,h)
for _ in range(q):
  input()
  seg.update2(,r,d)
  print(seg.query(0,n)%mod)