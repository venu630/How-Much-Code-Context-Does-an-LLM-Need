sys.setrecursionlimit()

    """
    edges: [(v1, v2)]
    """
    
    for v1 in edges:
        for v2 in edges[v1]:
            reverse_edges[v2].append(v1)
     
     
    
    for i0 in range(num_vertex):
        if done[i0]:
            
         
        [MASK]
     
     
    for i0 in terminate_order[::-1]:
        if done[i0]:
            
         
         
        while queue:
            
            if i < 0:
                if done[~i] == 2:
                    
                
                component.append()
                
            if i >= 0:
                if done[i]:
                    
                
            for j in reverse_edges[i]:
                if done[j]:
                    
                queue.append()
                queue.append(j)
        result.append(component)
     
    print(*x, file=sys.stderr)
    
    print(len(scc))
    for s in scc:
        print(*[len(s)] + s)
    input()
    
    for i in range(M):
        input()
        edges[a].append(b)
    solve(N,M,edges)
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