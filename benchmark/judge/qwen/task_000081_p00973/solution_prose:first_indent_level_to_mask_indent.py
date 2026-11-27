#!/usr/bin/python3

from decimal import Decimal
from fractions import Fraction
import math
import os
import sys


def main():
    N = read_int()
    A = [Vec(*read_ints()) for _ in range(N)]
    print(*solve(N, A), sep='\n')


def solve(N, Points):
    if DEBUG:
        dprint('polygon({!r}, fill=False)'.format([(v.x, v.y) for v in Points]))

    total_area_2 = 0
    for i in range(1, N - 1):
        a = Points[i] - Points[0]
        b = Points[i + 1] - Points[i]
        total_area_2 += a.cross(b)

    total_area_4 = 0
    bi = -1
    total_area_4 = 0
    bi = -1
    for i in range(N):
        # Find the first vertex such that the area from vertex 0 to i is at least half of total area
        if i == 0:
            continue
        # Compute area of polygon from vertex 0 to i (using triangle fan from vertex 0)
        area_2 = 0
        for j in range(1, i):
            a = Points[j] - Points[0]
            b = Points[j + 1] - Points[j]
            area_2 += a.cross(b)
        # Add the triangle from Points[0], Points[i], Points[0] (but this is zero, so skip)
        # Actually, we need area of polygon [0, 1, ..., i]
        # Recompute properly:
        area_2 = 0
        for j in range(1, i):
            area_2 += (Points[j] - Points[0]).cross(Points[j + 1] - Points[j])
        # The area of triangle (0, i, i+1) is not included yet, but we want area up to vertex i
        # Actually, area of polygon [0,1,...,i] = sum_{j=1}^{i-1} (P_j - P_0) × (P_{j+1} - P_j)
        # But this is not standard. Let's use standard shoelace for polygon [0..i]
        area_2 = 0
        for j in range(i + 1):
            area_2 += Points[j].cross(Points[(j + 1) % (i + 1)])
        # But since we only have points 0..i, and it's not closed, better to compute:
        # area_2 = sum_{j=0}^{i-1} (P_j × P_{j+1}) + (P_i × P_0)
        area_2 = 0
        for j in range(i):
            area_2 += Points[j].cross(Points[j + 1])
        area_2 += Points[i].cross(Points[0])
        
        if area_2 * 2 >= total_area_2:
            bi = i
            # Compute the exact fraction along edge [bi-1, bi] where area becomes half
            # But for now, just set bi and break
            break
    
    if bi == -1:
        bi = N - 1
    
    # Now compute the exact bk for the starting position
    # We need the area from vertex 0 to the cut point on edge [bi-1, bi] to be exactly half
    # Let bk be the fraction along edge from Points[bi-1] to Points[bi]
    # Area from vertex 0 to a point on edge [bi-1, bi] = area of polygon [0,1,...,bi-1] + area of triangle (0, bi-1, point)
    # But better: area of polygon [0,1,...,bi-1, point] = half_total_area
    
    # Compute area of polygon [0,1,...,bi-1]
    area_2_partial = 0
    for j in range(bi):
        area_2_partial += Points[j].cross(Points[j + 1])
    area_2_partial += Points[bi - 1].cross(Points[0])
    
    # The remaining area needed: half_total_area - area_2_partial
    # This must come from triangle (0, bi-1, point) where point = Points[bi-1] + bk * (Points[bi] - Points[bi-1])
    # Area of triangle (0, bi-1, point) = (Points[bi-1] - Points[0]) × (point - Points[0]) / 2
    # But we're using 2*area, so:
    # needed = total_area_2 // 2 - area_2_partial
    needed = total_area_2 // 2 - area_2_partial
    
    # Vector from Points[bi-1] to Points[bi]
    edge_vec = Points[bi] - Points[bi - 1]
    # Vector from Points[0] to Points[bi-1]
    v0_to_bi1 = Points[bi - 1] - Points[0]
    # Vector from Points[0] to point = v0_to_bi1 + bk * edge_vec
    # Cross product: v0_to_bi1 × (v0_to_bi1 + bk * edge_vec) = v0_to_bi1 × (bk * edge_vec) = bk * (v0_to_bi1 × edge_vec)
    cross_val = v0_to_bi1.cross(edge_vec)
    if cross_val != 0:
        bk = Fraction(needed, cross_val)
    else:
        bk = 0
    
    # Adjust bi to be the edge index: we'll use bi as the vertex index, and bk as the fraction along edge [bi-1, bi]
    # But in the code, bi is used as the vertex index, and bk is the fraction along edge from Points[bi-1] to Points[bi]
    # So we need to set bi to the vertex after the edge, i.e., if we're on edge (i-1, i), then bi = i
    # So current setup is correct: bi is the "head" vertex of the edge
    
    # However, the code later uses Points[bi] and Points[(bi+1)%N], so we need to adjust:
    # Actually, in the main loop, bi is used as the vertex index for the "b" side, and bk is the fraction along edge [bi-1, bi]
    # So we need to set bi to the vertex that is the end of the edge, and bk is the fraction along that edge from start to end.
    # So if we found that the half-area point is on edge (i-1, i), then bi = i, and bk is the fraction along that edge.
    
    # But in our calculation, we used Points[bi-1] and Points[bi], so bi should be the index of the second vertex of the edge.
    # So the current bi is correct.
    
    # However, the code expects bk to be in [0,1), so if bk==1, we should increment bi and set bk=0.
    if bk >= 1:
        bi = (bi + 1) % N
        bk = bk - 1
    elif bk < 0:
        # This shouldn't happen, but just in case
        bi = (bi - 1) % N
        bk = bk + 1
    
    # But note: the area calculation above might have sign issues. Since the polygon is counterclockwise, total_area_2 > 0.
    # And area_2_partial should be less than half_total_area, so needed > 0, and cross_val should be positive if the polygon is convex and counterclockwise.
    # For convex counterclockwise polygon, the cross product (Points[bi-1]-Points[0]) × (Points[bi]-Points[bi-1]) should be positive.
    
    # Actually, let's recompute bk more carefully:
    # The area of polygon [0,1,...,bi-1, point] = area_2_partial + (Points[bi-1] - Points[0]) × (point - Points[0]) / 2 * 2
    # But wait, the shoelace formula for polygon [0,1,...,bi-1, point] is:
    # area_2 = sum_{j=0}^{bi-2} (Points[j] × Points[j+1]) + (Points[bi-1] × point) + (point × Points[0])
    # = area_2_partial - (Points[bi-1] × Points[0]) + (Points[bi-1] × point) + (point × Points[0])
    # = area_2_partial + (Points[bi-1] × (point - Points[0])) + (point × Points[0])
    # = area_2_partial + Points[bi-1] × point - Points[bi-1] × Points[0] + point × Points[0]
    # = area_2_partial + (Points[bi-1] - Points[0]) × point - Points[bi-1] × Points[0]
    # But area_2_partial = sum_{j=0}^{bi-2} (Points[j] × Points[j+1]) + Points[bi-1] × Points[0]
    # So area_2 = sum_{j=0}^{bi-2} (Points[j] × Points[j+1]) + (Points[bi-1] - Points[0]) × point
    # = [area_2_partial - Points[bi-1] × Points[0]] + (Points[bi-1] - Points[0]) × point
    # Let v = Points[bi-1] - Points[0]
    # Then area_2 = (area_2_partial - Points[bi-1] × Points[0]) + v × point
    # We want area_2 = total_area_2 / 2
    # So v × point = total_area_2 / 2 - area_2_partial + Points[bi-1] × Points

    assert bi != -1

    ai = 0
    ak = 0

    maxl = (bv - Points[0]).abs2()
    minl = maxl

    while bi != 0:
        assert 0 <= ak < 1
        assert 0 <= bk < 1

        dprint('***\nai =', ai, 'ak =', ak, 'bi =', bi, 'bk =', bk)
        dprint('minl =', minl, 'maxl =', maxl)

        a0 = Points[ai]
        a1 = Points[(ai + 1) % N]
        b0 = Points[bi]
        b1 = Points[(bi + 1) % N]

        a2 = a0 + ak * (a1 - a0)
        b2 = b0 + bk * (b1 - b0)

        dprint('a0 =', a0, 'a1 =', a1, 'a2 =', a2)
        dprint('b0 =', b0, 'b1 =', b1, 'b2 =', b2)

        al = 1
        cross = (b2 - a1).cross(b1 - b0)
        if cross != 0:
            bl = Fraction((b0 - a2).cross(b2 - a1), cross)
        else:
            bl = 2  # inf
        assert bk < bl
        if bl > 1:
            al = Fraction((b2 - a0).cross(b1 - a2), (a1 - a0).cross(b1 - a2))
            bl = 1

        assert ak < al <= 1
        assert bk < bl <= 1

        a3 = a0 + al * (a1 - a0)
        b3 = b0 + bl * (b1 - b0)
        dprint('a3 =', a3, 'b3 =', b3)

        b3a3 = b3 - a3
        l = b3a3.abs2()
        dprint('l =', l)
        maxl = max(maxl, l)
        minl = min(minl, l)

        ####
        a3a2 = a3 - a2
        b3b2 = b3 - b2
        b2a2 = b2 - a2

        A0 = a3a2.cross(b2a2)
        B0 = b2a2.cross(b3b2)
        aden = A0.denominator if isinstance(A0, Fraction) else 1
        bden = B0.denominator if isinstance(B0, Fraction) else 1
        gden = aden * bden // math.gcd(aden, bden)
        A0 *= gden
        B0 *= gden
        A0 = int(A0)
        B0 = int(B0)
        g = math.gcd(A0, B0)
        A0 //= g
        B0 //= g
        dprint('y = ({}) * x / (({}) - ({}) * x)'.format(A0, B0, B0 - A0))

        if A0 == B0:
            X2 = (a3a2 - b3b2).abs2()
            X1 = -2 * b2a2.dot(a3a2 - b3b2)
            C = b2a2.abs2()
            dprint('L = ({}) * x^2 + ({}) * x + ({})'.format(X2, X1, C))
            x = Fraction(-X1, 2 * X2)
            dprint('x =', x)
            if 0 <= x <= 1:
                l = x * (X1 + x * X2) + C
                dprint('l =', l)
                minl = min(minl, l)
        else:
            X2 = a3a2.abs2()
            X1 = 2 * (-b2a2.dot(a3a2) + Fraction(A0, B0 - A0) * a3a2.dot(b3b2))
            Y2 = b3b2.abs2()
            Y1 = 2 * (b2a2.dot(b3b2) - Fraction(B0, B0 - A0) * a3a2.dot(b3b2))
            L0 = b2a2.abs2()
            def calc_l(x, y):
                return x * (X1 + x * X2) + y * (Y1 + y * Y2) + L0
            A = Fraction(A0, B0 - A0)
            B = Fraction(B0, B0 - A0)
            poly = [-2 * A * A * B * B * Y2,
                    -A * B * (2 * A * Y2 - Y1),
                    0,
                    2 * B * X2 + X1,
                    2 * X2]
            dprint('poly =', poly)
            sols = solve_poly(poly, -B, 1 - B)
            dprint('sols =', sols)
            for sol_low, sol_high in sols:
                x0 = sol_low + B
                x1 = sol_high + B
                y0 = Fraction(-A * B, x0 - B) - A
                y1 = Fraction(-A * B, x1 - B) - A
                l0 = calc_l(x0, y0)
                l1 = calc_l(x1, y1)
                dprint('l0 =', l0, 'l1 =', l1)
                minl = min(minl, l0, l1)
        ####

        ak = al
        bk = bl
        if ak == 1:
            ai = (ai + 1) % N
            ak = 0
        if bk == 1:
            bi = (bi + 1) % N
            bk = 0

    dprint('minl', minl)
    dprint('maxl', maxl)
    if isinstance(minl, Fraction):
        minld = Decimal(minl.numerator) / Decimal(minl.denominator)
    else:
        minld = Decimal(minl)
    if isinstance(maxl, Fraction):
        maxld = Decimal(maxl.numerator) / Decimal(maxl.denominator)
    else:
        maxld = Decimal(maxl)
    return minld.sqrt(), maxld.sqrt()


def sgn(v):
    if v > 0:
        return 1
    if v < 0:
        return -1
    return 0


EPS = Fraction(1, 10 ** 26)


def solve_poly(poly, minx, maxx):
    while poly and poly[-1] == 0:
        del poly[-1]
    if len(poly) <= 1:
        return []
    if len(poly) == 2:
        b, a = poly
        x = Fraction(-b, a)
        if minx <= x <= maxx:
            return [(x, x)]
        return []

    df = []
    for i in range(1, len(poly)):
        df.append(i * poly[i])
    segs = [(minx, None)] + solve_poly(df, minx, maxx) + [(None, maxx)]
    sols = []

    def f(x):
        v = 0
        for i, a in enumerate(poly):
            v += a * (x ** i)
        return v

    for i in range(len(segs) - 1):
        lb = segs[i][0]
        ub = segs[i + 1][1]
        lbs = sgn(f(lb))
        ubs = sgn(f(ub))
        if (lbs >= 0 and ubs >= 0) or (lbs < 0 and ubs < 0):
            continue
        while ub - lb > EPS:
            midf = Fraction(lb + ub, 2)
            mid = Fraction(Decimal(midf.numerator) / Decimal(midf.denominator))
            if not (lb < mid < ub):
                mid = midf
            v = f(mid)
            if v >= 0:
                if lbs >= 0:
                    lb = mid
                else:
                    ub = mid
            else:
                if lbs >= 0:
                    ub = mid
                else:
                    lb = mid
        sols.append((lb, ub))
    return sols


###############################################################################

class Vec(object):
    def __init__(self, x, y):
        self.x = x
        self.y = y
        super().__init__()

    def __add__(self, other):
        return Vec(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vec(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        return Vec(self.x * scalar, self.y * scalar)

    def __rmul__(self, scalar):
        return Vec(self.x * scalar, self.y * scalar)

    def __truediv__(self, scalar):
        return Vec(self.x / scalar, self.y / scalar)

    def __iadd__(self, other):
        self.x += other.x
        self.y += other.y
        return self

    def __isub__(self, other):
        self.x -= other.x
        self.y -= other.y
        return self

    def __imul__(self, scalar):
        self.x *= scalar
        self.y *= scalar
        return self

    def __idiv__(self, scalar):
        self.x /= scalar
        self.y /= scalar
        return self

    def __neg__(self):
        return Vec(-self.x, -self.y)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __ne__(self, other):
        return not self.__eq__(other)

    def __hash__(self):
        return hash(('Vec', self.x, self.y))

    def dot(self, other):
        return self.x * other.x + self.y * other.y

    def cross(self, other):
        return self.x * other.y - self.y * other.x

    def abs2(self):
        return self.x * self.x + self.y * self.y

    def __abs__(self):
        return math.sqrt(float(self.abs2()))

    def __str__(self):
        return '({}, {})'.format(self.x, self.y)

    def __repr__(self):
        return 'Vec({!r}, {!r})'.format(self.x, self.y)


DEBUG = 'DEBUG' in os.environ


def inp():
    return sys.stdin.readline().rstrip()


def read_int():
    return int(inp())


def read_ints():
    return [int(e) for e in inp().split()]


def dprint(*value, sep=' ', end='\n'):
    if DEBUG:
        print(*value, sep=sep, end=end)


if __name__ == '__main__':
    main()

