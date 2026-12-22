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

        e = collections.defaultdict(list)
            a,b,c,h,r = LI()
            e[a].append((b,c,h,r))
            e[b].append((a,c,h,r))
        ss,tt = LI()
        p = I()
        ps = []
        ii = [2**i for i in range(kk+1)]
            t = LI()
            d = t[1]
            ks = 0
                ks += ii[i]
            ps.append((ks,d))
        pd = collections.defaultdict(lambda: inf)
        pd[0] = 0
                ns = ks | ts
                nd = td + d
                    pd[ns] = nd
        r = inf
            ks = set()
                continue
                    ks.add(i)

                d = collections.defaultdict(lambda: inf)
                d[(ss,0)] = 0
                q = []
                heapq.heappush(q, (0, (ss,0)))
                v = collections.defaultdict(bool)
                [MASK]

                return inf

            tr = search()
                r = tr + td
                break

            return -1

        return r

        n,m,h,k = LI()
            break
        rr.append(f(n,m,h,k))

    return '\n'.join(map(str, rr))


print(main())