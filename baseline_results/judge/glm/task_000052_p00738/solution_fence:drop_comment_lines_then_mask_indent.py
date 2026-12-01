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
        blocks = []
        for i in range(n):
            minx, miny, maxx, maxy, h = a[i]
            blocks.append((minx, miny, maxx, maxy, h))

        for minx, miny, maxx, maxy, h in blocks:
            if (minx <= sx <= maxx and miny <= sy <= maxy) or \
               (minx <= ex <= maxx and miny <= ey <= maxy) or \
               (kosa((sx, sy), (ex, ey), (minx, miny), (maxx, miny)) or \
                kosa((sx, sy), (ex, ey), (maxx, miny), (maxx, maxy)) or \
                kosa((sx, sy), (ex, ey), (maxx, maxy), (minx, maxy)) or \
                kosa((sx, sy), (ex, ey), (minx, maxy), (minx, miny))):
                return '0.0000'

        dx = ex - sx
        dy = ey - sy
        if dx == 0 and dy == 0:
            return '0.0000' # start and end are the same

        course_len = math.sqrt(dx*dx + dy*dy)
        ux = dx / course_len
        uy = dy / course_len
        px = -uy
        py = ux













        constraints = []
        for minx, miny, maxx, maxy, h in blocks:
            corners = [(minx, miny), (maxx, miny), (maxx, maxy), (minx, maxy)]
            min_dist = inf
            for corner in corners:
                dist = distance3(sp, ep, corner)
                if dist < min_dist:
                    min_dist = dist
            if min_dist < eps: # if the line segment intersects the block's footprint
                return '0.0000'
            constraints.append(min_dist)
            constraints.append((min_dist*min_dist + h*h) / (2*h))

        if not constraints:
            return '1000.0000'

        r = min(constraints)
        return '{:.13f}'.format(r)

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

