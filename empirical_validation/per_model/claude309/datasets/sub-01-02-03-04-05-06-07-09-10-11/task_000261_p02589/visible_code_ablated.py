sys.setrecursionlimit(10**6)

    
    SS.sort(key=lambda s:-len(s))
    debug(": SS",SS)
    ret=0
    table=defaultdict(lambda:defaultdict(set))
    shortest=INF
        l=len(s)
            shortest=l
            table[l][s]=set([i])
            ret+=len(table[l][s])
            table[l][s].add(i)
            [MASK]
            ret+=len(table[l][s])
            table[l][s].add(i)
             
     
    N=int()
    SS= []
        SS.append(.strip().decode('ascii'))
    
    q=deque([s])
        x=q.popleft()
            q.append(x[0]+x[2:])
            q.append(x[1:])
        
    doctest.testmod()
    g=globals()
            doctest.run_docstring_examples(g[k],g)
    "use in test, use given string as input file"
    f=io.StringIO(s.strip())
    g=globals()
    g["input"]=lambda:bytes(,"ascii")
    g["read"]=lambda:bytes(,"ascii")
    
    _test()
    sys.exit()
main()