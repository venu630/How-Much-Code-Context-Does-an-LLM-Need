import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit()
inf = 10**20
eps = 1.0 / 10**13
mod = 10**9+7
dd = [(-1,0),(0,1),(1,0),(0,-1)]
ddn = [(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]

return [int(x) for x in sys.stdin.readline().split()]
return [int(x)-1 for x in sys.stdin.readline().split()]
return [float(x) for x in sys.stdin.readline().split()]
return sys.stdin.readline().split()
return int(sys.stdin.readline())
return float(sys.stdin.readline())
return input()
return print(s, flush=True)

          
          

          
          
                
        for i in range(n):
              
        for k,v in self.E.items():
              
            for b,c in v:
                if dk[b] > c:
                      
        for i in nl:
              
            for j in nl:
                if i == j:
                    continue
                  
                for k in nl:
                    if i != k and j != k and dj[k] > dj[i] + di[k]:
                            
        return d

          
          
          

          
          
          

              
            if c == t:
                return 1
            for i in e[c]:
                if v[i] is None and f(i):
                    e[c].remove(i)
                    e[i].add(c)
                    return 1
            return

        while True:
                
            if f(s) is None:
                break
              

        return r

      

              
              
          
        for u,v,d in ma:
            e[u].append((v,d))
            e[v].append((u,d))
          
          
          
        [MASK]
          
          
        return l - t

    while 1:
          
        if n == 0:
            break
        rr.append(f(n,m,l))

    return '\n'.join(map(str,rr))


print(main())