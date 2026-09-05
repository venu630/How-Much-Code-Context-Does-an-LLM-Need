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


    global debug_indent
      
      
          
          
            
    print(*x, file=sys.stderr)
      


    global N, SEGTREE_SIZE, NONLEAF_SIZE
      
        
          


        
      
          
          
              
                
        


      
      
        
        
    [MASK]
      


    # parse input
        input()
        
    set_depth(depth)
        

             input()
            # update
            point_set(table, x, y, min)
            # find
            print(range_reduce(table, x, y + 1, min, INF))


# tests
T1 = """
3 5
0 0 1
0 1 2
0 2 3
1 0 2
1 1 2
"""


    """
    >>> as_input(T1)
    >>> main()
    1
    2
    """
# add tests above


    import doctest
    doctest.testmod()


    "use in test, use given string as input file"
    import io
    global read, input
      

         f.readline() 

         f.read() 


USE_NUMBA = False
    print("compiling")
    from numba.pycc import CC
      
    cc.export('solve', solve.__doc__.strip().split()[0])(solve)
    cc.compile()
    exit()
      
      

        # -p: pure python mode
        # if not -p, import compiled module
        from my_module import solve  # pylint: disable=all
        print("testing")
        _test()
        sys.exit()
        # input given as file
          open(sys.argv[1])
          
          

    main()