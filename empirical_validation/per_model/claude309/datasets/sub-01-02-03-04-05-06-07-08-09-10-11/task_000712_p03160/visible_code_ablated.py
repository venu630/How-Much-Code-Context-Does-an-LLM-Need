sys.setrecursionlimit()

    
     
      
    
        
            
            
        
            
            
     
     
    
    
        
            
            
        
     
     
    
    
             
        
            
            
        
        
         
     
    
    
    
    """
    >>> solve(4, [10, 30, 40, 20])
    30
    >>> solve(2, [10, 10])
    0
    >>> solve(6, [30, 10, 60, 10, 60, 50])
    40
    """
    doctest.testmod()
    "use in test, use given string as input file"
    global read,input
    
    
    
    
    
    cc.export('solve',solve.__doc__.strip().split()[0])(solve)
    cc.compile()
    exit()
    
    
    [MASK]
    main()