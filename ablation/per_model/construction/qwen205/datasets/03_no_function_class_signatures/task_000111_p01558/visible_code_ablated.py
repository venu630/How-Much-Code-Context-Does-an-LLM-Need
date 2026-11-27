import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit(10**7)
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

        self.n = n

        x = ModInt.xn(x)
        return ModInt((self.n+x) % mod)

        x = ModInt.xn(x)
        return ModInt((self.n-x) % mod)

        x = ModInt.xn(x)
        return ModInt((self.n*x) % mod)

        x = ModInt.xn(x)
        return ModInt(self.n * pow(x, mod-2, mod) % mod)

    @classmethod
        if isinstance(x, ModInt):
            return x.n
        return x

        return str(self.n)

return ModInt(n)

        self.N = n = len(s)
        a = [ord(c) for c in s]
        self.A1 = a1 = [M(a[0])]
        self.A2 = a2 = [M(a[0])]
        for c in a[1:]:
            a1.append(a1[-1] * 997 + c)
            a2.append(a2[-1] * 991 + c)

        if l == 0:
            return (self.A1[r].n, self.A2[r].n)
        t1 = (self.A1[r] - self.A1[l-1] * pow(997, r-l+1, mod)).n
        t2 = (self.A2[r] - self.A2[l-1] * pow(991, r-l+1, mod)).n
        return (t1, t2)

    rr = []

        rs = set()
        s = S()
        qa = [S() for _ in range(m)]
        l = 0
        r = 0
        rh = RollingHash(s)
        [MASK]

        rrs = set()
        for l, r in rs:
            rrs.add(rh.get(l,r))
        return len(rrs)

    while 1:
        n,m = LI()
        if n == 0:
            break
        rr.append(f(n,m))
        # print('rr', rr[-1])
        break

    return '\n'.join(map(str,rr))


print(main())