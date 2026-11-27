#!/usr/bin/python3

from fractions import Fraction
import os
import sys


def main():
    M = read_int()
    A = [Vec(*read_ints()) for _ in range(M)]
    print(solve(M, A))


def solve(M, A):
    D = [[None] * M for _ in range(M)]
    last_did = 0
    did_map = {}
    for i in range(M):
        [MASK]

    used = [False] * M
    m = {}
    best = 0

    def rec(i):
        nonlocal best
        while i < M and used[i]:
            i += 1
        if i == M:
            s = 0
            for c in m.values():
                s += c * (c - 1) // 2
            best = max(best, s)
            

        used[i] = True
        for j in range(i + 1, M):
            if used[j]:
                
            used[j] = True
            d = D[i][j]
            if d not in m:
                m[d] = 1
            else:
                m[d] += 1
            rec(i + 1)
            m[d] -= 1
            if m[d] == 0:
                del m[d]
            used[j] = False
        used[i] = False

    rec(0)
     


###############################################################################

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
         

    def __repr__(self):
           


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