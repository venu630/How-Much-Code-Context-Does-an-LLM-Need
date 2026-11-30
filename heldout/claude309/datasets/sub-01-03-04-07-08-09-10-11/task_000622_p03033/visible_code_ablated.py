sys.stdin.readline
        
         
                recursiveSearch(node.left)
            L.append((node.val,node.priority))
                recursiveSearch(node.right)
        recursiveSearch(self.node)
         
        
        
        
        
    
                 
            
            [MASK]
         
        
                 
             
             
                 
             
            
            
            
            
            
             
              
        
         
         
         
            
             
            
             
    
         
            
            
             
            
            
             
        
         
        
        
         
n,p=map(int,input().split())
e=[]
for _ in range(n):
    input()
    e.append((,1,x))
    e.append((,,x))
e.sort()
q = deque()
for _ in range(p):
    q.append(int(input()))
s=Treap()
for t,f,x in e:
    while t > q[0]:
        q.popleft()
            print(s[0])
            print(-1)
            sys.exit()
        s.add(x)
        s.remove(x)
while q:
    q.pop()
    print(-1)