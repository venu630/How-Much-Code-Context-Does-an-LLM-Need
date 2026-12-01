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

        # Check if any block is on the course line
        for minx, miny, maxx, maxy, h in blocks:
            # Check if the block's bottom rectangle intersects the line segment from sp to ep
            # This is a simplified check. A more robust check would involve line-rectangle intersection.
            # However, the problem states that if there are any blocks on the course line, the radius is 0.
            # We can interpret "on the course line" as the line segment from sp to ep intersecting the block's footprint.
            if (minx <= sx <= maxx and miny <= sy <= maxy) or \
               (minx <= ex <= maxx and miny <= ey <= maxy) or \
               (kosa((sx, sy), (ex, ey), (minx, miny), (maxx, miny)) or \
                kosa((sx, sy), (ex, ey), (maxx, miny), (maxx, maxy)) or \
                kosa((sx, sy), (ex, ey), (maxx, maxy), (minx, maxy)) or \
                kosa((sx, sy), (ex, ey), (minx, maxy), (minx, miny))):
                return '0.0000'

        # The course is a line segment from sp to ep.
        # The ball's center moves along a line parallel to the course, offset by the radius.
        # The ball's path is a line segment from (sx+r, sy+r) to (ex+r, ey+r) if the course is y=x.
        # Actually, the offset is perpendicular to the course.
        # The direction of the course is (dx, dy) = (ex-sx, ey-sy)
        # The perpendicular direction is (-dy, dx) or (dy, -dx). We need to normalize it.
        dx = ex - sx
        dy = ey - sy
        if dx == 0 and dy == 0:
            return '0.0000' # start and end are the same

        # The length of the course
        course_len = math.sqrt(dx*dx + dy*dy)
        # The unit vector in the direction of the course
        ux = dx / course_len
        uy = dy / course_len
        # The unit vector perpendicular to the course (two possibilities, we'll use one)
        # The ball can be on either side of the line, but the constraints will be the same.
        px = -uy
        py = ux

        # The center of the ball moves along a line parallel to the course.
        # The path of the center is a line segment from (sx + r*px, sy + r*py) to (ex + r*px, ey + r*py).
        # We need to find the maximum r such that this path does not intersect any block.

        # For each block, we can find the minimum distance from the block to the center's path.
        # The maximum possible radius is limited by the block that is closest to the path.

        # The distance from a point to a line segment.
        # The line segment is from sp to ep.
        # The point is a corner of a block.
        # The distance from the center's path to a block corner is d.
        # The ball's radius r must satisfy r <= d.
        # Also, the ball must clear the top of the block. The distance from the center's path to the block's top surface is d_top.
        # The ball's radius r must satisfy r^2 <= d_top^2 + h^2.
        # So, r <= sqrt(d_top^2 + h^2).

        # We can iterate over all corners of all blocks and compute these distances.
        # The maximum possible radius is the minimum of all these constraints.

        # Let's collect all candidate constraints.
        # The constraints are:
        # 1. The distance from the center's path to a block corner must be >= r.
        # 2. The distance from the center's path to the block's top surface must be >= sqrt(r^2 - h^2).
        #    This can be rewritten as r^2 - h^2 <= d_top^2, or r^2 <= d_top^2 + h^2.
        #    So, r <= sqrt(d_top^2 + h^2).

        # The center's path is the line segment from (sx, sy) to (ex, ey) offset by r in the perpendicular direction.
        # The distance from a point (x, y) to the center's path is the distance from (x, y) to the line segment from (sx, sy) to (ex, ey).
        # This is because the offset is the same for the entire path.

        # So, for each block, we can compute the minimum distance from its footprint to the course line.
        # This distance is the minimum distance from any of its four corners to the line segment.
        # Let's call this d_min.
        # The radius r must be <= d_min.

        # Also, for each block, we can compute the minimum distance from its top surface to the course line.
        # The top surface is a rectangle at height h.
        # The distance from a point (x, y, h) to the center's path (which is at height r) is the distance from (x, y) to the course line in the 2D plane.
        # Let's call this d_top.
        # The ball's center is at height r. The block's top surface is at height h.
        # The horizontal distance between the center's path and the block's top surface is d_top.
        # The vertical distance is |r - h|.
        # The actual distance between the center and the block's top surface is sqrt(d_top^2 + (r-h)^2).
        # This distance must be >= r.
        # So, sqrt(d_top^2 + (r-h)^2) >= r
        # d_top^2 + (r-h)^2 >= r^2
        # d_top^2 + r^2 - 2*r*h + h^2 >= r^2
        # d_top^2 - 2*r*h + h^2 >= 0
        # 2*r*h <= d_top^2 + h^2
        # r <= (d_top^2 + h^2) / (2*h)

        # So, for each block, we have two constraints:
        # r <= d_min (from the footprint)
        # r <= (d_top^2 + h^2) / (2*h) (from the top surface)

        # We need to find the maximum r that satisfies all constraints for all blocks.

        # Let's compute d_min and d_top for each block.
        # d_min is the minimum distance from any of the block's four corners to the line segment.
        # d_top is the minimum distance from any of the block's four corners to the line segment.
        # Actually, d_min and d_top are the same for a given block, because they are both the minimum distance from the corners to the line segment.
        # So, for each block, we have:
        # r <= d_min
        # r <= (d_min^2 + h^2) / (2*h)

        # The maximum possible r is the minimum of all these values.

        # Let's collect all these constraints.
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

