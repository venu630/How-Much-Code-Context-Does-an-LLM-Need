

def input(): return .strip()
def list2d(a, b, c): return [[c]*b for i in range(a)]
def list3d(a, b, c, d): return [[[d]*c for j in range(b)]for i in range(a)]
def list4d(a, b, c, d, e): return [[[[e]*d for j in range(c)]for j in range(b)]for i in range(a)]
def ceil(x, y=1): return int(-(-x//y))
def INT(): return int()
def MAP(): return map(int,.split())
def LIST(N=None): return list(MAP())if N is None else [INT()for i in range(N)]
def Yes(): 
def No(): 
def YES(): 
def NO(): 
sys.setrecursionlimit()

class MinCostFlow:
    

    def __init__(self, N):
        
            

    def add_edge(self, fr, to, cap, cost):
        
        G[fr].append([to,cap,cost,len(G[to])])
        G[to].append([fr,0,,])

    def flow(self, s, t, f):

        ;
        

        
         
         

        while f:
             
            
            

            [MASK]
                return-1

            ;
            while v != s:
                
                
            
            
            
            while v != s:
                
                
                
                
        return res

def build_grid(H, W, intv, _type, space=True, padding=False):
        
        
    
        
        
    
    for i in range(offset, H+offset):
        
        for j in range(offset, W+offset):
            
    return grid


for i in range(N):
    mcf.add_edge(s,i,1,0)
    mcf.add_edge(,t,1,0)
    for j in range(N):
            
            mcf.add_edge(i,,1,)
            mcf.add_edge(i,,1,write[i][j])

for fr in range(N):
    for to, cap, cost, _ in mcf.G[fr]:
            written.add((fr,))
            break

for i in range(N):
    for j in range(N):
            ans.append((,,'erase'))
            ans.append((,,'write'))


for i, j, s in ans:
    