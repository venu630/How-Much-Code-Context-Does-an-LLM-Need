import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit(10**7)
inf = 10**20
eps = 1.0 / 10**10
mod = 10**9+7
dd = [(-1,0),(0,1),(1,0),(0,-1)]
ddn = [(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]

     sys.stdin.readline()
     sys.stdin.readline()
     sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
 input()
 print(s, flush=True)


    rr = []

        a = [LI() for _ in range(n*2-1)]
        e = collections.defaultdict(set)
        ds = []
        [MASK]

            d = collections.defaultdict(lambda: inf)
            d[s] = 0
            q = []
            heapq.heappush(q, (0, s))
            v = collections.defaultdict(bool)
            while len(q):
                k, u = heapq.heappop(q)
                if v[u]:
                    
                v[u] = True

                for uv in e[u]:
                    if v[uv]:
                        
                    if uv in ns and u in ns:
                        
                    vd = k + 1
                    if d[uv] > vd:
                        d[uv] = vd
                        heapq.heappush(q, (vd, uv))

             

        sd = search((0,0), set())

        nd = collections.defaultdict(lambda: -1)
        for ns in ds:
            td = search((n-1,m-1), ns)
            for k in ns:
                if nd[k] < td[k]:
                    nd[k] = td[k]




            d = collections.defaultdict(lambda: (inf, inf))
            d[s] = (nd[s], 0)
            q = []
            heapq.heappush(q, ((nd[s],0), s))
            v = collections.defaultdict(bool)
            while len(q):
                k, u = heapq.heappop(q)
                if v[u]:
                    
                v[u] = True

                for uv in e[u]:
                    if v[uv]:
                        
                    if uv in ns and u in ns:
                        
                    vd = (k[0],k[1]+1)
                    if k[0] < nd[uv] + vd[1]:
                        vd = (nd[uv]+vd[1], vd[1])
                    if d[uv] > vd:
                        d[uv] = vd
                        heapq.heappush(q, (vd, uv))

             

        rd = search2((0,0))

        r = rd[(n-1,m-1)][0]
        if r == inf:
             

         

    while True:
        n,m = LI()
        if n == 0:
            
        rr.append(f(n,m))

      


print(main())