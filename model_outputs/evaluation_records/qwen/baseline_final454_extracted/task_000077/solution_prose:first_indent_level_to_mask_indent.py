#!/usr/bin/python3

import array
from fractions import Fraction
import math
import os
import sys


def main():
    N = read_int()
    P = [Vec(x, y) for x, y in [read_ints() for _ in range(N)]]
    Q = read_int()
    for _ in range(Q):
        x, y = read_ints()
        print(solve(N, P, Vec(x, y)))


INSIDE = 2
ON_EDGE = 1
OUTSIDE = 0


def solve(N, P, A):
    P = [p - A for p in P]

    min_v = Vec(-1, 0)
    for p in P:
        if p == Vec(0, 0):
            return ON_EDGE

        v = Vec(p.x, p.y)
        if v.y == 0:
            continue
        if v.y < 0:
            v = -v

        if min_v.cross(v) < 0:
            min_v = v

    assert min_v != Vec(-1, 0)

    u = min_v + Vec(1, 0)

    neg_count = 0
    for i in range(N):
        p0 = P[i]
        p1 = P[(i + 1) % N]
        # Check if point A is on the edge between original P[i] and P[(i+1)%N]
        # Since we shifted by A, we check if 0 is on segment between p0 and p1
        if p0.cross(p1) == 0 and p0.dot(p1) <= 0:
            return ON_EDGE
        
        # Count how many times the ray from origin in direction u crosses edges
        # We use the sign of cross product to determine which side of the ray each vertex is on
        s0 = p0.cross(u)
        s1 = p1.cross(u)
        
        # Check if edge crosses the ray (positive y-axis in our transformed coordinate system)
        # Edge crosses ray if one endpoint is strictly above and the other is on or below
        # But we need to handle the case where edge crosses exactly at origin (already handled above)
        if s0 > 0 and s1 <= 0:
            # Check if the crossing is to the right of the origin (positive x direction)
            # Compute x-coordinate of intersection with the ray (y=0)
            # Using parametric form: p0 + t*(p1-p0), find t where y=0
            dy = p1.y - p0.y
            if dy != 0:
                t = -p0.y / dy
                if 0 <= t < 1:
                    x_intersect = p0.x + t * (p1.x - p0.x)
                    if x_intersect > 0:
                        neg_count += 1
        elif s0 <= 0 and s1 > 0:
            dy = p1.y - p0.y
            if dy != 0:
                t = -p0.y / dy
                if 0 <= t < 1:
                    x_intersect = p0.x + t * (p1.x - p0.x)
                    if x_intersect > 0:
                        neg_count += 1

    if neg_count % 2 == 1:
        return INSIDE
    return OUTSIDE


###############################################################################
# AUXILIARY FUNCTIONS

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
        return hash('Vec', self.x, self.y)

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

