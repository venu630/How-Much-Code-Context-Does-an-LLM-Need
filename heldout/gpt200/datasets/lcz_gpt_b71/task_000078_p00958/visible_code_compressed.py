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

    # ... 

                s += c * (c - 1) // 2
            best = max(best, s)
            return
 

    # ... 

    rec(0)
    return best
 


###############################################################################

# ... 



















    def abs2(self):
        return self.x * self.x + self.y * self.y

# ... 



    def __repr__(self):
        return '({}, {})'.format(self.x, self.y)


DEBUG = 'DEBUG' in os.environ




def inp():
    return sys.stdin.readline().rstrip()




def read_int():
    return int(inp())




def read_ints():
    return [int(e) for e in inp().split()]

# ... 