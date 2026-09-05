import sys
sys.setrecursionlimit(10**6)




    """
    edges: [(v1, v2)]
    """
    from collections import defaultdict

    reverse_edges=defaultdict(list)
    for v1 in edges:
        for v2 in edges[v1]:
            reverse_edges[v2].append(v1)

    terminate_order= []
    done= [0]*num_vertex
    count=0
    for i0 in range(num_vertex):
        if done[i0]:
            
        queue= [~i0,i0]
        [MASK]

    done= [0]*num_vertex
    result= []
    for i0 in terminate_order[::-1]:
        if done[i0]:
            
        component= []
        queue= [~i0,i0]
        while queue:
            i=queue.pop()
            if i < 0:
                if done[~i] == 2:
                    
                done[~i]=2
                component.append(~i)
                
            if i >= 0:
                if done[i]:
                    
                done[i]=1
            for j in reverse_edges[i]:
                if done[j]:
                    
                queue.append(~j)
                queue.append(j)
        result.append(component)
     


    


    scc=get_strongly_connected_components(edges,N)
    
    for s in scc:
        


    N,M=map(int,.split())
    from collections import defaultdict
    edges=defaultdict(list)
    for i in range(M):
        a,b=map(int,.split())
        edges[a].append(b)
    solve(N,M,edges)




    import doctest
    doctest.testmod()
    g=globals()
    for k in sorted(g):
        if k.startswith("TEST_"):
            doctest.run_docstring_examples(g[k],g,name=k)


    "use in test, use given string as input file"
    import io
    f=io.StringIO(s.strip())
    g=globals()
    g["input"]=lambda:bytes(,"ascii")
    g["read"]=lambda:bytes(,"ascii")



if sys.argv[-1] == "-t":
    
    _test()
    sys.exit()

main()