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
             

        v = Vec(p.x, p.y)
        if v.y == 0:
            
        if v.y < 0:
            v = -v

        if min_v.cross(v) < 0:
            min_v = v

    assert min_v != Vec(-1, 0)

    u = min_v + Vec(1, 0)

    neg_count = 0
    [MASK]

    if neg_count % 2 == 1:
         
     


###############################################################################
# AUXILIARY FUNCTIONS

class Vec(object):
    def __init__(self, x, y):
        self.x = x
        self.y = y
        super().__init__()

    def __add__(self, other):
              

    def __sub__(self, other):
              

    def __mul__(self, scalar):
              

    def __rmul__(self, scalar):
              

    def __truediv__(self, scalar):
              

    def __iadd__(self, other):
        self.x += other.x
        self.y += other.y
         

    def __isub__(self, other):
        self.x -= other.x
        self.y -= other.y
         

    def __imul__(self, scalar):
        self.x *= scalar
        self.y *= scalar
         

    def __idiv__(self, scalar):
        self.x /= scalar
        self.y /= scalar
         

    def __neg__(self):
          

    def __eq__(self, other):
               

    def __ne__(self, other):
          

    def __hash__(self):
           

    def dot(self, other):
               

    def cross(self, other):
               

    def abs2(self):
               

    def __abs__(self):
         

    def __str__(self):
           


DEBUG = 'DEBUG' in os.environ


def inp():
     sys.stdin.readline()


def read_int():
     


def read_ints():
         


def dprint(*value, sep=' ', end='\n'):
    if DEBUG:
        print(*value, sep=sep, end=end)


if __name__ == '__main__':
    main()