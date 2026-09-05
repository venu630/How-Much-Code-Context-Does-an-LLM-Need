

return .strip()
return [[c]*b for i in range(a)]
return [[[d]*c for j in range(b)]for i in range(a)]
return [[[[e]*d for j in range(c)]for j in range(b)]for i in range(a)]
return int(-(-x//y))
return int()
return map(int,.split())
return list(MAP())if N is None else [INT()for i in range(N)]




sys.setrecursionlimit(10**9)

    INF=10**18

        self.N=N
        self.G= [[]for i in range(N)]

        G=self.G
        G[fr].append([to,cap,cost,len(G[to])])
        G[to].append([fr,0,-cost,len(G[fr])-1])


        N=self.N;G=self.G
        INF=MinCostFlow.INF

        res=0
        prv_v= [0]*N
        prv_e= [0]*N

        while f:
            dist= [INF]*N
            dist[s]=0
            update=True

            [MASK]
                return-1

            d=f;v=t
            while v != s:
                d=min(d,G[prv_v[v]][prv_e[v]][1])
                v=prv_v[v]
            f-=d
            res+=d*dist[t]
            v=t
            while v != s:
                e=G[prv_v[v]][prv_e[v]]
                e[1]-=d
                G[v][e[3]][1]+=d
                v=prv_v[v]
        return res

        _input=lambda:.split()
        _input=lambda:
    _list=lambda:list(map(_type,_input()))
        offset=1
        offset=0
    grid=list2d(H+offset*2,W+offset*2,intv)
    for i in range(offset, H+offset):
        row=_list()
        for j in range(offset, W+offset):
            grid[i][j]=row[j-offset]
    return grid


for i in range(N):
    mcf.add_edge(s,i,1,0)
    mcf.add_edge(N+i,t,1,0)
    for j in range(N):
            erasesm+=erase[i][j]
            mcf.add_edge(i,N+j,1,-erase[i][j])
            mcf.add_edge(i,N+j,1,write[i][j])

for fr in range(N):
    for to, cap, cost, _ in mcf.G[fr]:
            written.add((fr,to-N))
            break

for i in range(N):
    for j in range(N):
            ans.append((i+1,j+1,'erase'))
            ans.append((i+1,j+1,'write'))


for i, j, s in ans:
    