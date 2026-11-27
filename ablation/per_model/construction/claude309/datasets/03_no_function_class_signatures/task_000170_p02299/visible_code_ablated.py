#!/usr/bin/python3

import array
from fractions import Fraction
import math
import os
import sys


    N = read_int()
    P = [Vec(x, y) for x, y in [read_ints() for _ in range(N)]]
    Q = read_int()
    for _ in range(Q):
        x, y = read_ints()
        print(solve(N, P, Vec(x, y)))


INSIDE = 2
ON_EDGE = 1
OUTSIDE = 0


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
    [MASK]

    if neg_count % 2 == 1:
        return INSIDE
    return OUTSIDE


###############################################################################
# AUXILIARY FUNCTIONS

        self.x = x
        self.y = y
        super().__init__()

        return Vec(self.x + other.x, self.y + other.y)

        return Vec(self.x - other.x, self.y - other.y)

        return Vec(self.x * scalar, self.y * scalar)

        return Vec(self.x * scalar, self.y * scalar)

        return Vec(self.x / scalar, self.y / scalar)

        self.x += other.x
        self.y += other.y
        return self

        self.x -= other.x
        self.y -= other.y
        return self

        self.x *= scalar
        self.y *= scalar
        return self

        self.x /= scalar
        self.y /= scalar
        return self

        return Vec(-self.x, -self.y)

        return self.x == other.x and self.y == other.y

        return not self.__eq__(other)

        return hash('Vec', self.x, self.y)

        return self.x * other.x + self.y * other.y

        return self.x * other.y - self.y * other.x

        return self.x * self.x + self.y * self.y

        return math.sqrt(float(self.abs2()))

        return '({}, {})'.format(self.x, self.y)


DEBUG = 'DEBUG' in os.environ


    return sys.stdin.readline().rstrip()


    return int(inp())


    return [int(e) for e in inp().split()]


    if DEBUG:
        print(*value, sep=sep, end=end)


if __name__ == '__main__':
    main()