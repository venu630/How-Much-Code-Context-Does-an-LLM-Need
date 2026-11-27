
input()
input()
input()
    input()


def nck(n, k, kaijyo):
     

def npk(n, k, kaijyo):
         
     

def fact_and_inv(SIZE):
    inv= [0]*SIZE
    fac= [0]*SIZE
    finv= [0]*SIZE
    inv[1]=1
    fac[0]=fac[1]=1
    finv[0]=finv[1]=1
        inv[i]=MOD- (MOD//i)*inv[MOD%i]%MOD
        fac[i]=fac[i-1]*i%MOD
        finv[i]=finv[i-1]*inv[i]%MOD

     

def renritsu(A, Y):
    A=np.matrix(A)
    Y=np.matrix(Y)
    Y=np.reshape(Y, (-1,1))
    X=np.linalg.solve(A,Y)

     

class TwoDimGrid:
    def __init__(self, h, w, wall="#"):
        self.h=h
        self.w=w
        self.size= (h+2)* (w+2)
        self.wall=wall
        self.get_grid()
        self.init_cost()

    def get_grid(self):
        grid= [self.wall* (self.w+2)]
            grid.append(self.wall+getS()+self.wall)

        grid.append(self.wall* (self.w+2))
        self.grid=grid
    def init_cost(self):
        self.cost= [INF]*self.size

    def pos(self, x, y):
          
    def getgrid(self, x, y):
         
    def get(self, x, y):
         
    def set(self, x, y, v):
        self.cost[self.pos(x,y)]=v
        
    def show(self):
            print(self.cost[(self.w + 2) * i:(self.w + 2) * (i+1)])
    def showsome(self, tgt):
            print(t)
        
    def showsomejoin(self, tgt):
            print("".join(t))
        

    def search(self, start, goal):
        grid=self.grid
        cy,cx=start
        move= [(0,1), (0,-1), (1,0), (-1,0)]
        warp= []
                    warp.append((i,j))
        d=deque()
        wd=deque()
        self.set(start[1],start[0],0)
        d.append((0,cx,cy))
                cc,cx,cy=d.popleft()
                cc,cx,cy=wd.popleft()
                

                nx,ny=dx+cx,dy+cy
                    
                    self.set(nx,ny,cc)
                    d.append((cc,nx,ny))

                nx,ny=dx+cx,dy+cy
                    
                    
                    self.set(nx,ny,cc+1)
                    wd.append((cc+1,nx,ny))
        ans=self.get(goal[1],goal[0])
            print(-1)
            
            print(ans)
            

def solve():
    n=getN()
    anums=getList()
    bnums=getList()

    fixed= [0for i in range(n)]
    ans= [INF for i in range(n)]
    fixed[0]=1
    fixed[-1]=1
    ans[0]=anums[0]
    ans[-1]=bnums[-1]
    [MASK]

                print(0)
                
                print(0)
                
            fixed[i]=1
        ans[i]=min(ans[i],bnums[i])

    a=1
            a*=ans[i]
            a%=MOD

    print(a)

def main():
    n=getN()
        solve()

    
    solve()