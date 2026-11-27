
import sys

 sys.stdin.readline()
       
           
               
   
 input()
  input()
           
print('Yes')
print('No')
print('YES')
print('NO')
sys.setrecursionlimit(10 ** 9)

    """ 最大流(Dinic) """

        self.n = n
        self.links = [[] for _ in range(n)]
        self.depth = None
        self.progress = None
 
        self.links[_from].append([cap, to, len(self.links[to])])
        self.links[to].append([0, _from, len(self.links[_from]) - 1])
 
        from collections import deque

        depth = [-1] * self.n
        depth[s] = 0
        q = deque([s])
        while q:
            v = q.popleft()
            for cap, to, _ in self.links[v]:
                    depth[to] = depth[v] + 1
                    q.append(to)
        self.depth = depth
 
             
        links_v = self.links[v]
        [MASK]
         
 
        flow = 0
        while True:
            self.bfs(s)
                 
            self.progress = [0] * self.n
            current_flow = self.dfs(s, t, INF)
            while current_flow > 0:
                flow += current_flow
                current_flow = self.dfs(s, t, INF)

        _input = lambda: input().split()
        _input = lambda: input()
    _list = lambda: list(map(_type, _input()))
        offset = 1
        offset = 0
    grid = list2d(H+offset*2, W+offset*2, intv)
    for i in range(offset, H+offset):
        row = _list()
        for j in range(offset, W+offset):
            grid[i][j] = row[j-offset]
     



for i in range(H):
    for j in range(W):
            dn.add_link(HW+i*W+j, i*W+j-W, INF)
            dn.add_link(HW+i*W+j, i*W+j+W, INF)
            dn.add_link(HW+i*W+j, i*W+j-1, INF)
            dn.add_link(HW+i*W+j, i*W+j+1, INF)
            dn.add_link(s, i*W+j, INF)
            dn.add_link(i*W+j, HW+i*W+j, INF)
            dn.add_link(i*W+j, HW+i*W+j, 1)
            dn.add_link(HW+i*W+j, t, INF)

    print(-1)
    print(ans)