sys.setrecursionlimit(10**6)

    
    "void()"
    data= (data==35)
    ret=0
        dX=data*x
            s= (dX.T*y).sum()
                ret+=1
     
    H,W,K=map(int,.split())
    data=np.array([list(.strip())for i in range(H)])
    
    """
    >>> as_input(T4)
    >>> main()
    208
    """
    """
    >>> as_input(T3)
    >>> main()
    0
    """
    """
    >>> as_input(T2)
    >>> main()
    1
    """
    """
    >>> as_input(T1)
    >>> main()
    5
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
    [MASK]
    main()