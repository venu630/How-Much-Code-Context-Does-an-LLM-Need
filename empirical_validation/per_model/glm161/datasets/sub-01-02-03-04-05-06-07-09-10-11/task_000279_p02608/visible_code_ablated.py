sys.setrecursionlimit(10**6)

    global debug_indent
    x=list(x)
    indent=0
        indent=1
        debug_indent-=1
    x[0]="  "*debug_indent+x[0]
    
    debug_indent+=indent
        ret=0
            v0=x*x
            [MASK]
        
    N=int()
    solve(N)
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
    doctest.testmod()
    "use in test, use given string as input file"
    global read,input
    f=io.StringIO(s.strip())
         
         
    
    cc=CC('my_module')
    cc.export('solve',solve.__doc__.strip().split()[0])(solve)
    cc.compile()
    exit()
    input=sys.stdin.buffer.readline
    read=sys.stdin.buffer.read
        pass  
        
        _test()
        sys.exit()
        input_as_file=
        input=input_as_file.buffer.readline
        read=input_as_file.buffer.read
    main()