sys.setrecursionlimit(10**6)
input=sys.stdin.readline

inf=float('inf')
mod = 10**9+7
    print(*a,sep='\n')
 
 input()
 input()
 input()
 
    input()
 
    
    
    
    input()
 input()
 input()
 input()
        self.nodes=[-1]*n
             
            self.nodes[x]=self.get_root(self.nodes[x])
             
        root_x=self.get_root(x)
        root_y=self.get_root(y)
        [MASK]
    N,M=MI()
    uf=UnionFind(N)
    get_root,unite,nodes=uf.get_root,uf.unite,uf.nodes
    edge= []
        s,t,c=MI()
        edge.append((c,s,t))
    edge.sort()
    ans=0
            unite(u,v)
            ans+=cost
    print(ans)
    main()
"""
 N,M = MI()
    edge = [[] for _ in range(N)]
    for i in range(M):
        s,t,c = MI()
        edge[s].append((c,t))
        edge[t].append((c,s))
    pri_queue = edge[0]
    heapify(pri_queue)
    spanning = set([0])
    ans = 0
    # print(pri_queue)
    while pri_queue:
        cost,to = heappop(pri_queue)
        if to not in spanning:
            # print(to)
            ans += cost
            spanning.add(to)
            for cost,to in edge[to]:
                heappush(pri_queue,(cost,to))
    print(ans)
"""