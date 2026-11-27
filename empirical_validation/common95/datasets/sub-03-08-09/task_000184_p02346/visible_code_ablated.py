
import sys

sys.setrecursionlimit()
input = sys.stdin.buffer.readline
INF = 2 ** 31 - 1  
MOD = 10 ** 9 + 7

debug_indent = 0


    global debug_indent
      
      
    if x[0].startswith("enter") or x[0][0] == ">":
          
    if x[0].startswith("leave") or x[0][0] == "<":
          
            
    print(*x, file=sys.stderr)
      


    global N, SEGTREE_SIZE, NONLEAF_SIZE
      
        
          


        
      
    while pos > 1:
          
          
              
                
        


        
      
    while pos > 1:
          
          


      
      
        
        
    [MASK]
    return binop(ret_left, ret_right)


    from operator import add
        input()
        
    set_depth(depth)
        

    for _q in range(Q):
             input()
        if q == 0:
            point_update(table, x, lambda x:   )
        else:
            print(range_reduce(table, x, y + 1, add, 0))


T1 = """
3 5
0 1 1
0 2 2
0 3 3
1 1 2
1 2 2
"""


    """
    >>> as_input(T1)
    >>> main()
    3
    2
    """


    import doctest
    doctest.testmod()


    "use in test, use given string as input file"
    import io
    global read, input
      

        return bytes(f.readline(), "ascii")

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
        from my_module import solve  
    elif sys.argv[-1] == "-t":
        print("testing")
        _test()
        sys.exit()
    elif sys.argv[-1] != '-p' and len(sys.argv) == 2:
          open(sys.argv[1])
          
          

    main()