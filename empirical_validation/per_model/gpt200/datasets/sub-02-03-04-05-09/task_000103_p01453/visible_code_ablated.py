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

    st = time.time()
    mm = -1
    mi = fractions.Fraction(mi, 1)
    ma = fractions.Fraction(ma, 1)
    [MASK]
        return mm + eps
    return mm

    rr = []

        a = [S() for _ in range(h)]
        si = sj = -1
                    si = i
                    sj = j
                    break

            d = collections.defaultdict(lambda: inf)
            q = []
                        d[(i,j)] = 0
                        heapq.heappush(q, (0, (i,j)))

            v = collections.defaultdict(bool)
                k, u = heapq.heappop(q)
                    continue
                v[u] = True

                    ni = u[0] + di
                    nj = u[1] + dj
                        continue
                    uv = (ni,nj)
                        continue
                    vd = k + 1
                        d[uv] = vd
                        heapq.heappush(q, (vd, uv))

            return d

        gd = search('g')
        wd = search('*')

        cgs = []
        cws = []
                    continue
                    cgs.append((i,j))
                    cws.append((i,j))
        cc = len(cgs) + len(cws)
        cgc = len(cgs)
        cgw = sum([wd[(i,j)] for i,j in cgs])

        sgw = [(inf,0,0)]
            gt = gd[(i,j)]
            wt = wd[(i,j)]
            sgw.append((gt-wt, wt, gt))
        sgw.sort()
        ls = len(sgw) - 1

            s = cgw
            si = bisect.bisect_left(sgw,(t,0,0))
            tc = cgc
            s2 = cgw
            tc2 = tc + ls - si
                s2 += sgw[i][2]
                s2 += sgw[i][1]



            av = (s2 + t*tc2) / cc
            return t < av

        k = bs(ff, 0, 10**10)
        gt = gd[(si,sj)]
        wt = wd[(si,sj)]
        r = gt
            r = wt + k

        return '{:0.10f}'.format(float(r))

        n,m = LI()
            break
        rr.append(f(n,m))
        break

    return '\n'.join(map(str, rr))


print(main())