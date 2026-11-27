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

        self.E = e
        self.N = n

        n = self.N
        nl = list(range(n))
        d = [[inf] * n for _ in nl]
            d[i][i] = 0
            dk = d[k]
                    dk[b] = c
            di = d[i]
                    
                dj = d[j]
                        dj[k] = dj[i] + di[k]
         

        self.E = e
        self.N = N
        self.nl = list(range(N))

        r = 0
        e = self.E
        v = None

            v[c] = 1
                 
                    e[c].remove(i)
                    e[i].add(c)
                     
            

            v = [None] * self.N
                
            r += 1

         

    rr = []

        ma = [LI() for _ in range(m)]
        la = [LI() for _ in range(l)]
        e = collections.defaultdict(list)
            e[u].append((v,d))
            e[v].append((u,d))
        wf = WarshallFloyd(e,n)
        wd = wf.search()
        e2 = collections.defaultdict(set)
        [MASK]
        fl = Flow(e2,l*2+2)
        t = fl.max_flow(l*2,l*2+1)
           

        n,m,l = LI()
            
        rr.append(f(n,m,l))

     


print(main())