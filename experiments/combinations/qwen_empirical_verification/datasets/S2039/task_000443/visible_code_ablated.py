


    
     
    if k == 0 or k == n:
         
     
     
     
     
    
    
    
         
        
        
     
    
    
     
    
     
        
        
          
        
        self.get_grid()
        self.init_cost()
          
            grid.append()
        grid.append( )
        
         
          
         
         
        
        
            
            
        
            
        
        
        
            
         
                if (i, j) not in move and (i != 0 or j != 0):
                    warp.append((i,j))
        
        
        self.set(start[1],start[0],0)
        d.append((0,cx,cy))
            if d:
                
            else:
                
            if self.get(cx, cy) < cc:
                
                
                if self.getgrid(nx, ny) == "#":
                    
                if self.get(nx, ny) > cc:
                    self.set(nx,ny,cc)
                    d.append((cc,nx,ny))
                
                if nx < 0 or nx > self.w + 1 or ny < 0 or ny > self.h + 1:
                    
                if self.getgrid(nx, ny) == "#":
                    
                if self.get(nx, ny) > cc + 1:
                    self.set(nx,ny,)
                    wd.append((,nx,ny))
        
        if ans == INF:
            
            
        else:
            
            
    
    
    
        
         
    
    
    
    
    [MASK]
        if bnums[i] != bnums[i+1]:
            if fixed[i] and ans[i] != bnums[i]:
                
                
            if ans[i] < bnums[i]:
                
                
            
        
    
        if not fixed[i]:
            
            
    
    
        solve()
    
if __name__ == "__main__":
    solve()