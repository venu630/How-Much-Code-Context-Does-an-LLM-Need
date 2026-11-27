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
      
        
          


def range_update(table, left, right, action):
        
        
    while left < right:
        if left & 1:
              
              
        if right & 1:
              
              
          
          


def down_propagate_to_leaf(table, pos, binop, unity):
      
    down_propagate(table, pos, binop, unity)
    return table[pos]


def down_propagate(table, pos, binop, unity):
    for max_level in range(N):
        if 2 ** max_level > pos:
              
            break
    for level in range(max_level):
              

               
                   
          


def set_items(table, xs):
    for i, x in enumerate(xs, NONLEAF_SIZE):
          


def debugprint(xs, minsize=0, maxsize=None):
          
    if maxsize != None:
        for i in range(NONLEAF_SIZE, SEGTREE_SIZE):
              
          
    if s > minsize:
          

        
      
      
    for i in range(1, SEGTREE_SIZE):
        if i == next_level:
              
              
                    
            
    print(*result, sep="\n")


def main():
    from operator import add
        input()
        
    set_depth(depth)
       
        

    for time in range(Q):
            input()
        if q == 0:
            # update
                
            range_update(table, s,   , lambda x: (time, new_value))

        else:
            # find
            print(down_propagate_to_leaf(
                table, args[0], max, action_unity)[1])


# tests
T1 = """
3 5
0 0 1 1
0 1 2 3
0 2 2 2
1 0
1 1
"""


def test_T1():
    """
    >>> as_input(T1)
    >>> main()
    1
    3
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
      
      

    [MASK]

    main()