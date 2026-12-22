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

        w,h = LI()
            break
        print(w,h)
        la = ["#" * (w+2)]
        ra = ["#" * (w+2)]
            l,r = LS()
            la.append("#{}#".format(l))
            ra.append("#{}#".format(r))
        la.append("#" * (w+2))
        ra.append("#" * (w+2))
        ls = None
        rs = None
        lp = None
        rp = None
        [MASK]
        lla = []
        rra = []
            tl = []
            tr = []
                    tl.append(None)
                    tl.append(1)
                    tr.append(None)
                    tr.append(1)
            lla.append(tl)
            rra.append(tr)


            q = []
            q.append(s)
            v = set()
            v.add(s)
            qi = 0
                u = q[qi]
                qi += 1

                    li = u[0][0]
                    lj = u[0][1]
                        li += di
                        lj += dj
                    ri = u[1][0]
                    rj = u[1][1]
                        ri += di
                        rj -= dj

                    uv = ((li,lj), (ri,rj))
                        continue
                    v.add(uv)
                        return True
                        continue
                        continue

                    q.append(uv)

            return False

            rr.append('Yes')
            rr.append('No')


    return '\n'.join(map(str,rr))


print(main())