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

    INF = 10 ** 18

        self.N = N
        self.G = [[] for i in range(N)]

        G = self.G
        G[fr].append([to, cap, cost, len(G[to])])
        G[to].append([fr, 0, -cost, len(G[fr])-1])


        N = self.N; G = self.G
        INF = MinCostFlow.INF

        res = 0
        prv_v = [0]*N
        prv_e = [0]*N

        while f:
            dist = [INF]*N
            dist[s] = 0
            update = True

            [MASK]
            if dist[t] == INF:
                return -1

            d = f; v = t
            while v != s:
                d = min(d, G[prv_v[v]][prv_e[v]][1])
                v = prv_v[v]
            f -= d
            res += d * dist[t]
            v = t
            while v != s:
                e = G[prv_v[v]][prv_e[v]]
                e[1] -= d
                G[v][e[3]][1] += d
                v = prv_v[v]
        return res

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

N = INT()
write = build_grid(N, N, 0, int)
erase = build_grid(N, N, 0, int)
grid = build_grid(N, N, '', str, space=0)

# 負のコストを扱うのでベルマンフォード版の最小費用流を使う
mcf = MinCostFlow(N*2+2)
s = N * 2
t = N * 2 + 1
erasesm = 0
for i in range(N):
    mcf.add_edge(s, i, 1, 0)
    mcf.add_edge(N+i, t, 1, 0)
    for j in range(N):
        if grid[i][j] == 'o':
            # 元々oの所は予め消したものとして、後で帳尻を合わせる
            erasesm += erase[i][j]
            mcf.add_edge(i, N+j, 1, -erase[i][j])
        else:
            mcf.add_edge(i, N+j, 1, write[i][j])

res = erasesm + mcf.flow(s, t, N)
written = set()
for fr in range(N):
    # fr(0~N-1)からto(N~N*2-1)を繋ぐ辺で、容量が0だったら使っているマスとみなせる
    for to, cap, cost, _ in mcf.G[fr]:
        if cap == 0 and N <= to < N*2:
            written.add((fr, to-N))
            break

ans = []
for i in range(N):
    for j in range(N):
        # 元々が書き込み済で結果が未記入なら消す操作
        if grid[i][j] == 'o' and (i, j) not in written:
            ans.append((i+1, j+1, 'erase'))
        # 元々が未記入で結果が書き込み済なら書く操作
        if grid[i][j] == '.' and (i, j) in written:
            ans.append((i+1, j+1, 'write'))
print(res)
print(len(ans))
for i, j, s in ans:
    print(i, j, s)