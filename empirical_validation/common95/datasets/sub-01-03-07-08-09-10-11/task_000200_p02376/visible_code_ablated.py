readline=sys.stdin.readline
sys.setrecursionlimit(2000000)
alphabet="abcdefghijklmnopqrstuvwxyz"
numbers="0123456789"
mod=int(10**9+7)
inf=int(10**19)
        
        
        
        
            
        
        if(x!=self.P[x]):
            
         
         
        if self.rank[x]<self.rank[y]:
            
        elif self.rank[y]<self.rank[x]:
            
        else:
            
            
        self.link(self.find(x),self.find(y))
        
        for a in range(self.n):
            S.add(self.find(a))
         
    if b:print("yes")
    else:print("no")
    if b:print("Yes")
    else:print("No")
    if b:print("YES")
    else:print("NO")
    
    while now<a:
        
     
    
    for a in range(size):
        if (num>>(size-a-1))&1==1:
            
        else:
            
     
    
    for a in range(2,len(A)):
        
        if(mod_>0):
     
    if(n-r<0): 
     
    
    
    
    
    
    
    if(num>=(1<<size)): 
    else: 
    if n==0: 
    
    
    
    for a in range(2,n+1):
        if A[a]:
            for b in range(a*2,n+1,a):
                
    
    for a in range(n+1):
        if(A[a]):ret.append(a)
     
    if(num<=1): 
    
    while i*i<=num:
       if(num%i==0): 
       
     
    if bbool: 
    else: 
    
    
    
    for a in range(n):
        
        if(a<n-1):
     
    
    
    while b * b <= n:
        while n % b == 0:
            
            
        
    if n > 1:
     
     
     input()
    
    
    for a in A:
        if prev>=a:
            
        
     
    
    
    for a in A:
        if prev>a:
            
        
     
    
    
    
    for a in range(0,len(A)):
        for b in range(s,-1,-1):
            if b-A[a]>=0:
                
     
    
    for edge in edges:
        if not edge.x==edge.y:
            ret.append(Edge(edge.y,edge.x,edge.val))
     
    
       
    for edge in edges:
        G[edge.x].append([edge.val,edge.y])
    
    Q.put([0,start])
    while not Q.empty():
        
        if mincost[nowx]==inf:
            
            for cost,y in G[nowx]:
                
                Q.put([newcost,y])
     
           
    for a in range(V):
    for edge in edges:
        
    for k in range(V):
        for s in range(V):
            for t in range(V):
                if mincost[s][k]==inf or mincost[k][t]==inf:
                
     
    
    
    for _ in range(V):
        for edge in edges:
            if mincost[edge.x]==inf:
            
     
    
    for a in range(len(A)):
        
     
     
        
        
           
        
        
        for edge in edges:
            self.G[edge.x].append({"x":edge.x,"y":edge.y,"cap":edge.val,"rev":len(self.G[edge.y])})
            self.G[edge.y].append({"x":edge.y,"y":edge.x,"cap":0,"rev":})
        if v==t: 
        
        [MASK]
         
        
        while True:
            
            
            if zouka==0:
            
         
V,E=inputintlist()
edges=[]
for e in range(E):
    edges.append(Edge(*inputintlist()))
ff=fordfulkerson(edges,V,0,V-1)
print(ff.maxflow())