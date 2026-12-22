import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit(10**7)
inf = 10**20
eps = 1.0 / 10**13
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

eps = 1e-4
    mm = -1
    while ma > mi + eps:
        mm = (ma+mi) / 2.0
        if f(mm):
            mi = mm + eps
        else:
            ma = mm
    if f(mm):
           
     

    rr = []

        a = [['.'] * (w+2)] + [['.'] + [c for c in S()] + ['.'] for _ in range(h)] + [['.'] * (w+2)]
        sf = [[None]*(w+2) for _ in range(h+1)] + [[0] * (w+2)]
        bs = []
        bi = 0
        for i in range(1,h+1):
            for j in range(1,w+1):
                if sf[i][j] or a[i][j] == '.':
                    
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
                if not c is None and c != i:
                    bt.add(c)
                    if l > sj:
                        l = sj
                    if r < sj:
                        r = sj
                c = sf[si-1][sj]
                if not c is None and c != i:
                    tt.add(c)
            if len(bt) != 1:
                
            for ti in tt:
                td = _f(ti)
                if td is None:
                    
                for k in td.keys():
                    wd[k] += td[k]
                w = 0
                for k in wd.keys():
                    w += (k-j) * wd[k]
                   

            w = bsa(__f, 0, 11) + 0.5
            if w < l + eps*10 or w > r + 1 - eps*10:
                
             

        bti = -1
        for j in range(1,w+1):
            if sf[-2][j]:
                bti = sf[-2][j]
        r = _f(bti)
        if r is None:
             
         

    while 1:
        n,m = LI()
        if n == 0 and m == 0:
            
        rr.append(f(n,m))

     


print(main())