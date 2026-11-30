# ... 















class MinCostFlow:
    INF = 10 ** 18

# ... 



 
    def flow(self, s, t, f):
 

    # ... 

        while f:
            dist = [INF]*N
            dist[s] = 0
            update = True
 
            [MASK]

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
    for i in range(offset, H+offset):
        row = _list()
        for j in range(offset, W+offset):
            grid[i][j] = row[j-offset]
    return grid
 
N = INT()

            # ... 

# 負のコストを扱うのでベルマンフォード版の最小費用流を使う
mcf = MinCostFlow(N*2+2)
s = N * 2
t = N * 2 + 1
erasesm = 0

            # ... 

            erasesm += erase[i][j]
            mcf.add_edge(i, N+j, 1, -erase[i][j])
        else:
            mcf.add_edge(i, N+j, 1, write[i][j])
 

res = erasesm + mcf.flow(s, t, N)
written = set()

            # ... 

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