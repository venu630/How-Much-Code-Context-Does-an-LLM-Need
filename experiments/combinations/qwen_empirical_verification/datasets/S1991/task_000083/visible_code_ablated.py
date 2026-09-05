sys.setrecursionlimit()

    global debug_indent
    
    
    if x[0].startswith("enter") or x[0][0] == ">":
        
    if x[0].startswith("leave") or x[0][0] == "<":
        
      
    print(*x, file=sys.stderr)
    
    global N,SEGTREE_SIZE,NONLEAF_SIZE
    
    
     
    
    
    while pos > 1:
        
        
            
            
        
    
    
    
    
    [MASK]
     
    input()
    
    set_depth(depth)
     
    for _q in range(Q):
        input()
        if q == 0:
            point_set(table,x,y,min)
        else:
            print(range_reduce(table, x, y + 1, min, INF))
    """
    >>> as_input(T1)
    >>> main()
    1
    2
    """
    doctest.testmod()
    "use in test, use given string as input file"
    global read,input
    
         f.readline()
         f.read()
if (USE_NUMBA and sys.argv[-1] == 'ONLINE_JUDGE') or sys.argv[-1] == '-c':
    print("compiling")
    
    cc.export('solve',solve.__doc__.strip().split()[0])(solve)
    cc.compile()
    exit()
else:
    
    
    if (USE_NUMBA and sys.argv[-1] != '-p') or sys.argv[-1] == "--numba":
        pass  
    elif sys.argv[-1] == "-t":
        print("testing")
        _test()
        sys.exit()
    elif sys.argv[-1] != '-p' and len(sys.argv) == 2:
        open(sys.argv[1])
        
        
    main()