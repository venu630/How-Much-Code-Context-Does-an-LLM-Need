
input = sys.stdin.readline
getS=lambda:.strip()
getN=lambda:int()
getList=lambda:list(map(int,.split()))
getZList=lambda: [int(x)-1for x in .split()]

INF = float("inf")
MOD = 10**9 + 7
divide = lambda x: pow(x, MOD-2, MOD)

def nck(n, k, kaijyo):
    return (npk(n,k,kaijyo)*divide(kaijyo[k]))%MOD

def npk(n, k, kaijyo):
    if k == 0 or k == n:
        return n%MOD
    return (kaijyo[n]*divide(kaijyo[n-k]))%MOD

def fact_and_inv(SIZE):
     
     
     
    
    
    
         
        
        

    return fac,finv

def renritsu(A, Y):
    
    
     
    

    return X.flatten().tolist()[0]

class TwoDimGrid:
    def __init__(self, h, w, wall="#"):
        
        
          
        
        self.get_grid()
        self.init_cost()

    def get_grid(self):
          
            grid.append()

        grid.append( )
        
    def init_cost(self):
         

    def pos(self, x, y):
        return y* (self.w+2)+x
    def getgrid(self, x, y):
        return self.grid[y][x]
    def get(self, x, y):
        return self.cost[self.pos(x,y)]
    def set(self, x, y, v):
        
        return
    def show(self):
            
    def showsome(self, tgt):
            
        return
    def showsomejoin(self, tgt):
            
        return

    def search(self, start, goal):
        
        
            
         
                if (i, j) not in move and (i != 0 or j != 0):
                    warp.append((i,j))
        
        
        self.set(start[1],start[0],0)
        d.append((0,cx,cy))
            if d:
                
            else:
                
            if self.get(cx, cy) < cc:
                continue

                
                if self.getgrid(nx, ny) == "#":
                    continue
                if self.get(nx, ny) > cc:
                    self.set(nx,ny,cc)
                    d.append((cc,nx,ny))

                
                if nx < 0 or nx > self.w + 1 or ny < 0 or ny > self.h + 1:
                    continue
                if self.getgrid(nx, ny) == "#":
                    continue
                if self.get(nx, ny) > cc + 1:
                    self.set(nx,ny,)
                    wd.append((,nx,ny))
        
        if ans == INF:
            
            return
        else:
            
            return

def solve():
    
    
    

        
         
    
    
    
    
    [MASK]

        if bnums[i] != bnums[i+1]:
            if fixed[i] and ans[i] != bnums[i]:
                
                return
            if ans[i] < bnums[i]:
                
                return
            
        

    
        if not fixed[i]:
            
            

    

def main():
    
        solve()

    return
if __name__ == "__main__":
    solve()