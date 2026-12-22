import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,copy,functools
import time,random

sys.setrecursionlimit(10**7)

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
             

        s -= 1
        t -= 1
        p = LI()
        aa = [LI() for _ in range(n)]

        e = collections.defaultdict(list)
        for i in range(n):
            ai = aa[i]
            for j in range(n):
                    
                e[i].append((j, ai[j]))

            d = collections.defaultdict(lambda: inf)
            d[s] = 0
            q = []
            heapq.heappush(q, (0, s))
            v = collections.defaultdict(bool)
            while len(q):
                k, u = heapq.heappop(q)
                    
                v[u] = True

                for uv, ud in e[u]:
                        
                    vd = k + ud
                        d[uv] = vd
                        heapq.heappush(q, (vd, uv))

             

        d = search(t)
             

        A = [[0]*n for _ in range(n)]
        b = [0] * n
        for i in range(n):
                A[i][i] = 1
                b[i] = 0
                

            mv = 0
            mk = 0
            di = d[i]
            ai = aa[i]
            for j in range(n):
                    
                mv += 1
                mk += ai[j]
                A[i][j] = -1

            A[i][i] = mv
            b[i] = mk

        r = gauss_jordan(A, b)
             

         

    rr = []
    while True:
        r = f()
            
        rr.append(r)

      

print(main())
