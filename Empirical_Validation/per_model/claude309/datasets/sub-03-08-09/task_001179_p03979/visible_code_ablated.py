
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

    """ 最大流(Dinic) """

          
              
          
          
 
        self.links[_from].append([cap, to, len(self.links[to])])
        self.links[to].append([0, _from,   ])
 
        from collections import deque

            
          
          
        while q:
              
            for cap, to, _ in self.links[v]:
                if cap > 0 and depth[to] < 0:
                        
                    q.append(to)
          
 
        if v == t:
            return flow
          
        [MASK]
        return 0
 
          
        while True:
            self.bfs(s)
            if self.depth[t] < 0:
                return flow
                
                
            while current_flow > 0:
                  
                    

    if space:
           input()
    else:
           input()
        
    if padding:
          
    else:
          
        
    for i in range(offset, H+offset):
          
        for j in range(offset, W+offset):
              
    return grid

H, W = MAP()
HW = H * W
grid = build_grid(H, W, '', str, space=0)

dn = Dinic(2*H*W+2)
s = 2 * H * W
t = 2 * H * W + 1

for i in range(H):
    for j in range(W):
        if i != 0:
            dn.add_link(, , INF)
        if i != H-1:
            dn.add_link(, , INF)
        if j != 0:
            dn.add_link(, , INF)
        if j != W-1:
            dn.add_link(, , INF)
        if grid[i][j] == 'X':
            dn.add_link(s, , INF)
            dn.add_link(, , INF)
        else:
            dn.add_link(, , 1)
        if i == 0 or i == H-1 or j == 0 or j == W-1:
            dn.add_link(, t, INF)

ans = dn.max_flow(s, t)
if ans >= INF:
    print(-1)
else:
    print(ans)