# ... 















class Dinic:
    """ 最大流(Dinic) """

# ... 




 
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
    for i in range(offset, H+offset):
        row = _list()
        for j in range(offset, W+offset):
            grid[i][j] = row[j-offset]
    return grid
 

        # ... 

# 最大流：頂点は各マスのinとout、始点、終点
dn = Dinic(2*H*W+2)
s = 2 * H * W
t = 2 * H * W + 1
 

        # ... 