    
 
    
 
        
        
        
        
sys.setrecursionlimit(1000000)
    
    
    
                            
    
    
            
         
         
         
             
            
                su.append((x,y))
                sd.append((x,y))
         
            
            
                
                    
                    
            
            k.append((tuple(p),i))
             
             
             
             
                 
                 
                
                
                    
                        s1.append((x,y))
                        s2.append((x,y))
            quickhull(l,p,s1,k,il,i)
            quickhull(r,p,s2,k,ir,i)
            
            
                
                    
                    
            
            k.append((tuple(p),i))
             
             
             
             
                 
                 
                
                
                    
                        s1.append((x,y))
                        s2.append((x,y))
            quickhull(l,p,s1,k,il,i)
            quickhull(p,r,s2,k,i,ir)
        k.sort(key=lambda x:x[1])
         
    
         
    
        
        
         
         
    
    
     
                s.append([x,y])
    
    [MASK]
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    B()