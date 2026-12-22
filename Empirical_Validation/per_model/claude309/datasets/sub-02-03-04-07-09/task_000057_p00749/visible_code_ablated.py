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

    mm = -1
    while ma > mi + eps:
        mm = (ma+mi) / 2.0
            mi = mm + eps
            ma = mm
           
     

    rr = []

        a = [['.'] * (w+2)] + [['.'] + [c for c in S()] + ['.'] for _ in range(h)] + [['.'] * (w+2)]
        sf = [[None]*(w+2) for _ in range(h+1)] + [[0] * (w+2)]
        bs = []
        bi = 0
        for i in range(1,h+1):
            for j in range(1,w+1):
                    
                bi += 1
                c = a[i][j]
                q = []
                q.append((i,j))
                sf[i][j] = bi
                qt = 0
                [MASK]
                bs.append(q)

            l = inf
            r = -inf
            bt = set()
            tt = set()
            bi = bs[i-1]
            wd = collections.defaultdict(int)
            for si,sj in bi:
                wd[sj] += 1
                c = sf[si+1][sj]
                    bt.add(c)
                        l = sj
                        r = sj
                c = sf[si-1][sj]
                    tt.add(c)
                
            for ti in tt:
                td = _f(ti)
                    
                for k in td.keys():
                    wd[k] += td[k]
                w = 0
                for k in wd.keys():
                    w += (k-j) * wd[k]
                   

            w = bsa(__f, 0, 11) + 0.5
                
             

        bti = -1
        for j in range(1,w+1):
                bti = sf[-2][j]
        r = _f(bti)
             
         

    while 1:
        n,m = LI()
            
        rr.append(f(n,m))

     


print(main())