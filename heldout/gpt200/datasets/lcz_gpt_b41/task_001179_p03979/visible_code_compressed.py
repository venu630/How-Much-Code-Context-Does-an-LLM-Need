# ... 



def input(): return sys.stdin.readline().strip()

# ... 











def NO(): print('NO')
sys.setrecursionlimit(10 ** 9)
INF = 10 ** 18
MOD = 10 ** 9 + 7



class Dinic:
    """ 最大流(Dinic) """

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
    for i in range(offset, H+offset):
        row = _list()
        for j in range(offset, W+offset):
            grid[i][j] = row[j-offset]
    return grid
 

H, W = MAP()
HW = H * W
grid = build_grid(H, W, '', str, space=0)
 

# 最大流：頂点は各マスのinとout、始点、終点
dn = Dinic(2*H*W+2)
s = 2 * H * W
t = 2 * H * W + 1
 

        # ... 

        if grid[i][j] == 'X':
            # 始点からヤギマスへの辺
            dn.add_link(s, i*W+j, INF)
            # いるマスは切れないので、in,out間のコストはINF

        # ... 

        if i == 0 or i == H-1 or j == 0 or j == W-1:
            dn.add_link(HW+i*W+j, t, INF)
 

ans = dn.max_flow(s, t)
if ans >= INF:
    print(-1)
else:

    print(ans)