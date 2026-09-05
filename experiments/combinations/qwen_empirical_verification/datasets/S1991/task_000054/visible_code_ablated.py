 sys.stdin.readline()
     
        
           
 
 input()
 input()
         
print('Yes')
print('No')
print('YES')
print('NO')
sys.setrecursionlimit()
    
        
            
        
        G[fr].append([to,cap,cost,len(G[to])])
        G[to].append([fr,0,,])
        ;
        
        
         
         
        while f:
             
            
            
            [MASK]
            if dist[t] == INF:
                
            ;
            while v != s:
                
                
            
            
            
            while v != s:
                
                
                
                
         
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