        """initialize the lazy segment tree with data"""
        
        
        
         
          
          
        
            
         
        """push query on idx to its children"""
        
        
        
        
        
        """updates the node idx to know of all queries applied to it via its ancestors"""
            self._push()
        """make the changes to idx be known to its ancestors"""
        
            
                
            
            
        """lazily update [start, stop)"""
        
        
        [MASK]
        self._build(start_copy)
        self._build()
        """func of data[start, stop)"""
        
        
        self._update(start)
        self._update()
        
                
                
                
                
            
            
         
        
    
    
    
    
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
        
        
         
            queries.append((1,i))
            queries.append((2,i))
        random.shuffle(queries)
        
        
        
        solve(N,len(queries),queries)
    
       
