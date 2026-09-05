
import sys

 sys.stdin.readline()
       
           
               
   
 input()
  input()
           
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
         

        _input = lambda: input().split()
        _input = lambda: input()
    _list = lambda: list(map(_type, _input()))
        offset = 1
        offset = 0
    grid = list2d(H+offset*2, W+offset*2, intv)
    for i in range(offset, H+offset):
        row = _list()
        for j in range(offset, W+offset):
            grid[i][j] = row[j-offset]
     

N = INT()
write = build_grid(N, N, 0, int)
erase = build_grid(N, N, 0, int)
grid = build_grid(N, N, '', str, space=0)

mcf = MinCostFlow(N*2+2)
s = N * 2
t = N * 2 + 1
erasesm = 0
for i in range(N):
    mcf.add_edge(s, i, 1, 0)
    mcf.add_edge(N+i, t, 1, 0)
    for j in range(N):
            erasesm += erase[i][j]
            mcf.add_edge(i, N+j, 1, -erase[i][j])
            mcf.add_edge(i, N+j, 1, write[i][j])

res = erasesm + mcf.flow(s, t, N)
written = set()
for fr in range(N):
    for to, cap, cost, _ in mcf.G[fr]:
            written.add((fr, to-N))
            

ans = []
for i in range(N):
    for j in range(N):
            ans.append((i+1, j+1, 'erase'))
            ans.append((i+1, j+1, 'write'))
print(res)
print(len(ans))
for i, j, s in ans:
    print(i, j, s)