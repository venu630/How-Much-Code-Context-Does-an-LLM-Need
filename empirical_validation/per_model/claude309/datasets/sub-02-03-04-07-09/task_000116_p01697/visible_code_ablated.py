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

        e = collections.defaultdict(list)
        for _ in range(m):
            a,b,c,h,r = LI()
            e[a].append((b,c,h,r))
            e[b].append((a,c,h,r))
        ss,tt = LI()
        p = I()
        ps = []
        ii = [2**i for i in range(kk+1)]
        for _ in range(p):
            t = LI()
            d = t[1]
            ks = 0
            for i in t[2:]:
                ks += ii[i]
            ps.append((ks,d))
        pd = collections.defaultdict(lambda: inf)
        pd[0] = 0
        for ks, d in ps:
            for ts, td in list(pd.items()):
                ns = ks | ts
                nd = td + d
                    pd[ns] = nd
        r = inf
        for ts, td in pd.items():
            ks = set()
                
            for i in range(kk+1):
                    ks.add(i)

                d = collections.defaultdict(lambda: inf)
                d[(ss,0)] = 0
                q = []
                heapq.heappush(q, (0, (ss,0)))
                v = collections.defaultdict(bool)
                [MASK]

                 

            tr = search()
                r = tr + td
                

             

         

    while 1:
        n,m,h,k = LI()
            
        rr.append(f(n,m,h,k))

      


print(main())