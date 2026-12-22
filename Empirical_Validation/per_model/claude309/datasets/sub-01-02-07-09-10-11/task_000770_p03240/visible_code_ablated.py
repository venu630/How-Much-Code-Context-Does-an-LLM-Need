input()
input()
input()
    input()
def nck(n, k, kaijyo):
     
def npk(n, k, kaijyo):
    if k == 0 or k == n:
         
     
def fact_and_inv(SIZE):
    inv= [0]*SIZE
    fac= [0]*SIZE
    finv= [0]*SIZE
    inv[1]=1
    fac[0]=fac[1]=1
    finv[0]=finv[1]=1
    for i in range(2, SIZE):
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
        for i in range(self.h):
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
        for i in range(self.h+2):
            print(self.cost[(self.w + 2) * i:(self.w + 2) * (i+1)])
    def showsome(self, tgt):
        for t in tgt:
            print(t)
        
    def showsomejoin(self, tgt):
        for t in tgt:
            print("".join(t))
        
    def search(self):
        grid=self.grid
        move= [(0,1), (0,-1), (1,0), (-1,0)]
        move_eight= [(0,1), (0,-1), (1,0), (-1,0), (1,1), (1,-1), (-1,1), (-1,-1)]
def judge(id, sho, n):
    hito= [0]
    for i in range(n):
        if id % 2 == 1:
            hito.append(1)
        else:
            hito.append(0)
        id//=2
    for i, h in enumerate(hito):
        if i == 0:
            
        if h == 1:
            for x, y in sho[i-1]:
                if hito[x] != y:
                    
     
def solve():
    n=getN()
    q= []
    for i in range(n):
        q.append(getList())
    q.sort(key=lambda x:-x[2])
    for i in range(0, 101):
        for j in range(0, 101):
            ch=-1
            ok=True
            for x, y, h in q:
                ins=h+abs(x-i)+abs(y-j)
                [MASK]
            if ok:
                print(i, j, ch)
                
def main():
    n=getN()
    for _ in range(n):
        solve()
    
if __name__ == "__main__":
    solve()