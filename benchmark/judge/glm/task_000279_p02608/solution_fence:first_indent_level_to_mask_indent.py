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
            for y in range(1, floor(sqrt(n - v0))):
                v1 = v0 + y * y + x * y
                if v1 > n:
                    break
                v2 = n - v1
                # v2 = z^2 + x*z + y*z
                # => z^2 + (x+y)*z - v2 = 0
                # => z = [-(x+y) + sqrt((x+y)^2 + 4*v2)] / 2
                # => z = [-(x+y) + sqrt((x+y)^2 + 4*(n - x^2 - y^2 - xy))] / 2
                # => z = [-(x+y) + sqrt(x^2+2xy+y^2 + 4n - 4x^2 - 4y^2 - 4xy)] / 2
                # => z = [-(x+y) + sqrt(4n - 3x^2 - 3y^2 - 2xy)] / 2
                # => z = [-(x+y) + sqrt(4n - 3(x^2+y^2) - 2xy)] / 2
                # => z = [-(x+y) + sqrt(4n - 3(x^2+y^2+xy) + xy)] / 2
                # => z = [-(x+y) + sqrt(4n - 3v1 + xy)] / 2
                # Let D = (x+y)^2 + 4*v2
                # D = (x+y)^2 + 4*(n - x^2 - y^2 - xy)
                # D = x^2 + 2xy + y^2 + 4n - 4x^2 - 4y^2 - 4xy
                # D = 4n - 3x^2 - 3y^2 - 2xy
                D = 4 * n - 3 * (x * x + y * y) - 2 * x * y
                if D < 0:
                    continue
                rootD = int(sqrt(D))
                if rootD * rootD != D:
                    continue
                # z = (-(x+y) + rootD) / 2
                # Check if z is a positive integer
                if (rootD - x - y) % 2 == 0:
                    z = (rootD - x - y) // 2
                    if z > 0:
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
