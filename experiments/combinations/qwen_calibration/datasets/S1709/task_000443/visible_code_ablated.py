# sys.setrecursionlimit(1000000)
# input aliases
input = sys.stdin.readline
getS=lambda:.strip()
getN=lambda:int()
getList=lambda:list(map(int,.split()))
getZList=lambda: [int(x)-1for x in .split()]
INF = float("inf")
MOD = 10**9 + 7
divide = lambda x: pow(x, MOD-2, MOD)
    return (npk(n,k,kaijyo)*divide(kaijyo[k]))%MOD
        return n%MOD
    return (kaijyo[n]*divide(kaijyo[n-k]))%MOD
     # inv[j] = j^{-1} mod MOD
     # fac[j] = j! mod MOD
     # finv[j] = (j!)^{-1} mod MOD
    
    
    
    for i in range(2, SIZE):
         
        
        
    return fac,finv
    # example 2x + y = 3, x + 3y = 4
    # A = [[2,1], [1,3]])
    # Y = [[3],[4]] または [3,4]
    
    
     
    
    # [1.0, 1.0]
    return X.flatten().tolist()[0]
    # 2次元座標 -> 1次元
        
        
          
        
        self.get_grid()
        self.init_cost()
          
        for i in range(self.h):
            grid.append()
        grid.append( )
        
         
        # 壁も含めて0-indexed 元々の座標だけ考えると1-indexed
        return y* (self.w+2)+x
        return self.grid[y][x]
        return self.cost[self.pos(x,y)]
        
        return
        for i in range(self.h+2):
            
        for t in tgt:
            
        return
        for t in tgt:
            
        return
        
        
            
         
        for i in range(-2, 3):
            for j in range(-2, 3):
                    warp.append((i,j))
        # print(warp)
        
        
        self.set(start[1],start[0],0)
        d.append((0,cx,cy))
        while (d or wd):
            # print(len(d), len(wd))
                
                
            # print(cc, cx, cy)
                continue
            for dx, dy in move:
                
                    continue
                    self.set(nx,ny,cc)
                    d.append((cc,nx,ny))
            for dx, dy in warp:
                
                    continue
                    continue
                    self.set(nx,ny,)
                    wd.append((,nx,ny))
        # print(warp)
        # self.show()
        # self.showsomejoin(self.grid)
        
            
            return
            
            return
    
    
    
        
         
    
    
    
    
    [MASK]
    for i in range(n-1):
                
                return
                
                return
            
        
    
    for i in range(n):
            
            
    
    
    for _ in range(n):
        solve()
    return
    # main()
    solve()