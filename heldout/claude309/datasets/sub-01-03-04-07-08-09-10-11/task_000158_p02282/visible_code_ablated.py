    
    
    
           
           
          
           
           
         
        
        
        
        
        
        
        
           
           
           
           
        
         
        
        
                         
    """?????????????????±???????¨??????????"""
        
        calc_cld_depth(nd.left)
        
        calc_cld_depth(nd.right)
    
    
    for p in preo:
            
            
            
    else:
        
    
    
    
    
        
        
        
        
        
        
        for r in pright:
            
            
        
        
        for l in pleft:
            
            
        
        
    
    
     
n=int(input())
nds = [Node(i+1) for i in range(n)] 
preo= [nds[int(i)-1]for i in input().split()]
ino= [nds[int(i)-1]for i in input().split()]
root = rec(preo, ino)
dq = deque()
visited = [None]*n
cnt = 0
dq.append(root)
[MASK]
ss = ''
for v in visited:  
print(ss[1:])