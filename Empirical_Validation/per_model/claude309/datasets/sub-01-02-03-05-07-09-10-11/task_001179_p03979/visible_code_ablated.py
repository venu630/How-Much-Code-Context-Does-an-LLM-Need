 sys.stdin.readline()
     
        
           
 
 input()
 input()
         
print('Yes')
print('No')
print('YES')
print('NO')
sys.setrecursionlimit(10**9)
    """ 最大流(Dinic) """
        self.n=n
        self.links= [[]for _ in range(n)]
        self.depth=None
        self.progress=None
        self.links[_from].append([cap,to,len(self.links[to])])
        self.links[to].append([0,_from,len(self.links[_from])-1])
        depth= [-1]*self.n
        depth[s]=0
        q=deque([s])
            v=q.popleft()
                if cap > 0 and depth[to] < 0:
                    depth[to]=depth[v]+1
                    q.append(to)
        self.depth=depth
        if v == t:
             
        links_v=self.links[v]
        [MASK]
         
        flow=0
            self.bfs(s)
            if self.depth[t] < 0:
                 
            self.progress= [0]*self.n
            current_flow=self.dfs(s,t,INF)
                flow+=current_flow
                current_flow=self.dfs(s,t,INF)
    if space:
        _input=lambda:input().split()
    else:
        _input=lambda:input()
    _list=lambda:list(map(_type,_input()))
    if padding:
        offset=1
    else:
        offset=0
    grid=list2d(H+offset*2,W+offset*2,intv)
        row=_list()
            grid[i][j]=row[j-offset]
     
        if i != 0:
            dn.add_link(HW+i*W+j,i*W+j-W,INF)
        if i != H-1:
            dn.add_link(HW+i*W+j,i*W+j+W,INF)
        if j != 0:
            dn.add_link(HW+i*W+j,i*W+j-1,INF)
        if j != W-1:
            dn.add_link(HW+i*W+j,i*W+j+1,INF)
        if grid[i][j] == 'X':
            dn.add_link(s,i*W+j,INF)
            dn.add_link(i*W+j,HW+i*W+j,INF)
        else:
            dn.add_link(i*W+j,HW+i*W+j,1)
        if i == 0 or i == H-1 or j == 0 or j == W-1:
            dn.add_link(HW+i*W+j,t,INF)
if ans >= INF:
    print(-1)
else:
    print(ans)