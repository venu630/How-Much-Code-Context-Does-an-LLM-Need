


    
def nck(n, k, kaijyo):
     
def npk(n, k, kaijyo):
    if k == 0 or k == n:
         
     
def fact_and_inv(SIZE):
     
     
     
    
    
    
         
        
        
     
def renritsu(A, Y):
    
    
     
    
     
class TwoDimGrid:
    def __init__(self, h, w, wall="#"):
        
        
          
        
        self.get_grid()
        self.init_cost()
    def get_grid(self):
          
            grid.append()
        grid.append( )
        
    def init_cost(self):
         
    def pos(self, x, y):
          
    def getgrid(self, x, y):
         
    def get(self, x, y):
         
    def set(self, x, y, v):
        
        
    def show(self):
            
    def showsome(self, tgt):
            
        
    def showsomejoin(self, tgt):
            
        
    def search(self, start, goal):
        
        
            
         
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
            
            
def solve():
    
    
    
        
         
    
    
    
    
    [MASK]
        if bnums[i] != bnums[i+1]:
            if fixed[i] and ans[i] != bnums[i]:
                
                
            if ans[i] < bnums[i]:
                
                
            
        
    
        if not fixed[i]:
            
            
    
def main():
    
        solve()
    
if __name__ == "__main__":
    solve()