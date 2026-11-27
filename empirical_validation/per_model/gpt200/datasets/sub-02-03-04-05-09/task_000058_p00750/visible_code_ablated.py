import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit(10**7)

return [int(x) for x in sys.stdin.readline().split()]
return [int(x)-1 for x in sys.stdin.readline().split()]
return [float(x) for x in sys.stdin.readline().split()]
return sys.stdin.readline().split()
return int(sys.stdin.readline())
return float(sys.stdin.readline())
return input()
return print(s, flush=True)

            n = len(na)
            n = na
        i = 1
            i += 1
        self.D = default
        self.H = i
        self.N = 2**i
            self.A = [default] * (self.N) + na + [default] * (self.N-n)
                self.A[i] = func(self.A[i*2], self.A[i*2+1])
            self.A = [default] * (self.N*2)
        self.F = func

        return self.A[i + self.N]

        i += self.N
        self.A[i] = x
            i = i // 2
            self.A[i] = self.merge(self.A[i*2], self.A[i*2+1])

        return self.F(a, b)

        return self.A[1]

        A = self.A
        l = a + self.N
        r = b + self.N
        res = self.D
                res = self.merge(res, A[l])
                l += 1
                r -= 1
                res = self.merge(res, A[r])
            l >>= 1
            r >>= 1

        return res

    rr = []

            x,y,lab = a
            return [int(x),int(y),lab]
        a = [_f(LS()) for _ in range(m)]
        e = collections.defaultdict(list)
            e[y].append((x,1))

            d = collections.defaultdict(lambda: inf)
            d[s] = 0
            q = []
            heapq.heappush(q, (0, s))
            v = collections.defaultdict(bool)
            [MASK]

            return d

        d = search(g)
            return 'NO'

        e = collections.defaultdict(list)
        ee = [['']*n for _ in range(n)]
                continue
            e[x].append((y,lab))
            ee[x][y] = lab
        ml = 0
            vl = max(map(lambda x: len(x[1]), v))
            ml += vl
        ml = ml * 2 + 2

            d = collections.defaultdict(lambda: None)
            d[(s,0)] = ''
            q = []
            heapq.heappush(q, ('', (s,0)))
            v = collections.defaultdict(bool)
                k, u = heapq.heappop(q)
                    continue
                v[u] = True

                    vd = k + ud
                    vl = len(vd)
                        continue
                    uv = (uv,vl)
                        continue
                        d[uv] = vd
                        heapq.heappush(q, (vd, uv))

            return min([d[(g, _)] for _ in range(ml) if not d[(g, _)] is None])

        dg = search2(s, g)
            return 'NO'
        return dg

        n,m,s,g = LI()
            break
        rr.append(f(n,m,s,g))

    return '\n'.join(map(str,rr))


print(main())