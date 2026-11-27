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


    rr = []

        ss = [S() for _ in range(n)]
        cs = set()
        nz = set()
            cs |= set([c for c in s])
                nz.add(s[0])
        l = len(cs)
        ci = {}
        cw = [0] * l
                nz.add(i)
            ci[c] = i
            w = 1
                cw[ci[c]] += w
                w *= 10
        w = 1
            cw[ci[c]] -= w
            w *= 10
        r = 0
        al = l // 2
        bl = l - al
        cwa = cw[:al]
        cwb = cw[al:]
            ad = collections.defaultdict(int)
            bd = collections.defaultdict(int)
                tw = 0
                    tw += cwa[i] * a[i]
                ad[tw] += 1
            _b = [_ for _ in range(1, 10) if _ not in _a]
                tw = 0
                    tw += cwb[i] * b[i]
                bd[tw] += 1
            aa = sorted(ad.items())
            ba = sorted(bd.items(), reverse=True)
            aal = len(aa)
            bal = len(ba)
            ai = bi = 0
            [MASK]
        zl = [_ for _ in range(l) if _ not in nz][::-1]
        al = l - len(zl)
        bl = l - al
            cws = [cw[i+1] - cw[i] for i in range(l-1)]
                tw = 0
                    tw += cw[i] * a[i]
                zz = l - 1
                        zz -= 1
                        tw += cws[zz] * a[zz]
                        r += 1
            cwa = cw[:al]
            cwb = cw[al:]
            zl = [_ - al for _ in zl]
                ad = collections.defaultdict(int)
                bd = collections.defaultdict(int)
                    tw = 0
                        tw += cwa[i] * a[i]
                    ad[tw] += 1
                _b = [_ for _ in range(1, 10) if _ not in _a]
                cws = [cwb[i+1] - cwb[i] for i in range(bl-1)]
                    tw = 0
                        tw += cwb[i] * b[i]
                    zz = bl - 1
                            zz -= 1
                            tw += cws[zz] * b[zz]
                        bd[tw] += 1
                aa = sorted(ad.items())
                ba = sorted(bd.items(), reverse=True)
                aal = len(aa)
                bal = len(ba)
                ai = bi = 0
                    t = aa[ai][0] + ba[bi][0]
                        r += aa[ai][1] * ba[bi][1]
                        ai += 1
                        bi += 1
                        ai += 1
                        bi += 1
        return r

        n = I()
            break
        rr.append(f(n))

    return '\n'.join(map(str, rr))



print(main())