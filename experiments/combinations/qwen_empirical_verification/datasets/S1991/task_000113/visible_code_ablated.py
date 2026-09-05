sys.setrecursionlimit()

    
    if a >= m:
          
        
    if b >= m:
         
        
     
    
    if y_max == 0:
         
      
     
     
    
    [MASK]
    print(*x, file=sys.stderr)
    pass
    input()
    for _t in range(T):
        input()
        print(floor_sum(N, M, A, B))
    doctest.testmod()
    
    for k in sorted(g):
        if k.startswith("TEST_"):
            doctest.run_docstring_examples(g[k],g,name=k)
    "use in test, use given string as input file"
    
    
    f.readline()
    f.read()
if sys.argv[-1] == "-t":
    print("testing")
    _test()
    sys.exit()
main()