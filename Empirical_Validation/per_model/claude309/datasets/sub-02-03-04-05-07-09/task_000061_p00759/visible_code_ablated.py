import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit(10**7)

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
                k, u = heapq.heappop(q)
                    
                v[u] = True

                        
                        
                    vd = k + 1
                        d[uv] = vd
                        heapq.heappush(q, (vd, uv))

             

        sd = search((0,0), set())

        nd = collections.defaultdict(lambda: -1)
            td = search((n-1,m-1), ns)
                    nd[k] = td[k]




            d = collections.defaultdict(lambda: (inf, inf))
            d[s] = (nd[s], 0)
            q = []
            heapq.heappush(q, ((nd[s],0), s))
            v = collections.defaultdict(bool)
                k, u = heapq.heappop(q)
                    
                v[u] = True

                        
                        
                    vd = (k[0],k[1]+1)
                        vd = (nd[uv]+vd[1], vd[1])
                        d[uv] = vd
                        heapq.heappush(q, (vd, uv))

             

        rd = search2((0,0))

        r = rd[(n-1,m-1)][0]
             

         

        n,m = LI()
            
        rr.append(f(n,m))

      


print(main())