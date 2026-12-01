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
    P = []
    for _ in range(N):
        x, y = [Fraction(s) for s in inp().split()]
        P.append(Vec(x, y))
    print(solve(N, P))


def lcm(a, b):
    return a * b // math.gcd(a, b)


def solve(N, P):
    factor = 1
    for p in P:
        factor = lcm(lcm(factor, p.x.denominator), p.y.denominator)

    F = [Vec(int(p.x * factor), int(p.y * factor)) for p in P]

    pi = 0
    pyx = (F[0].y, F[0].x)
    qi = 0
    qyx = pyx

    for i, a in enumerate(F):
        ayx = (a.y, a.x)
        if pyx > ayx:
            pi = i
            pyx = ayx
        if qyx < ayx:
            qi = i
            qyx = ayx

    p0i = pi
    q0i = qi
    best = (F[pi] - F[qi]).abs2()
    while True:
        p_next = (p0i + 1) % N
        q_next = (q0i + 1) % N
        
        # Vector from F[q0i] to F[p0i]
        pq = F[p0i] - F[q0i]
        # Vector from F[p0i] to F[p_next]
        pp = F[p_next] - F[p0i]
        # Vector from F[q0i] to F[q_next]
        qq = F[q_next] - F[q0i]
        
        # Cross product to determine rotation direction
        # If cross(pq, pp) > cross(pq, qq), move p
        # Otherwise move q
        cross_p = pq.cross(pp)
        cross_q = pq.cross(qq)
        
        if cross_p > cross_q:
            p0i = p_next
        else:
            q0i = q_next
        
        current = (F[p0i] - F[q0i]).abs2()
        if current > best:
            best = current
        
        # Stop when we've done a full rotation (both pointers have returned to starting positions)
        if p0i == pi and q0i == qi:
            break

    return math.sqrt(Fraction(best, factor * factor))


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

