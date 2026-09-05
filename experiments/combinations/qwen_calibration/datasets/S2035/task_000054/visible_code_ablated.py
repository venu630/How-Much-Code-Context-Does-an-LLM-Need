def input():  
def list2d(a, b, c):      
def list3d(a, b, c, d):         
def list4d(a, b, c, d, e):            
def ceil(x, y=1):  
def INT():  
def MAP():  
def LIST(N=None):          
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
        
        
         
         
             
            
            
            [MASK]
            if dist[t] == INF:
                
            ;
                
                
            
            
            
                
                
                
                
         
def build_grid(H, W, intv, _type, space=True, padding=False):
    if space:
        
    else:
        
    
    if padding:
        
    else:
        
    
        
            
     
    mcf.add_edge(s,i,1,0)
    mcf.add_edge(,t,1,0)
        if grid[i][j] == 'o':
            
            mcf.add_edge(i,,1,)
        else:
            mcf.add_edge(i,,1,write[i][j])
        if cap == 0 and N <= to < N*2:
            written.add((fr,))
            
        if grid[i][j] == 'o' and (i, j) not in written:
            ans.append((,,'erase'))
        if grid[i][j] == '.' and (i, j) in written:
            ans.append((,,'write'))


    