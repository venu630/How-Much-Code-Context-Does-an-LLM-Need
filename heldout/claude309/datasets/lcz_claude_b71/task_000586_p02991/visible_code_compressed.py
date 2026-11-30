# https://atcoder.jp/contests/abc132/tasks/abc132_e
# ぱっと思いつくのはダイクストラで3回で到達できる点を探索していくとかかなぁ
import sys
sys.setrecursionlimit(1 << 25)
read = sys.stdin.readline
ra = range
enu = enumerate

# ... 






def read_col(H):
    '''H is number of rows
    A列、B列が与えられるようなとき
    ex1)A,B=read_col(H)    ex2) A,=read_col(H) #一列の場合'''
    ret = []
    for _ in range(H):
        ret.append(list(map(int, read().split())))
    return tuple(map(list, zip(*ret)))

# ... 










 

def dijkstra(graph, s, N):

    # ... 

    D ... 各点までの最短距離
    P ... 最短経路木における親
    '''
    # pq = PriorityQueue([])
    pq = deque([])
    D = [2**31] * N
    D[s] = 0
    pq.append((D[s], s))  # (最短距離, 次のノード)
    [MASK]

    return D


 

def next_node(v):

    # 距離3のノードの集合を集めてくる
    ret = set()
    q = deque([(0, v)])
    while q:
        d, u = q.popleft()
        if d == 3:
            ret.add(u)
            continue
        for to in graph[u]:
            q.append((d + 1, to))
    return ret
 

    # ... 