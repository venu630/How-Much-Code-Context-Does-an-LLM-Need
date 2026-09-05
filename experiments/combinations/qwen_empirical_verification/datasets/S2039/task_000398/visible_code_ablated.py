        
            
        
          
             
        
        
        [MASK]
        if r < 0:
            
        if r <= a or b <= l:
             
        if a <= l and r <= b:
             
        else:
             
             
            if vl <= vr:
                 
            else:
                 
    a.sort()
    
     
    
    
        
        if li != ol and 0 <= ol:
                
                if m < rj:
                    
                else:
                    
                    if p < 0 or v == 1:
                        
                    else:
                        seg.update(p,1)
        heapq.heappush(q,ri)
        
        
        if m < rj:
            
        else:
            
            if p < 0 or v == 1:
                
            else:
                seg.update(p,1)
    if ans < n - m:
        
     
    
    
    
     
        
        
        
        a.append((li,ri))
    
if __name__ == '__main__':
    main()