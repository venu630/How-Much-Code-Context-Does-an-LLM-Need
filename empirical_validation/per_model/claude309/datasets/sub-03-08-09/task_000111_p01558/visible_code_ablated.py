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

          

          
        return ModInt((self.n+x) % mod)

          
        return ModInt((self.n-x) % mod)

          
        return ModInt((self.n*x) % mod)

          
        return ModInt(self.n * pow(x, mod-2, mod) % mod)

    @classmethod
        if isinstance(x, ModInt):
            return x.n
        return x

        return str(self.n)

return ModInt(n)

            
              
            
            
        for c in a[1:]:
            a1.append(    )
            a2.append(    )

        if l == 0:
            return (self.A1[r].n, self.A2[r].n)
                
                
        return (t1, t2)

      

          
          
              
          
          
          
        [MASK]

          
        for l, r in rs:
            rrs.add(rh.get(l,r))
        return len(rrs)

    while 1:
          
        if n == 0:
            break
        rr.append(f(n,m))
        break

    return '\n'.join(map(str,rr))


print(main())