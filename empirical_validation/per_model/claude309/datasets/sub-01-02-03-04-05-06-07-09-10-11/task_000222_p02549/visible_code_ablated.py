sys.setrecursionlimit(10**6)

    
    count= [0]* (N+10)
    count[0]=1
    accum= [0]* (N+10)
    accum[0]=1
    [MASK]
    ret=count[N-1]
     
    N,K=map(int,.split())
    SS= []
        SS.append(tuple(map(int,.split())))
    
    doctest.testmod()
    g=globals()
            doctest.run_docstring_examples(g[k],g,name=k)
    "use in test, use given string as input file"
    f=io.StringIO(s.strip())
    g=globals()
    g["input"]=lambda:bytes(,"ascii")
    g["read"]=lambda:bytes(,"ascii")
    
    _test()
    sys.exit()
main()