        """initialize the lazy segment tree with data"""
        
        
        
         
          
          
        
        for i in reversed(range(_size)):
            
         
        """push query on idx to its children"""
        
        
        
        
        
        """updates the node idx to know of all queries applied to it via its ancestors"""
        for i in reversed(range(1, idx.bit_length())):
            self._push()
        """make the changes to idx be known to its ancestors"""
        
        while idx:
            
                
            
            
        """lazily update [start, stop)"""
        
        
        [MASK]
        self._build(start_copy)
        self._build()
        """func of data[start, stop)"""
        
        
        self._update(start)
        self._update()
        
        while start < stop:
                
                
                
                
            
            
         
        
    
    
    
    
    for t, x in queries:
        assert 
        
            
            
            assert 
            
            assert 
            cols.update(c,,N)
            rows.update(0,removed,)
            
            
            assert 
            
            assert 
            rows.update(r,,N)
            cols.update(0,removed,)
     
    random.seed(0)
    for _ in range(100):
        print(_)
        
         
        for i in range(2, N):
            queries.append((1,i))
            queries.append((2,i))
        random.shuffle(queries)
        
        
        print(queries)
        solve(N,len(queries),queries)
N,Q= [int(x)for x in input().split()]
queries= [[int(x)for x in input().split()]for i in range(Q)]
print(solve(N, Q, queries))