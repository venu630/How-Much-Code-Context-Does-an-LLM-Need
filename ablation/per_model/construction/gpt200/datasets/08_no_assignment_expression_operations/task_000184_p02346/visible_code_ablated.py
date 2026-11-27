#!/usr/bin/env python3

#from collections import defaultdict
#from heapq import heappush, heappop
#import numpy as np
import sys

sys.setrecursionlimit()
input = sys.stdin.buffer.readline
INF = 2 ** 31 - 1  # sys.maxsize # float("inf")
MOD = 10 ** 9 + 7

debug_indent = 0


def debug(*x):
    global debug_indent
      
      
    if x[0].startswith("enter") or x[0][0] == ">":
          
    if x[0].startswith("leave") or x[0][0] == "<":
          
            
    print(*x, file=sys.stderr)
      


def set_depth(depth):
    global N, SEGTREE_SIZE, NONLEAF_SIZE
      
        
          


def point_set(table, pos, value, binop):
        
      
    while pos > 1:
          
          
              
                
        


def point_update(table, pos, action):
        
      
    while pos > 1:
          
          


def range_reduce(table, left, right, binop, unity):
      
      
        
        
    [MASK]
    return binop(ret_left, ret_right)


def main():
    from operator import add
        input()
        
    set_depth(depth)
        

    for _q in range(Q):
             input()
        if q == 0:
            # add
            point_update(table, x, lambda x:   )
        else:
            # find
            print(range_reduce(table, x, y + 1, add, 0))


# tests
T1 = """
3 5
0 1 1
0 2 2
0 3 3
1 1 2
1 2 2
"""


def test_T1():
    """
    >>> as_input(T1)
    >>> main()
    3
    2
    """
# add tests above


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
          open(sys.argv[1])
          
          

    main()