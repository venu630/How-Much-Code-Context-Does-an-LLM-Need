sys.setrecursionlimit(10**6)
INF = 10 ** 9 + 1  
MOD = 10 ** 9 + 7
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
     
    print(*x, file=sys.stderr)
    scc=get_strongly_connected_components(edges,N)
    print(len(scc))
        print(*[len(s)] + s)
    N,M=map(int,input().split())
    edges=defaultdict(list)
        a,b=map(int,input().split())
        edges[a].append(b)
    solve(N,M,edges)
T1 = """
6 7
1 4
5 2
3 0
5 5
4 1
0 3
4 2
"""
TEST_T1 = """
>>> as_input(T1)
>>> main()
4
1 5
2 4 1
1 2
2 3 0
"""
    doctest.testmod()
    g=globals()
            doctest.run_docstring_examples(g[k],g,name=k)
    "use in test, use given string as input file"
    f=io.StringIO(s.strip())
    g=globals()
    g["input"]=lambda:bytes(f.readline(),"ascii")
    g["read"]=lambda:bytes(f.read(),"ascii")
input = sys.stdin.buffer.readline
read = sys.stdin.buffer.read
    print("testing")
    _test()
    sys.exit()
main()