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

class MinCostFlow:
        

    def __init__(self, N):
          
              

    def add_edge(self, fr, to, cap, cost):
          
        G[fr].append([to, cap, cost, len(G[to])])
        G[to].append([fr, 0, , ])

    def flow(self, s, t, f):

          ;   
          

          
          
          

        while f:
              
              
              

            [MASK]
            if dist[t] == INF:
                return -1

              ;   
            while v != s:
                   
                  
              
                
              
            while v != s:
                  
                  
                  
                  
        return res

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
    mcf.add_edge(, t, 1, 0)
    for j in range(N):
        if grid[i][j] == 'o':
            # 元々oの所は予め消したものとして、後で帳尻を合わせる
              
            mcf.add_edge(i, , 1, )
        else:
            mcf.add_edge(i, , 1, write[i][j])

res = erasesm + mcf.flow(s, t, N)
written = set()
for fr in range(N):
    # fr(0~N-1)からto(N~N*2-1)を繋ぐ辺で、容量が0だったら使っているマスとみなせる
    for to, cap, cost, _ in mcf.G[fr]:
        if cap == 0 and N <= to < N*2:
            written.add((fr, ))
            break

ans = []
for i in range(N):
    for j in range(N):
        # 元々が書き込み済で結果が未記入なら消す操作
        if grid[i][j] == 'o' and (i, j) not in written:
            ans.append((, , 'erase'))
        # 元々が未記入で結果が書き込み済なら書く操作
        if grid[i][j] == '.' and (i, j) in written:
            ans.append((, , 'write'))
print(res)
print(len(ans))
for i, j, s in ans:
    print(i, j, s)