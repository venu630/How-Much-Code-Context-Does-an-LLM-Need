

sys.setrecursionlimit(2147483647)
def LI():  sys.stdin.buffer.readline()
def I():  sys.stdin.buffer.readline()
def LS():  sys.stdin.buffer.readline()
def S():  sys.stdin.buffer.readline()
def IR(n):     
def LIR(n):     
def SR(n):     
def LSR(n):     
def SRL(n):     
def MSRL(n):        



class UnionFind:
    def __init__(self, n):
         
         
         
        

    def root(self, x):
        if self.table[x] < 0:
             
        else:
            
             

    def is_same(self, x, y):
         

    def get_size(self, x):
         

    def unite(self, x, y):
        
        
        if r1 == r2:
            
        
        
        [MASK]
        


    def get_cycle(self, x):
         

    def add_cycle(self, x):
        
        


for r, c, a in rca:
    ;
    if uf.is_same(r, h + c):
        if uf.get_cycle(r):
            
        else:
            uf.add_cycle(r)
            
    else:
        if uf.get_cycle(uf.root(r)) and uf.get_cycle(uf.root(h + c)):
            
        else:
            uf.unite(r,)
            


print(ans)