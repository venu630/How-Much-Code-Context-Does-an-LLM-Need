readline=sys.stdin.readline
sys.setrecursionlimit(2000000)
alphabet="abcdefghijklmnopqrstuvwxyz"
numbers="0123456789"
mod=int(10**9+7)
inf=int(10**19)
        
        
        
        
            
        
            
         
         
            
            
            
            
        self.link(self.find(x),self.find(y))
        
        for a in range(self.n):
            S.add(self.find(a))
         
    print("yes")
    print("no")
    print("Yes")
    print("No")
    print("YES")
    print("NO")
    
    while now<a:
        
     
    
    for a in range(size):
            
            
     
    
    for a in range(2,len(A)):
        
        
     
     
     
    
    
    
    
    
    
     
     
     
    
    
    
    for a in range(2,n+1):
            for b in range(a*2,n+1,a):
                
    
    for a in range(n+1):
        ret.append(a)
     
     
    
    while i*i<=num:
        
       
     
     
     
    
    
    
    for a in range(n):
        
        
     
    
    
    while b * b <= n:
        while n % b == 0:
            
            
        
    
     
     
     input()
    
    
    for a in A:
            
        
     
    
    
    for a in A:
            
        
     
    
    
    
    for a in range(0,len(A)):
        for b in range(s,-1,-1):
                
     
    
    for edge in edges:
            ret.append(Edge(edge.y,edge.x,edge.val))
     
    
       
    for edge in edges:
        G[edge.x].append([edge.val,edge.y])
    
    Q.put([0,start])
    while not Q.empty():
        
            
            for cost,y in G[nowx]:
                
                Q.put([newcost,y])
     
           
    for a in range(V):
    for edge in edges:
        
    for k in range(V):
        for s in range(V):
            for t in range(V):
                
                
     
    
    
    for _ in range(V):
        for edge in edges:
            
            
     
    
    for a in range(len(A)):
        
     
     
        
        
           
        
        
        for edge in edges:
            self.G[edge.x].append({"x":edge.x,"y":edge.y,"cap":edge.val,"rev":len(self.G[edge.y])})
            self.G[edge.y].append({"x":edge.y,"y":edge.x,"cap":0,"rev":})
         
        
        [MASK]
         
        
        while True:
            
            
            
            
         
V,E=inputintlist()
edges=[]
for e in range(E):
    edges.append(Edge(*inputintlist()))
ff=fordfulkerson(edges,V,0,V-1)
print(ff.maxflow())