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

    x1,y1,_ = a1
    x2,y2,_ = a2
    x3,y3,_ = b1
    x4,y4,_ = b2

    tc = (x1-x2)*(y3-y1)+(y1-y2)*(x1-x3)
    td = (x1-x2)*(y4-y1)+(y1-y2)*(x1-x4)
    return tc*td < 0

    return _kosa(a1,a2,b1,b2) and _kosa(b1,b2,a1,a2)


    return math.sqrt((x1-x2)**2 + (y1-y2)**2)

    x1,y1,_ = p1
    x2,y2,_ = p2
    x3,y3,_ = p3

    ax = x2 - x1
    ay = y2 - y1
    bx = x3 - x1
    by = y3 - y1

    r = (ax*bx + ay*by) / (ax*ax+ay*ay)
        return distance(x1,y1, x3,y3)
        return distance(x2,y2, x3,y3)
    return distance(x1 + r*ax, y1 + r*ay, x3,y3)

    rr = []

        a = [S() for _ in range(n)]
        b = []
        [MASK]
        a = b
        n = len(b)
        d = [[0]*n for _ in range(n)]
            ai = a[i]
                    continue
                aj = a[j]
                        d[i][j] = k

        ii = [2**i for i in range(n)]
        q = collections.defaultdict(int)
            q[(ii[i], i)] = 0
            nq = collections.defaultdict(int)
                t = ii[i]
                        continue
                    key = (k[0] | t, i)
                    nv = v + d[k[1]][i]
                        nq[key] = nv
            q = nq
        fr = max(q.values())
        return sum(map(len, a)) - fr


        n = I()
            break
        rr.append(f(n))

    return '\n'.join(map(str, rr))



print(main())