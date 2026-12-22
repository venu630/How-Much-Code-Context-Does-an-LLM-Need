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

        self.EE = collections.defaultdict(set)
            self.EE[i] |= e[i]
        self.E = e
        self.N = N
        self.nl = list(range(N))
        self.R = 0

        e = self.E
        v = None

            v[c] = 1
                 
                        e[c].remove(i)
                        e[i].add(c)
                     
            

            v = [None] * self.N
                
            self.R += 1

         

        self.E[u].add(v)
        self.E[v].add(u)
        self.EE[u].add(v)
        self.EE[v].add(u)
          

        e = self.E
        vv = [None] * self.N
            vv[c] = 1
                 
                        e[c].remove(i)
                        e[i].add(c)
                     
            
            

        uu = self.del_path_s(u, s)
        tt = self.del_path_s(t, v)
        self.R -= 1

        e = self.E
        ee = self.EE
        v = [None] * self.N
                
            v[c] = 1
                 
                    
                    e[i].add(c)
                     
            
         

        e = self.E
        ee = self.EE
        ee[u].remove(v)
        ee[v].remove(u)
        [MASK]
          


    rr = []

        ft = [LI() for _ in range(e)]
        mab = [LI() for _ in range(q)]
        e = collections.defaultdict(set)
            e[fi].add(ti)
            e[ti].add(fi)
        fl = Flow(e, n+1)
        r = []
                r.append(fl.max_flow_add(1,n,a,b))
                r.append(fl.max_flow_del(1,n,a,b))
         

        n,m,l = LI()
            
        rr.extend(f(n,m,l))
        

      


print(main())