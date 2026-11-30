# -*- coding: utf-8 -*-

import sys



def input(): return sys.stdin.readline().strip()

# ... 






def MAP(): return map(int, input().split())


def LIST(N=None): return list(MAP()) if N is None else [INT() for i in range(N)]

# ... 




def NO(): print('NO')
sys.setrecursionlimit(10 ** 9)
INF = 10 ** 18
MOD = 10 ** 9 + 7



class Dinic:
    """ 最大流(Dinic) """

    INF = 10 ** 18

# ... 



 
    def bfs(self, s):
        from collections import deque

        depth = [-1] * self.n
        depth[s] = 0
        q = deque([s])
        while q:
            v = q.popleft()
            for cap, to, _ in self.links[v]:
                if cap > 0 and depth[to] < 0:
                    depth[to] = depth[v] + 1
                    q.append(to)
        self.depth = depth


 
    def dfs(self, v, t, flow):
        if v == t:
            return flow
        links_v = self.links[v]
        [MASK]
        return 0

# ... 


 
def build_grid(H, W, intv, _type, space=True, padding=False):
    # 入力がスペース区切りかどうか
    if space:
        _input = lambda: input().split()
    else:
        _input = lambda: input()
    _list = lambda: list(map(_type, _input()))
    # 余白の有無
    if padding:
        offset = 1
    else:
        offset = 0
    grid = list2d(H+offset*2, W+offset*2, intv)

    # ... 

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
            total += 1
            if i+1 < H and grid[i+1][j] == '#':
                adjcnt += 1
            if j+1 < W and grid[i][j+1] == '#':
                adjcnt += 1
 

dinic = Dinic(N+adjcnt+2)
s = N + adjcnt
t = N + adjcnt + 1
k = N

    # ... 

res = dinic.max_flow(s, t)
ans = total - (adjcnt - res)
print(ans)