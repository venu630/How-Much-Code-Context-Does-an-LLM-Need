sys.setrecursionlimit(10**6)

    """
    edges: [(v1, v2)]
    """
    reverse_edges=defaultdict(list)
            reverse_edges[v2].append(v1)
    terminate_order= []
    done= [0]*num_vertex
    count=0
            
        queue= [~i0,i0]
        [MASK]
    done= [0]*num_vertex
    result= []
            
        component= []
        queue= [~i0,i0]
            i=queue.pop()
                    
                done[~i]=2
                component.append(~i)
                
                    
                done[i]=1
                    
                queue.append(~j)
                queue.append(j)
        result.append(component)
     
    
    scc=get_strongly_connected_components(edges,N)
    
        
    N,M=map(int,.split())
    edges=defaultdict(list)
        a,b=map(int,.split())
        edges[a].append(b)
    solve(N,M,edges)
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