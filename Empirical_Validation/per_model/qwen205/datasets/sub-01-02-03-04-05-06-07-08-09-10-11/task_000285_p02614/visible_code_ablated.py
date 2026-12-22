sys.setrecursionlimit()

    
    "void()"
     
    
        
             
                
     
    
       
    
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
    
         
         
    
    
    cc.export('solve',solve.__doc__.strip().split()[0])(solve)
    cc.compile()
    exit()
    
    
    [MASK]
    main()