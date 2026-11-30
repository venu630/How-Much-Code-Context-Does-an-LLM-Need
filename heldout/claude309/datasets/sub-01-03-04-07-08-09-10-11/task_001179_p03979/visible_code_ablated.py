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
    """ 最大流(Dinic) """
        
            
        
        
        self.links[_from].append([cap,to,len(self.links[to])])
        self.links[to].append([0,_from,])
         
        
        
        while q:
            
            for cap, to, _ in self.links[v]:
                    
                    q.append(to)
        
             
        
        [MASK]
         
        
        while True:
            self.bfs(s)
                 
             
            
            while current_flow > 0:
                
                
        input()
        input()
    
        
        
    
    for i in range(offset, H+offset):
        
        for j in range(offset, W+offset):
            
     
H, W = MAP()
HW = H * W
grid = build_grid(H, W, '', str, space=0)
dn = Dinic(2*H*W+2)
s = 2 * H * W
t = 2 * H * W + 1
for i in range(H):
    for j in range(W):
            dn.add_link(,,INF)
            dn.add_link(,,INF)
            dn.add_link(,,INF)
            dn.add_link(,,INF)
            dn.add_link(s,,INF)
            dn.add_link(,,INF)
            dn.add_link(,,1)
            dn.add_link(,t,INF)
ans = dn.max_flow(s, t)
    print(-1)
    print(ans)