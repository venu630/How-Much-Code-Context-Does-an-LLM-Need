import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,copy,functools
import time,random

sys.setrecursionlimit(10**7)
inf = 10**20
eps = 1.0 / 10**10
mod = 10**9+7
mod2 = 998244353
dd = [(-1,0),(0,1),(1,0),(0,-1)]
ddn = [(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]

  sys.stdin.readline()
      sys.stdin.readlines()
     sys.stdin.readline()
     sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
 sys.stdin.readline()
 input()
 print(s, flush=True)
 print(str(s), file=sys.stderr)
  
      


    n = len(A)
    B = [A[i][:] for i in range(n)]
    for i in range(n):
        B[i].append(b[i])

    [MASK]

        

        n,s,t = LI()
        if n < 1:
             

        s -= 1
        t -= 1
        p = LI()
        aa = [LI() for _ in range(n)]

        e = collections.defaultdict(list)
        for i in range(n):
            ai = aa[i]
            for j in range(n):
                if ai[j] == 0:
                    
                e[i].append((j, ai[j]))

            d = collections.defaultdict(lambda: inf)
            d[s] = 0
            q = []
            heapq.heappush(q, (0, s))
            v = collections.defaultdict(bool)
            while len(q):
                k, u = heapq.heappop(q)
                if v[u]:
                    
                v[u] = True

                for uv, ud in e[u]:
                    if v[uv]:
                        
                    vd = k + ud
                    if d[uv] > vd:
                        d[uv] = vd
                        heapq.heappush(q, (vd, uv))

             

        d = search(t)
        if d[s] == inf:
             

        A = [[0]*n for _ in range(n)]
        b = [0] * n
        for i in range(n):
            if i == t or d[i] == inf:
                A[i][i] = 1
                b[i] = 0
                

            mv = 0
            mk = 0
            di = d[i]
            ai = aa[i]
            for j in range(n):
                if ai[j] < 1 or (p[i] == 1 and d[j] + ai[j] != di):
                    
                mv += 1
                mk += ai[j]
                A[i][j] = -1

            A[i][i] = mv
            b[i] = mk

        r = gauss_jordan(A, b)
        if r is None:
             

         

    rr = []
    while True:
        r = f()
        if r is None:
            
        rr.append(r)

      

print(main())
