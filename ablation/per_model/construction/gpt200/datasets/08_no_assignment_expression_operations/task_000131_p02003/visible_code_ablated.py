# -*- coding: utf-8 -*-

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
                if cap > 0 and depth[to] < 0:
                        
                    q.append(to)
          
 
    def dfs(self, v, t, flow):
        if v == t:
            return flow
          
        [MASK]
        return 0
 
    def max_flow(self, s, t):
          
          
        while True:
            self.bfs(s)
            if self.depth[t] < 0:
                return flow
                
                
            while current_flow > 0:
                  
                    

def build_grid(H, W, intv, _type, space=True, padding=False):
    # 入力がスペース区切りかどうか
    if space:
           input()
    else:
           input()
        
    # 余白の有無
    if padding:
          
    else:
          
        
    for i in range(offset, H+offset):
          
        for j in range(offset, W+offset):
              
    return grid

H, W = MAP()
grid = build_grid(H, W, '', str, space=0)

N = H * W
M = 0
# 黒マスの数
total = 0
# 黒マスが隣り合う箇所の数
adjcnt = 0
for i in range(H):
    for j in range(W):
        if grid[i][j] == '#':
              
            if i+1 < H and grid[i+1][j] == '#':
                  
            if j+1 < W and grid[i][j+1] == '#':
                  

dinic = Dinic(N+adjcnt+2)
s = N + adjcnt
t = N + adjcnt + 1
k = N
for i in range(H):
    for j in range(W):
        # 同じ側から(i, j)と(i+1, j)選択する場合に、利得1を与える
        if i+1 < H and grid[i][j] == grid[i+1][j] == '#':
            dinic.add_link(s, k, 1)
            dinic.add_link(k, , INF)
            dinic.add_link(k, , INF)
              
        if j+1 < W and grid[i][j] == grid[i][j+1] == '#':
            dinic.add_link(k, t, 1)
            dinic.add_link(, k, INF)
            dinic.add_link(, k, INF)
              

res = dinic.max_flow(s, t)
ans = total - (adjcnt - res)
print(ans)