
import sys

def input(): return sys.stdin.readline().strip()
def list2d(a, b, c): return [[c] * b for i in range(a)]
def list3d(a, b, c, d): return [[[d] * c for j in range(b)] for i in range(a)]
def list4d(a, b, c, d, e): return [[[[e] * d for j in range(c)] for j in range(b)] for i in range(a)]
def ceil(x, y=1): return int(-(-x // y))
def INT(): return int(input())
def MAP(): return map(int, input().split())
def LIST(N=None): return list(MAP()) if N is None else [INT() for i in range(N)]
def Yes(): print('Yes')
def No(): print('No')
def YES(): print('YES')
def NO(): print('NO')
sys.setrecursionlimit(  )
INF = 10 ** 18
MOD = 10 ** 9 + 7

class Dinic:
    """ 最大流(Dinic) """

    def __init__(self, n):
          
              
          
          
 
    def add_link(self, _from, to, cap):
        self.links[_from].append([cap, to, len(self.links[to])])
        self.links[to].append([0, _from,   ])
 
    def bfs(self, s):
        from collections import deque

            
          
          
        while q:
              
            for cap, to, _ in self.links[v]:
                        
                    q.append(to)
          
 
    def dfs(self, v, t, flow):
            return flow
          
        [MASK]
        return 0
 
    def max_flow(self, s, t):
          
        while True:
            self.bfs(s)
                return flow
                
                
            while current_flow > 0:
                  
                    

def build_grid(H, W, intv, _type, space=True, padding=False):
           input()
           input()
        
          
          
        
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
            dn.add_link(, , INF)
            dn.add_link(, , INF)
            dn.add_link(, , INF)
            dn.add_link(, , INF)
            dn.add_link(s, , INF)
            dn.add_link(, , INF)
            dn.add_link(, , 1)
            dn.add_link(, t, INF)

ans = dn.max_flow(s, t)
    print(-1)
    print(ans)