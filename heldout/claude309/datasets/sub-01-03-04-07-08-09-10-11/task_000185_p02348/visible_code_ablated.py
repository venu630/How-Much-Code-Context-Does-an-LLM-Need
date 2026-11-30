sys.setrecursionlimit()
input = sys.stdin.buffer.readline
INF = 2 ** 31 - 1  
MOD = 10 ** 9 + 7
debug_indent = 0
    global debug_indent
    
    
        
        
      
    print(*x, file=sys.stderr)
    
    global N,SEGTREE_SIZE,NONLEAF_SIZE
    
    
     
    
    
    while left < right:
            
            
            
            
        
        
    
    down_propagate(table,pos,binop,unity)
     
    for max_level in range(N):
            
            
    for level in range(max_level):
         
        
        
        
    for i, x in enumerate(xs, NONLEAF_SIZE):
        
        
        for i in range(NONLEAF_SIZE, SEGTREE_SIZE):
            
       
        
     
    
    
    for i in range(1, SEGTREE_SIZE):
            
            
          
        
    print(*result, sep="\n")
    input()
    
    set_depth(depth)
     
     
    for time in range(Q):
        input()
            
            range_update(table,s,,lambda x: (time,new_value))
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
    doctest.testmod()
    "use in test, use given string as input file"
    global read,input
    
         f.readline()
         f.read()
USE_NUMBA = False
    print("compiling")
    
    cc.export('solve',solve.__doc__.strip().split()[0])(solve)
    cc.compile()
    exit()
    
    
    [MASK]
    main()