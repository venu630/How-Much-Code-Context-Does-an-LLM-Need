         
         
         
         
         
        
        
        [MASK]
        self.data.append(None)
        self.p.append(random())
        self.left.append(None)
        self.right.append(None)
        self.parent.append(None)
         
             
             
             
             
             
            
            
                
                
                
                    
                    
            while self.parent[i] != None and self.p[i] < self.p[self.parent[i]]:
                    self.rotateRight(self.parent[i])
                    self.rotateLeft(self.parent[i])
             
        
            while self.left[i] != None and self.right[i] != None:
                    self.rotateLeft(i)
                    self.rotateRight(i)
                
                
                
                
                
                
                
                
        
            
            
            
        
        
            
        
        
        
            
            
            
        
        
            
        
        
        
        while i != None:
                 
                
                
         
     sys.stdin.readline()
     
n=int(input())
s=list(input())
q=int(input())
alp = [Treap() for _ in range(26)]
l = [i for i in range(n)]
shuffle(l)
for i in l:
    alp[order(s[i])].add(i)
ans = []
for _ in range(q):
    input()
    
        alp[order(s[b])].remove(b)
        alp[order(c)].add(b)
        
        
        
        for i in alp:
                
        ans.append(num)
for i in ans:
    print(i)