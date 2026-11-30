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
 

    # ... 

    neg_count = 0
    [MASK]
 

    if neg_count % 2 == 1:
        return INSIDE
    return OUTSIDE
 


###############################################################################

# AUXILIARY FUNCTIONS

# ... 





















    def __str__(self):
        return '({}, {})'.format(self.x, self.y)


DEBUG = 'DEBUG' in os.environ




def inp():
    return sys.stdin.readline().rstrip()




def read_int():
    return int(inp())




def read_ints():
    return [int(e) for e in inp().split()]

# ... 