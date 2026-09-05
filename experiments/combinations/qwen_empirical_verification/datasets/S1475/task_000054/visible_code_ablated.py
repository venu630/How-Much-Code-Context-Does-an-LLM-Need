

def input():  sys.stdin.readline()
def list2d(a, b, c):      
def list3d(a, b, c, d):         
def list4d(a, b, c, d, e):            
def ceil(x, y=1):  
def INT():  input()
def MAP():  input()
def LIST(N=None):          
def Yes(): print('Yes')
def No(): print('No')
def YES(): print('YES')
def NO(): print('NO')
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
            if dist[t] == INF:
                

            ;
            while v != s:
                
                
            
            
            
            while v != s:
                
                
                
                
         

def build_grid(H, W, intv, _type, space=True, padding=False):
    if space:
        input()
    else:
        input()
    
    if padding:
        
    else:
        
    
    for i in range(offset, H+offset):
        
        for j in range(offset, W+offset):
            
     


for i in range(N):
    mcf.add_edge(s,i,1,0)
    mcf.add_edge(,t,1,0)
    for j in range(N):
        if grid[i][j] == 'o':
            
            mcf.add_edge(i,,1,)
        else:
            mcf.add_edge(i,,1,write[i][j])

for fr in range(N):
    for to, cap, cost, _ in mcf.G[fr]:
        if cap == 0 and N <= to < N*2:
            written.add((fr,))
            

for i in range(N):
    for j in range(N):
        if grid[i][j] == 'o' and (i, j) not in written:
            ans.append((,,'erase'))
        if grid[i][j] == '.' and (i, j) in written:
            ans.append((,,'write'))
print(res)
print(len(ans))
for i, j, s in ans:
    print(i, j, s)