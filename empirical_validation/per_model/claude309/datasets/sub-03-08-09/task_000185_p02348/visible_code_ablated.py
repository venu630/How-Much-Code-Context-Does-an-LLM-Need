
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
      
        
          


        
        
    while left < right:
        if left & 1:
              
              
        if right & 1:
              
              
          
          


      
    down_propagate(table, pos, binop, unity)
    return table[pos]


    for max_level in range(N):
        if 2 ** max_level > pos:
              
            break
    for level in range(max_level):
              

               
                   
          


    for i, x in enumerate(xs, NONLEAF_SIZE):
          


          
    if maxsize != None:
        for i in range(NONLEAF_SIZE, SEGTREE_SIZE):
              
          
    if s > minsize:
          

        
      
      
    for i in range(1, SEGTREE_SIZE):
        if i == next_level:
              
              
                    
            
    print(*result, sep="\n")


    from operator import add
        input()
        
    set_depth(depth)
       
        

    for time in range(Q):
            input()
        if q == 0:
                
            range_update(table, s,   , lambda x: (time, new_value))

        else:
            print(down_propagate_to_leaf(
                table, args[0], max, action_unity)[1])


T1 = """
3 5
0 0 1 1
0 1 2 3
0 2 2 2
1 0
1 1
"""


    """
    >>> as_input(T1)
    >>> main()
    1
    3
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
      
      

    [MASK]

    main()