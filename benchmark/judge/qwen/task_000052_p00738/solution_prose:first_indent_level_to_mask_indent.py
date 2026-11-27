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
            # Check if segment intersects the rectangle (as a polygon)
            rect = [(minx, miny), (maxx, miny), (maxx, maxy), (minx, maxy)]
            for i in range(4):
                if kosa(s, e, rect[i], rect[(i+1)%4]):
                    return True
            # Check if segment is entirely inside the rectangle
            if minx <= s[0] <= maxx and miny <= s[1] <= maxy and minx <= e[0] <= maxx and miny <= e[1] <= maxy:
                return True
            return False
        
        # Check if any block is directly on the path (intersects the segment)
        for block in a:
            if intersects_block(sp, ep, block):
                return '0.0000'
        
        # For each block, compute the minimum radius that would allow the ball to pass
        # The ball must clear the block: the distance from the line segment to the block's top edges
        # The critical constraint is the minimum distance from the line segment to the block's top surface
        
        # For each block, consider the 4 vertical edges (top corners)
        # The ball must have radius <= distance from line segment to each top corner minus height
        # But also consider the distance to the block's top face (which is a rectangle at height h)
        
        # Actually, the minimal radius is constrained by:
        # 1. Distance from the line segment to the block's top edges (in 3D)
        # 2. The ball must not hit the top of the block
        
        # For a block with top rectangle at z=h, the ball (radius r) must satisfy:
        # distance_2d(line, point) >= r for all points on the top rectangle
        # and also the ball must not intersect the vertical sides
        
        # The minimal radius is the minimum over all constraints:
        # For each block, the minimal radius is the minimum distance from the line segment to the block's top surface (in 3D)
        # minus the height? No, the ball's bottom is on the ground, so the center is at height r.
        # The ball touches the top of the block when distance_2d(line, block) + r <= h + r? No.
        
        # Correct approach: The ball (radius r) has center at (x, y, r) when bottom is at (x, y, 0).
        # It collides with a block if the distance from center to any point in the block is < r.
        # The block occupies [minx, maxx] x [miny, maxy] x [0, h].
        # The minimal distance from the center line (the course line at height r) to the block must be >= r.
        
        # The minimal distance from the line segment (in 3D, at height 0) to the block's top face (at height h) is:
        # sqrt( (2D distance)^2 + h^2 ) but actually we need the minimal distance from the line segment to the block in 3D.
        
        # Actually, the minimal distance from the line segment (in 3D, z=0) to the block (z in [0,h]) is the same as the 2D distance from the segment to the rectangle, because the block extends vertically.
        # But the ball's center is at height r, so the distance from center to the top of the block (z=h) is sqrt(d^2 + (h - r)^2) where d is the 2D distance.
        # For no collision: sqrt(d^2 + (h - r)^2) >= r
        # => d^2 + (h - r)^2 >= r^2
        # => d^2 + h^2 - 2*h*r + r^2 >= r^2
        # => d^2 + h^2 >= 2*h*r
        # => r <= (d^2 + h^2) / (2*h)
        
        # So for each block, compute d = 2D distance from line segment to the rectangle (minx,miny,maxx,maxy)
        # Then r <= (d^2 + h^2) / (2*h)
        
        # Also, the ball must not hit the sides: but the above condition covers the top corner constraint.
        # Actually, the minimal distance from the line segment to the rectangle is the minimal distance to any point in the rectangle.
        
        # Compute 2D distance from segment (sp, ep) to rectangle
        def dist_seg_rect(s, e, rect):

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

