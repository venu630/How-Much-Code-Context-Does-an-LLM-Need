#!/usr/bin/python3

from fractions import Fraction
import os
import sys


def main():
      
          
    print(solve(M, A))


def solve(M, A):
            
      
      
    for i in range(M):
        [MASK]

        
      
      

    def rec(i):
        nonlocal best
        while i < M and used[i]:
              
        if i == M:
              
            for c in m.values():
                        
               
            return

          
        for j in range(i + 1, M):
            if used[j]:
                continue
              
              
            if d not in m:
                  
            else:
                  
            rec(  )
              
            if m[d] == 0:
                del m[d]
              
          

    rec(0)
    return best


###############################################################################

class Vec(object):
    def __init__(self, x, y):
          
          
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
          
          
        return self

    def __isub__(self, other):
          
          
        return self

    def __imul__(self, scalar):
          
          
        return self

    def __idiv__(self, scalar):
          
          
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