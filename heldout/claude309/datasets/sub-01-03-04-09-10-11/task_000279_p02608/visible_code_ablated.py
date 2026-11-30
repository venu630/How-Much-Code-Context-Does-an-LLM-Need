sys.setrecursionlimit(10**6)
input = sys.stdin.buffer.readline
INF = 10 ** 9 + 1  
MOD = 10 ** 9 + 7
debug_indent = 0
    global debug_indent
    x=list(x)
    indent=0
        indent=1
        debug_indent-=1
    x[0]="  "*debug_indent+x[0]
    print(*x, file=sys.stderr)
    debug_indent+=indent
    for n in range(1, N + 1):
        ret=0
        for x in range(1, floor(sqrt(n))):
            v0=x*x
            [MASK]
        print(ret)
    N=int(input())
    solve(N)
T1 = """
20
"""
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
        return bytes(f.readline(),"ascii")
        return bytes(f.read(),"ascii")
USE_NUMBA = False
    print("compiling")
    cc=CC('my_module')
    cc.export('solve',solve.__doc__.strip().split()[0])(solve)
    cc.compile()
    exit()
    input=sys.stdin.buffer.readline
    read=sys.stdin.buffer.read
        pass  
        print("testing")
        _test()
        sys.exit()
        input_as_file=open(sys.argv[1])
        input=input_as_file.buffer.readline
        read=input_as_file.buffer.read
    main()