# -*- coding: utf-8 -*-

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
sys.setrecursionlimit(10 ** 9)
INF = 10 ** 18
MOD = 10 ** 9 + 7

    """ 最大流(Dinic) """

    INF = 10 ** 18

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
                if cap > 0 and depth[to] < 0:
                    depth[to] = depth[v] + 1
                    q.append(to)
        self.depth = depth
 
        if v == t:
            return flow
        links_v = self.links[v]
        [MASK]
        return 0
 
        INF = Dinic.INF
        flow = 0
        while True:
            self.bfs(s)
            if self.depth[t] < 0:
                return flow
            self.progress = [0] * self.n
            current_flow = self.dfs(s, t, INF)
            while current_flow > 0:
                flow += current_flow
                current_flow = self.dfs(s, t, INF)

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
    for i in range(offset, H+offset):
        row = _list()
        for j in range(offset, W+offset):
            grid[i][j] = row[j-offset]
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
            total += 1
            if i+1 < H and grid[i+1][j] == '#':
                adjcnt += 1
            if j+1 < W and grid[i][j+1] == '#':
                adjcnt += 1

dinic = Dinic(N+adjcnt+2)
s = N + adjcnt
t = N + adjcnt + 1
k = N
for i in range(H):
    for j in range(W):
        # 同じ側から(i, j)と(i+1, j)選択する場合に、利得1を与える
        if i+1 < H and grid[i][j] == grid[i+1][j] == '#':
            dinic.add_link(s, k, 1)
            dinic.add_link(k, i*W+j, INF)
            dinic.add_link(k, (i+1)*W+j, INF)
            k += 1
        if j+1 < W and grid[i][j] == grid[i][j+1] == '#':
            dinic.add_link(k, t, 1)
            dinic.add_link(i*W+j, k, INF)
            dinic.add_link(i*W+j+1, k, INF)
            k += 1

res = dinic.max_flow(s, t)
ans = total - (adjcnt - res)
print(ans)