# ... 















class Dinic:
    """ 最大流(Dinic) """

    INF = 10 ** 18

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

    # ... 

H, W = MAP()
grid = build_grid(H, W, '', str, space=0)
 

    # ... 

dinic = Dinic(N+adjcnt+2)
s = N + adjcnt
t = N + adjcnt + 1
k = N

    # ... 

res = dinic.max_flow(s, t)
ans = total - (adjcnt - res)
print(ans)