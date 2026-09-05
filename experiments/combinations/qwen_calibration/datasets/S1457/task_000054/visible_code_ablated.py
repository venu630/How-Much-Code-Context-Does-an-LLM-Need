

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
INF = 10 ** 18
MOD = 10 ** 9 + 7

class MinCostFlow:
    

    def __init__(self, N):
        
            

    def add_edge(self, fr, to, cap, cost):
        
        G[fr].append([to,cap,cost,len(G[to])])
        G[to].append([fr,0,,])

    def flow(self, s, t, f):

        ;
        

        
         
         

             
            
            

            [MASK]
            if dist[t] == INF:
                return-1

            ;
                
                
            
            
            
                
                
                
                
        return res

def build_grid(H, W, intv, _type, space=True, padding=False):
    if space:
        
    else:
        
    
    if padding:
        
    else:
        
    
        
            
    return grid

N = INT()
write = build_grid(N, N, 0, int)
erase = build_grid(N, N, 0, int)
grid = build_grid(N, N, '', str, space=0)

mcf = MinCostFlow(N*2+2)
s = N * 2
t = N * 2 + 1
erasesm = 0
    mcf.add_edge(s,i,1,0)
    mcf.add_edge(,t,1,0)
        if grid[i][j] == 'o':
            
            mcf.add_edge(i,,1,)
        else:
            mcf.add_edge(i,,1,write[i][j])

res = erasesm + mcf.flow(s, t, N)
written = set()
        if cap == 0 and N <= to < N*2:
            written.add((fr,))
            break

ans = []
        if grid[i][j] == 'o' and (i, j) not in written:
            ans.append((,,'erase'))
        if grid[i][j] == '.' and (i, j) in written:
            ans.append((,,'write'))


    