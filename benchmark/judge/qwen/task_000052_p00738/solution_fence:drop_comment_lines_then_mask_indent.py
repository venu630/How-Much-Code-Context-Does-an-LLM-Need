import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit(10**7)
inf = 10**20
eps = 1.0 / 10**13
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

def _kosa(a1, a2, b1, b2):
    x1,y1 = a1
    x2,y2 = a2
    x3,y3 = b1
    x4,y4 = b2

    tc = (x1-x2)*(y3-y1)+(y1-y2)*(x1-x3)
    td = (x1-x2)*(y4-y1)+(y1-y2)*(x1-x4)
    return tc*td < 0

def kosa(a1, a2, b1, b2):
    return _kosa(a1,a2,b1,b2) and _kosa(b1,b2,a1,a2)

def ky(p1, p2):
    return pow(pow(p1[0]-p2[0], 2) + pow(p1[1]-p2[1], 2), 0.5)

def distance3(p1, p2, p3):
    x1,y1 = p1
    x2,y2 = p2
    x3,y3 = p3

    ax = x2 - x1
    ay = y2 - y1
    bx = x3 - x1
    by = y3 - y1

    r = (ax*bx + ay*by) / (ax*ax + ay*ay)
    if r <= 0:
        return ky(p1, p3)
    if r >= 1:
        return ky(p2, p3)
    pt = (x1 + r*ax, y1 + r*ay, 0)
    return ky(pt, p3)


def main():
    rr = []

    def f(n):
        sx,sy,ex,ey = LI()
        sp = (sx,sy)
        ep = (ex,ey)
        a = [LI() for _ in range(n)]
        td = collections.defaultdict(lambda: inf)
        def intersects_block(s, e, block):
            minx, miny, maxx, maxy, h = block
            rect = [(minx, miny), (maxx, miny), (maxx, maxy), (minx, maxy)]
            for i in range(4):
                if kosa(s, e, rect[i], rect[(i+1)%4]):
                    return True
            if minx <= s[0] <= maxx and miny <= s[1] <= maxy and minx <= e[0] <= maxx and miny <= e[1] <= maxy:
                return True
            return False

        for block in a:
            if intersects_block(sp, ep, block):
                return '0.0000'











        def dist_seg_rect(s, e, rect):
            minx, miny, maxx, maxy = rect
            if intersects_block(s, e, [minx, miny, maxx, maxy, 0]):  # h doesn't matter for 2D
                return 0.0


            edges = [
                ((minx, miny), (maxx, miny)),
                ((maxx, miny), (maxx, maxy)),
                ((maxx, maxy), (minx, maxy)),
                ((minx, maxy), (minx, miny))
            ]

            d = inf
            for edge in edges:

                x1,y1 = s
                x2,y2 = e
                x3,y3 = edge[0]
                x4,y4 = edge[1]

                dx1 = x2 - x1
                dy1 = y2 - y1
                dx2 = x3 - x1
                dy2 = y3 - y1
                dx3 = x4 - x3
                dy3 = y4 - y3


                a = dx1*dx1 + dy1*dy1
                b = dx1*dx3 + dy1*dy3
                c = dx3*dx3 + dy3*dy3
                d_val = dx1*dx2 + dy1*dy2
                e_val = dx3*dx2 + dy3*dy2

                denom = a*c - b*b
                if denom != 0:
                    t = (b*e_val - c*d_val) / denom
                    u = (a*e_val - b*d_val) / denom
                else:
                    t = 0.0
                    u = 0.0

                t = max(0.0, min(1.0, t))
                u = max(0.0, min(1.0, u))

                px = x1 + t*dx1
                py = y1 + t*dy1
                qx = x3 + u*dx3
                qy = y3 + u*dy3

                dist = math.sqrt((px-qx)**2 + (py-qy)**2)
                d = min(d, dist)

            return d

        r = 1000
        for h,k in td.items():
            if k < h:
                if r > k:
                    r = k
                continue
            tr = 1.0 * (h**2 + k**2) / h / 2
            if r > tr:
                r = tr

        return '{:0.4f}'.format(r)

    while 1:
        n = I()
        if n == 0:
            break
        rr.append(f(n))
        # print('rr', rr[-1])

    return '\n'.join(map(str,rr))


print(main())

