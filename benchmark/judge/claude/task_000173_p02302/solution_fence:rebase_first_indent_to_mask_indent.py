#!/usr/bin/python3

import array
from fractions import Fraction
import functools
import itertools
import math
import os
import sys


def main():
    N = read_int()
    P = [Vec(*read_ints()) for _ in range(N)]
    Q = read_int()
    for _ in range(Q):
        x1, y1, x2, y2 = read_ints()
        print(solve(N, P, Vec(x1, y1), Vec(x2, y2)))


def solve(N, P, A, B):
    b = B - A
    P = [p - A for p in P]

    ccw = 0
    cw = 0
    for p in P:
        c = b.cross(p)
        if c >= 0:
            ccw += 1
        if c <= 0:
            cw += 1

    if ccw == N:
        return float(poly_area(P))
    if cw == N:
        return 0

    cross_points = []

    Looking at the code, I need to find the cross points where the cutting line intersects the polygon edges.

    The line is represented by direction vector `b` (from origin, since we subtracted A). A point on edge i is `P[i] + k * (P[(i+1)%N] - P[i])`.

    For intersection with the line through origin with direction `b`, I need to find where `b.cross(P[i] + k*(P[(i+1)%N] - P[i])) = 0`.

    That gives: `b.cross(P[i]) + k * b.cross(P[(i+1)%N] - P[i]) = 0`

    So `k = -b.cross(P[i]) / b.cross(P[(i+1)%N] - P[i])`

    The cross points should be stored with a sorting key. Looking at how they're used: `cross_points.sort()` and then we take `i1, k1` and `i2, k2`. The first element of the tuple is used for sorting.

    The sorting key should distinguish which side of the line the cross point is on. Looking at the reconstruction of Q: it goes from x2 to x1 collecting points on the left side (ccw side, where `b.cross(p) >= 0`).

    The cross points need to be sorted so that `cross_points[0]` corresponds to the entry point and `cross_points[1]` to the exit point of the left-hand region.

    A reasonable sorting key would be the sign of the cross product at the edge - specifically, we want to identify which intersection is which. Looking at the Q reconstruction: it starts at x2 (i2+1 going to i1), suggesting i2 is where we exit the left side and i1 is where we re-enter.

    The sort key could be `b.cross(P[i])` value - negative means the point is on the right, positive means left. At a crossing from right to left, `b.cross(P[i]) < 0` and `b.cross(P[(i+1)%N]) >= 0`. We want this to be `cross_points[0]` (i1). So sort key should be negative for this case.

    Actually, let me use `b.cross(P[i])` as sort key - when it's negative, the segment starts on the right side (crossing to left = entry into left region = i1). When positive, crossing from left to right = exit = i2.

    for i in range(N):
        c0 = b.cross(P[i])
        c1 = b.cross(P[(i + 1) % N])
        denom = b.cross(P[(i + 1) % N] - P[i])
        if denom != 0 and ((c0 < 0 and c1 >= 0) or (c0 > 0 and c1 <= 0) or (c0 >= 0 and c1 < 0) or (c0 <= 0 and c1 > 0)):
            if denom != 0:
                k = Fraction(-b.cross(P[i]), denom)
                if 0 <= k <= 1:
                    cross_points.append((c0, i, k))

    The sort by c0: negative c0 first (entry into left = i1 at index 0), positive c0 second (exit = i2 at index 1). This matches the reconstruction.

    for i in range(N):
        denom = b.cross(P[(i + 1) % N] - P[i])
        if denom != 0:
            k = Fraction(-b.cross(P[i]), denom)
            if 0 <= k <= 1:
                cross_points.append((b.cross(P[i]), i, k))

    cross_points.sort()
    _, i1, k1 = cross_points[0]
    _, i2, k2 = cross_points[1]

    x1 = P[i1] + k1 * (P[(i1 + 1) % N] - P[i1])
    x2 = P[i2] + k2 * (P[(i2 + 1) % N] - P[i2])
    Q = [x2]
    j = (i2 + 1) % N
    while j != i1:
        Q.append(P[j])
        j = (j + 1) % N
    Q.append(P[i1])
    Q.append(x1)

    return float(poly_area(Q))


def poly_area(P):
    N = len(P)
    a = 0
    for i in range(1, N - 1):
        a += Fraction((P[i + 1] - P[i]).cross(P[0] - P[i + 1]), 2)
    return a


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

    def __repr__(self):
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

