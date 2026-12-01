#!/usr/bin/env python3

#from collections import defaultdict
#from heapq import heappush, heappop
#import numpy as np
import sys

sys.setrecursionlimit(10**6)
input = sys.stdin.buffer.readline
INF = 10 ** 9 + 1  # sys.maxsize # float("inf")
MOD = 10 ** 9 + 7

debug_indent = 0


def debug(*x):
    global debug_indent
    x = list(x)
    indent = 0
    if x[0].startswith("enter") or x[0][0] == ">":
        indent = 1
    if x[0].startswith("leave") or x[0][0] == "<":
        debug_indent -= 1
    x[0] = "  " * debug_indent + x[0]
    print(*x, file=sys.stderr)
    debug_indent += indent


def solve(N):
    # blute
    from math import sqrt, floor
    for n in range(1, N + 1):
        ret = 0
        for x in range(1, floor(sqrt(n))):
            v0 = x * x
            for y in range(1, floor(sqrt(n - v0)) + 1):
                v1 = v0 + y * y + x * y
                # We need z such that: z^2 + (x + y)z + (v1 - n) = 0
                # Rearranged: z^2 + (x+y)z + (x^2 + y^2 + xy - n) = 0
                # Discriminant must be perfect square: D = (x+y)^2 - 4*(x^2 + y^2 + xy - n)
                # Simplify: D = x^2 + 2xy + y^2 - 4x^2 - 4y^2 - 4xy + 4n = -3x^2 - 2xy - 3y^2 + 4n
                D = 4 * n - 3 * x * x - 2 * x * y - 3 * y * y
                if D < 0:
                    continue
                sqrt_D = int(sqrt(D))
                if sqrt_D * sqrt_D != D:
                    continue
                # z = [-(x+y) ± sqrt_D] / 2
                # We need positive integer z
                for sign in [1, -1]:
                    numerator = - (x + y) + sign * sqrt_D
                    if numerator % 2 == 0:
                        z = numerator // 2
                        if z >= 1:
                            ret += 1
        print(ret)


def main():
    # parse input
    N = int(input())
    solve(N)


# tests
T1 = """
20
"""


def test_T1():
    """
    >>> as_input(T1)
    >>> main()
    0
    0
    0
    0
    0
    1
    0
    0
    0
    0
    3
    0
    0
    0
    0
    0
    3
    3
    0
    0
    """
# add tests above


def _test():
    import doctest
    doctest.testmod()


def as_input(s):
    "use in test, use given string as input file"
    import io
    global read, input
    f = io.StringIO(s.strip())

    def input():
        return bytes(f.readline(), "ascii")

    def read():
        return bytes(f.read(), "ascii")


USE_NUMBA = False
if (USE_NUMBA and sys.argv[-1] == 'ONLINE_JUDGE') or sys.argv[-1] == '-c':
    print("compiling")
    from numba.pycc import CC
    cc = CC('my_module')
    cc.export('solve', solve.__doc__.strip().split()[0])(solve)
    cc.compile()
    exit()
else:
    input = sys.stdin.buffer.readline
    read = sys.stdin.buffer.read

    if (USE_NUMBA and sys.argv[-1] != '-p') or sys.argv[-1] == "--numba":
        # -p: pure python mode
        # if not -p, import compiled module
        from my_module import solve  # pylint: disable=all
    elif sys.argv[-1] == "-t":
        print("testing")
        _test()
        sys.exit()
    elif sys.argv[-1] != '-p' and len(sys.argv) == 2:
        # input given as file
        input_as_file = open(sys.argv[1])
        input = input_as_file.buffer.readline
        read = input_as_file.buffer.read

    main()
