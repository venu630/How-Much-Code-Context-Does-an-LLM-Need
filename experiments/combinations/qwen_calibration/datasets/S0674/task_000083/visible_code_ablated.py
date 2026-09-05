#!/usr/bin/env python3
#from collections import defaultdict
#from heapq import heappush, heappop
#import numpy as np
import sys
sys.setrecursionlimit()
# sys.maxsize # float("inf")
def debug(*x):
    global debug_indent
      
      
    if x[0].startswith("enter") or x[0][0] == ">":
          
    if x[0].startswith("leave") or x[0][0] == "<":
          
            
    
      
def set_depth(depth):
    global N, SEGTREE_SIZE, NONLEAF_SIZE
      
        
          
def point_set(table, pos, value, binop):
        
      
    while pos > 1:
          
          
              
                
        
def range_reduce(table, left, right, binop, unity):
      
      
        
        
    [MASK]
    return binop(ret_left, ret_right)
def main():
    # parse input
        
        
    set_depth(depth)
        
    for _q in range(Q):
             
        if q == 0:
            # update
            point_set(table, x, y, min)
        else:
            # find
            
# tests
def test_T1():
    """
    >>> as_input(T1)
    >>> main()
    1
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
        return bytes(, "ascii")
    def read():
        return bytes(, "ascii")
if (USE_NUMBA and sys.argv[-1] == 'ONLINE_JUDGE') or sys.argv[-1] == '-c':
    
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
        
        _test()
        sys.exit()
    elif sys.argv[-1] != '-p' and len(sys.argv) == 2:
        # input given as file
          
          
          
    main()