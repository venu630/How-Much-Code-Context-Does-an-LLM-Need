sys.setrecursionlimit(10**6)

    
    acount= [0]* (N+10)
    bcount= [0]* (N+10)
        acount[AS[i]]+=1
        bcount[BS[i]]+=1
    overlap= []
    queue= []
            
            
            overlap.append(i)
            heappush(queue, (-acount[i]-bcount[i],i))
    debug("queue",queue)
    ret= []
        cx,x=heappop(queue)
        [MASK]
    
    
    N=int()
    AS=list(map(int,.split()))
    BS=list(map(int,.split()))
    solve(N,AS,BS)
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