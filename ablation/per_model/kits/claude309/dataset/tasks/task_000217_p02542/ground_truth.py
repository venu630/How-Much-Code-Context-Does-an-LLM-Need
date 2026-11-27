for i in range(EGGNUM):
    x,y=EGGS[i]
    USE=[[0]*M for i in range(N)]
    Q=[(x,y)]

    while Q:
        x,y=Q.pop()
        EDGE[N*M+i].add(M*x+y)
        for z,w in [(x+1,y),(x,y+1)]:
            if 0<=z<N and 0<=w<M and USE[z][w]==0 and MAP[z][w]!="#":
                USE[z][w]=1
                Q.append((z,w))
