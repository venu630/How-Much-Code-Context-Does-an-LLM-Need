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

        a = [S() for _ in range(h)]
        b = [S() for _ in range(p)]
        im = []
            t = []
                k = 0
                [MASK]
                    t.append((k >> i) & 1)
                t[-6:] = t[len(t)-6+len(t)-w:]
            im.append(t)

        ip = []
            t = []
                u = 0
                    u = u * 2 + im[i][k]
                t.append(u)
            ip.append(t)

        pt = []
            t = []
                k = 0
                    k = ord(c) - ord('A')
                    k = ord(c) - ord('a') + 26
                    k = ord(c) - ord('0') + 52
                    k = 62
                    k = 63
                    t.append((k >> i) & 1)
            pt.append(t[:p])
        pt2 = [[pt[j][i] for j in range(p)] for i in range(p)]

        pts = set()
        pp = [(0,p,1),(p-1,-1,-1)]
            i1,i2,i3 = pp[k % 2]
            j1,j2,j3 = pp[k//2%2]
            u = []
            u2 = []
                t = 0
                t2 = 0
                    t = t * 2 + pt[i][j]
                    t2 = t2 * 2 + pt2[i][j]
                u.append(t)
                u2.append(t2)
            pts.add(tuple(u))
            pts.add(tuple(u2))

        r = 0
                f = 0
                    ff = 1
                            ff = 0
                            break
                        f = 1
                        break
                    r += 1
                    continue


        return r

        n,m,l = LI()
            break
        rr.append(f(n,m,l))

    return '\n'.join(map(str, rr))


print(main())