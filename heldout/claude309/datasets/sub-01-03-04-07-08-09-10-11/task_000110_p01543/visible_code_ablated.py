 sys.stdin.readline()
     
        
           
 
 input()
 input()
         
print('Yes')
print('No')
print('YES')
print('NO')
sys.setrecursionlimit()
INF = 10 ** 18
MOD = 10 ** 9 + 7
    
        
            
        
        G[fr].append([to,cap,cost,len(G[to])])
        G[to].append([fr,0,,])
        ;
        
        
         
         
        while f:
             
            
            
            [MASK]
                
            ;
            while v != s:
                
                
            
            
            
            while v != s:
                
                
                
                
         
        input()
        input()
    
        
        
    
    for i in range(offset, H+offset):
        
        for j in range(offset, W+offset):
            
     
N = INT()
write = build_grid(N, N, 0, int)
erase = build_grid(N, N, 0, int)
grid = build_grid(N, N, '', str, space=0)
mcf = MinCostFlow(N*2+2)
s = N * 2
t = N * 2 + 1
erasesm = 0
for i in range(N):
    mcf.add_edge(s,i,1,0)
    mcf.add_edge(,t,1,0)
    for j in range(N):
            
            mcf.add_edge(i,,1,)
            mcf.add_edge(i,,1,write[i][j])
res = erasesm + mcf.flow(s, t, N)
written = set()
for fr in range(N):
    for to, cap, cost, _ in mcf.G[fr]:
            written.add((fr,))
            
ans = []
for i in range(N):
    for j in range(N):
            ans.append((,,'erase'))
            ans.append((,,'write'))
print(res)
print(len(ans))
for i, j, s in ans:
    print(i, j, s)