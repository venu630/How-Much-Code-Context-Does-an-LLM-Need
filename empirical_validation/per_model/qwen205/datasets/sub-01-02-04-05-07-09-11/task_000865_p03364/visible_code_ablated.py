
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
        

    def search(self):
        grid=self.grid
        move= [(0,1), (0,-1), (1,0), (-1,0)]
        move_eight= [(0,1), (0,-1), (1,0), (-1,0), (1,1), (1,-1), (-1,1), (-1,-1)]

def solve():
    n=getN()
    g= []
        g.append(getS())


    ans=0
    [MASK]

    print(ans)



def main():
    n=getN()
        s="".join([random.choice(["F","T"])for i in range(20)])
        print(s)
        solve(s,1,0)

    
    solve()