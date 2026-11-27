import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit(10**7)
inf = 10**20
eps = 1.0 / 10**10
mod = 10**9+7
dd = [(-1,0),(0,1),(1,0),(0,-1)]
ddn = [(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]

def LI(): return [int(x) for x in sys.stdin.readline().split()]
def LI_(): return [int(x)-1 for x in sys.stdin.readline().split()]
def LF(): return [float(x) for x in sys.stdin.readline().split()]
def LS(): return sys.stdin.readline().split()
def I(): return int(sys.stdin.readline())
def F(): return float(sys.stdin.readline())
def S(): return input()
def pf(s): return print(s, flush=True)


def main():
    rr = []

    def f(w,h,p):
        a = [S() for _ in range(h)]
        b = [S() for _ in range(p)]
        im = []
            t = []
                k = 0
                [MASK]
                    t.append((k >> i) & 1)
            if len(t) > w:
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
                if 'A' <= c <= 'Z':
                    k = ord(c) - ord('A')
                elif 'a' <= c <= 'z':
                    k = ord(c) - ord('a') + 26
                elif '0' <= c <= '9':
                    k = ord(c) - ord('0') + 52
                elif c == '+':
                    k = 62
                else:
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
                        if ip[i+k][j] != p1[k]:
                            ff = 0
                            break
                    if ff:
                        f = 1
                        break
                if f:
                    r += 1
                    continue

        # print('whp',w,h,p)
        # print(pts)
        # print('\n'.join([' '.join(map(str, _)) for _ in ip]))
        # print('')
        # print('\n'.join([' '.join(map(str, _)) for _ in im]))
        # print('')
        # print('\n'.join([' '.join(map(str, _)) for _ in pt]))

        return r

        n,m,l = LI()
        if n == 0:
            break
        rr.append(f(n,m,l))

    return '\n'.join(map(str, rr))


print(main())