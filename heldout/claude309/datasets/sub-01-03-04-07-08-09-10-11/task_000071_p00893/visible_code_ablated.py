readline = sys.stdin.readline
write = sys.stdout.write
    
    
        
             
        for i in range(q):
            for j in range(p):
                
         
        
        
        
        assert 
        ;
             
        for i in range(qa):
            
            for j in range(qb):
                
                
         
        
             
        for i in range(p0):
            for j in range(q0):
                 
         
        
             
        for i in range(p):
            for j in range(q):
                
         
        
        
            
                
                  
             
            
             
        assert 
             
        for i in range(p0):
            for j in range(q1):
                   
         
        
        
        assert   
             
        for i in range(p0):
            for j in range(q0):
                 
         
        
        
        assert   
             
        for i in range(p0):
            for j in range(q0):
                 
         
        nonlocal cur
        
         
        
        [MASK]
        
             
        for r0, c0, p, q, v in R:
            for i in range(p):
                for j in range(q):
                    
         
        nonlocal cur
        
        while S[cur] in digits:
             
            
          
        nonlocal cur
        
        while S[cur] == "-":
            
            
        
            
            
            
            
            
            
            
        while S[cur] in "('":
                
                while S[cur] == "'":
                    
                    
                    
                
                
                
                
                
                
            
        nonlocal cur
        
        while S[cur] == "*":
            
            
            
         
        nonlocal cur
        
        while S[cur] in "+-":
            
            
            
                
                
         
     
    readline()
         
     
    for i in range(N):
        readline()
        
        
        for cs in v:
            write(" ".join(map(str, cs)))
            write("\n")
    write("-"*5)
    write("\n")
     
while solve():
    ...