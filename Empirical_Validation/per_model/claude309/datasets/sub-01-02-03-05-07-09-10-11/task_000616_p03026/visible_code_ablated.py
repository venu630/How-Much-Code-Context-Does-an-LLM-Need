    m,n=-(1<<31),-1
        if m < v:
            m,n=v,i
     
        self.N=N
        self.V=list(range(N))
        self.E= [[]for _ in range(N)]
        """辺を加える。edgeは(始点, 終点、重み)からなるリスト
        重みがなければ、重み1とする。
        """
        if len(edge) == 2:
            edge.append(1)
        elif len(edge) != 3:
            print("error in add_edge")
            pass
        s,t,w=edge
        self.E[s].append([t,w])
        self.E[t].append([s,w])
        pass
    """ グラフgにおいて、始点sから各頂点への最短路を求める
    引数
    g: グラフ, s: 始点
    返り値
    dist: 始点からの距離が格納されたリスト
    prev: 始点から最短経路で移動する場合、各頂点に至る前の頂点のリスト
    """
    dist= [INF]*g.N
    dist[s]=0
    prev= [None]*g.N
    Q= []
    heapq.heappush(Q, (dist[s],s))
        _,u=heapq.heappop(Q)
            if dist[v] > dist[u] + w:
                dist[v]=dist[u]+w
                prev[v]=u
                heapq.heappush(Q, (dist[v],v))
     
    g=Graph(N)
        g.add_edge([_f-1,_t-1])
    dist,prev=shortestPath(g,0)
    s=argmax(dist)
    dist,prev=shortestPath(g,s)
    g=argmax(dist)
    c.sort()
    ans=-1
    haichi= [0]*N
    [MASK]
    buf= []
        if haichi[i] == 0:
            buf.append(i)
    buf.sort(key=lambda x:dist[x])
        haichi[b]=c.pop()
        ans+=haichi[b]
    print(ans)
    print(*haichi)
    
                yield word
    tokens=iterate_tokens()
    N=int(next(tokens))
    a= [int()]* (N-1)
    b= [int()]* (N-1)
        a[i]=int(next(tokens))
        b[i]=int(next(tokens))
    c= [int(next(tokens))for _ in range(N)]
    solve(N,a,b,c)
if __name__ == '__main__':
    main()