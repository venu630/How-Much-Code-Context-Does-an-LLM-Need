input()
input()
input()
    input()
     
    if k == 0 or k == n:
         
     
     
     
     
    
    
    
    for i in range(2, SIZE):
         
        
        
     
    
    
     
    
     
        
        
          
        
        self.get_grid()
        self.init_cost()
          
        for i in range(self.h):
            grid.append()
        grid.append( )
        
         
          
         
         
        
        
        for i in range(self.h+2):
            print(self.cost[(self.w + 2) * i:(self.w + 2) * (i+1)])
        for t in tgt:
            print(t)
        
        for t in tgt:
            print("".join(t))
        
        
        
            
         
        for i in range(-2, 3):
            for j in range(-2, 3):
                if (i, j) not in move and (i != 0 or j != 0):
                    warp.append((i,j))
        
        
        self.set(start[1],start[0],0)
        d.append((0,cx,cy))
        while (d or wd):
            if d:
                
            else:
                
            if self.get(cx, cy) < cc:
                
            for dx, dy in move:
                
                if self.getgrid(nx, ny) == "#":
                    
                if self.get(nx, ny) > cc:
                    self.set(nx,ny,cc)
                    d.append((cc,nx,ny))
            for dx, dy in warp:
                
                if nx < 0 or nx > self.w + 1 or ny < 0 or ny > self.h + 1:
                    
                if self.getgrid(nx, ny) == "#":
                    
                if self.get(nx, ny) > cc + 1:
                    self.set(nx,ny,)
                    wd.append((,nx,ny))
        
        if ans == INF:
            print(-1)
            
        else:
            print(ans)
            
    
    
    
        
         
    
    
    
    
    [MASK]
    for i in range(n-1):
        if bnums[i] != bnums[i+1]:
            if fixed[i] and ans[i] != bnums[i]:
                print(0)
                
            if ans[i] < bnums[i]:
                print(0)
                
            
        
    
    for i in range(n):
        if not fixed[i]:
            
            
    print(a)
    
    for _ in range(n):
        solve()
    
if __name__ == "__main__":
    solve()