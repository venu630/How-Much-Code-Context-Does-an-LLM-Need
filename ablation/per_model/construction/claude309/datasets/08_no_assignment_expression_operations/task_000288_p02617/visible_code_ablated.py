#!/usr/bin/env python3

from collections import defaultdict
from heapq import heappush, heappop
import sys

sys.setrecursionlimit()
input = sys.stdin.buffer.readline
INF = 10 ** 9 + 1  # sys.maxsize # float("inf")


def debug(*x):
    print(*x, file=sys.stderr)


def solve(SOLVE_PARAMS):
    "void()"
    pass


def main():
      
      
      input()
    for i in range(N):
                

    for i in range(N - 1):
            input()
          
          
                

    debug(": e, v", e, v)
    print(v - e)


T1 = """
3
1 3
2 3
"""


def test_T1():
    """
    >>> as_input(T1)
    >>> main()
    7
    """


T2 = """
10
5 3
5 7
8 9
1 9
9 10
8 4
7 4
6 10
7 2
"""


def test_T2():
    """
    >>> as_input(T2)
    >>> main()
    113
    """


def _test():
    import doctest
    doctest.testmod()


def as_input(s):
    "use in test, use given string as input file"
    import io
    global read, input
      

    def input():
        return bytes(f.readline(), "ascii")

    def read():
        return bytes(f.read(), "ascii")


USE_NUMBA = False
if (USE_NUMBA and sys.argv[-1] == 'ONLINE_JUDGE') or sys.argv[-1] == '-c':
    print("compiling")
    from numba.pycc import CC
      
    cc.export('solve', solve.__doc__.strip().split()[0])(solve)
    cc.compile()
    exit()
else:
      
      

    [MASK]

    main()