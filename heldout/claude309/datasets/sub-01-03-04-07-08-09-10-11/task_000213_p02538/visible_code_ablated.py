 sys.stdin.readline()
    
     
     
    for i in range(n):
      
    for i in range(num-1, 0, -1):
      
    
    
    
    
    
    
    
    
    
     
     
    
    
    while l < r:
        yield r
        yield l
      
      
    while l:
        yield l
      
    
    
    
    [MASK]
    
      
      self.propagates(ids)
    
    
    
       
    while l < r:
        
        
        
        
      
      
      
     
    
    
    
    while i:
      
      
    
    
    self.propagates(ids)
    
    
    
    
    
    
      
      for i in ids:
        
      
    while l < r:
          
        
        
          
        
        
      
      
      
      
    for i in ids:
      
      self.update1(i,x)
      self.update2(i[0],i[1],x)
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
  
   
   
  
  
  
  
   
   
   
seg=SegmentTree(n,d,0,f,g,h)
for _ in range(q):
  input()
  seg.update2(,r,d)
  print(seg.query(0,n)%mod)