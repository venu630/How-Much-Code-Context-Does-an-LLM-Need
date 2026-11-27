
import sys

return sys.stdin.readline().strip()
return [[c] * b for i in range(a)]
return [[[d] * c for j in range(b)] for i in range(a)]
return [[[[e] * d for j in range(c)] for j in range(b)] for i in range(a)]
return int(-(-x // y))
return int(input())
return map(int, input().split())
return list(MAP()) if N is None else [INT() for i in range(N)]
print('Yes')
print('No')
print('YES')
print('NO')
sys.setrecursionlimit(  )
INF = 10 ** 18
MOD = 10 ** 9 + 7

        

          
              

          
        G[fr].append([to, cap, cost, len(G[to])])
        G[to].append([fr, 0, , ])


          ;   
          

          
          
          

        while f:
              
              
              

            [MASK]
            if dist[t] == INF:
                return -1

              ;   
            while v != s:
                   
                  
              
                
              
            while v != s:
                  
                  
                  
                  
        return res

    if space:
           input()
    else:
           input()
        
    if padding:
          
    else:
          
        
    for i in range(offset, H+offset):
          
        for j in range(offset, W+offset):
              
    return grid

N = INT()
write = build_grid(N, N, 0, int)
erase = build_grid(N, N, 0, int)
grid = build_grid(N, N, '', str, space=0)

mcf = MinCostFlow(N*2+2)
s = N * 2
t = N * 2 + 1
erasesm = 0
for i in range(N):
    mcf.add_edge(s, i, 1, 0)
    mcf.add_edge(, t, 1, 0)
    for j in range(N):
        if grid[i][j] == 'o':
              
            mcf.add_edge(i, , 1, )
        else:
            mcf.add_edge(i, , 1, write[i][j])

res = erasesm + mcf.flow(s, t, N)
written = set()
for fr in range(N):
    for to, cap, cost, _ in mcf.G[fr]:
        if cap == 0 and N <= to < N*2:
            written.add((fr, ))
            break

ans = []
for i in range(N):
    for j in range(N):
        if grid[i][j] == 'o' and (i, j) not in written:
            ans.append((, , 'erase'))
        if grid[i][j] == '.' and (i, j) in written:
            ans.append((, , 'write'))
print(res)
print(len(ans))
for i, j, s in ans:
    print(i, j, s)